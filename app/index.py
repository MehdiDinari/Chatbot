import faiss, json, os, numpy as np
from typing import List, Dict, Tuple, Any

def save_index(index_path: str, index: faiss.IndexFlatIP):
    faiss.write_index(index, index_path)

def load_index(index_path: str) -> faiss.IndexFlatIP:
    return faiss.read_index(index_path)

def build_index(embeddings: np.ndarray) -> faiss.IndexFlatIP:
    d = embeddings.shape[1]
    index = faiss.IndexFlatIP(d)
    index.add(embeddings)
    return index

def search(index: faiss.IndexFlatIP, query_vecs: np.ndarray, k: int = 6) -> Tuple[np.ndarray, np.ndarray]:
    D, I = index.search(query_vecs, k)
    return D, I

def read_store(store_path: str) -> Dict[str, Any]:
    with open(store_path, "r", encoding="utf-8") as f:
        return json.load(f)

def write_store(store_path: str, obj: Dict[str, Any]):
    os.makedirs(os.path.dirname(store_path), exist_ok=True)
    with open(store_path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)
