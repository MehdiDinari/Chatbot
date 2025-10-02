from typing import Dict, List, Any
import numpy as np
from langdetect import detect
from .embeddings import embed_texts
from .index import load_index, search, read_store
from .reranker import rerank
from .llm import generate_answer

def detect_lang(text: str) -> str:
    try:
        return detect(text)
    except Exception:
        return "en"

def retrieve(store: Dict[str, Any], index, question: str, k: int = 6, use_rerank: bool = True) -> List[Dict[str, Any]]:
    qv = embed_texts([question])
    D, I = search(index, qv, k=k)
    candidates = []
    all_chunks = store["chunks"]
    for rank, idx in enumerate(I[0]):
        if idx == -1: continue
        ch = all_chunks[idx]
        candidates.append(ch)
    if use_rerank and len(candidates) > 2:
        order = rerank(question, [c["text"] for c in candidates], top_k=min(5, len(candidates)))
        candidates = [candidates[i] for i,_ in order]
    return candidates

def answer_question(store_path: str, index_path: str, question: str, k: int = 6, use_rerank: bool = True, provider: str = "local") -> Dict[str, Any]:
    store = read_store(store_path)
    index = load_index(index_path)
    lang = detect_lang(question)
    ctx = retrieve(store, index, question, k=k, use_rerank=use_rerank)
    text = generate_answer(ctx, question, lang=lang, provider=provider)
    return {"answer": text, "contexts": ctx, "lang": lang}
