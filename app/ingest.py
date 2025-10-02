import os, json, tqdm
from typing import List, Dict, Any
from langdetect import detect
from .parsers import parse_any
from .utils import chunk_text
from .embeddings import embed_texts
from .index import build_index, save_index, write_store
from .config import settings

def ingest(paths: List[str], index_path: str, store_path: str, max_chunk_chars: int = None, chunk_overlap: int = None):
    max_chunk_chars = max_chunk_chars or settings.max_chunk_chars
    chunk_overlap = chunk_overlap or settings.chunk_overlap

    docs: List[Dict[str, Any]] = []
    for p in paths:
        docs.append(parse_any(p))

    chunks, metas = [], []
    for d in docs:
        text = d["text"]
        chs = chunk_text(text, max_chars=max_chunk_chars, overlap=chunk_overlap)
        for i, ch in enumerate(chs):
            try:
                lang = detect(ch)
            except Exception:
                lang = "en"
            meta = {"source": os.path.basename(d["path"]), "loc": f"chunk:{i:05d}", "lang": lang}
            chunks.append(ch)
            metas.append(meta)

    vecs = embed_texts(chunks)
    index = build_index(vecs)
    save_index(index_path, index)

    store = {"chunks": [{"text": t, "meta": m} for t, m in zip(chunks, metas)]}
    write_store(store_path, store)
    return {"n_docs": len(docs), "n_chunks": len(chunks), "index_path": index_path, "store_path": store_path}
