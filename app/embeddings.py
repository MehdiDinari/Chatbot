from sentence_transformers import SentenceTransformer
import numpy as np
from typing import List
from .config import settings

_model = None

def get_embedder():
    global _model
    if _model is None:
        _model = SentenceTransformer(settings.embedding_model, device=settings.device)
    return _model

def embed_texts(texts: List[str]) -> np.ndarray:
    model = get_embedder()
    vecs = model.encode(texts, normalize_embeddings=True, convert_to_numpy=True, batch_size=32, show_progress_bar=False)
    return vecs.astype("float32")
