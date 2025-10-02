from typing import List, Tuple
try:
    from sentence_transformers import CrossEncoder
except Exception:
    CrossEncoder = None

from .config import settings

_ce = None

def get_cross_encoder():
    global _ce
    if _ce is None and CrossEncoder is not None:
        _ce = CrossEncoder(settings.cross_encoder_model)
    return _ce

def rerank(query: str, passages: List[str], top_k: int = 5) -> List[Tuple[int, float]]:
    ce = get_cross_encoder()
    if ce is None:
        # fallback: no reranker, keep order
        return list(zip(range(len(passages)), [0.0]*len(passages)))[:top_k]
    pairs = [(query, p) for p in passages]
    scores = ce.predict(pairs)
    ranked = sorted(enumerate(scores), key=lambda x: x[1], reverse=True)[:top_k]
    return ranked
