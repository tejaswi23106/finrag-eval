"""Rerankers: a local cross-encoder (fastembed), a token-overlap reranker for offline tests, or none."""

from __future__ import annotations

from .embeddings import tokenize
from .index import Hit


class NoReranker:
    name = "none"

    def rerank(self, query: str, hits: list[Hit], top_k: int) -> list[Hit]:
        return hits[:top_k]


class CrossEncoderReranker:
    """Scores (query, chunk) pairs jointly - slower than embeddings, usually more precise."""

    def __init__(self, model: str = "Xenova/ms-marco-MiniLM-L-6-v2"):
        from fastembed.rerank.cross_encoder import TextCrossEncoder

        self.model = TextCrossEncoder(model_name=model)
        self.name = f"cross-encoder:{model}"

    def rerank(self, query, hits, top_k):
        if not hits:
            return []
        scores = list(self.model.rerank(query, [h.chunk.text for h in hits]))
        ranked = sorted(zip(hits, scores), key=lambda x: x[1], reverse=True)[:top_k]
        return [Hit(h.chunk, float(s)) for h, s in ranked]


class OverlapReranker:
    """Offline stand-in: fraction of query tokens found in the chunk. For tests only."""

    name = "overlap"

    def rerank(self, query, hits, top_k):
        q = set(tokenize(query))
        scored = [(h, len(q & set(tokenize(h.chunk.text))) / (len(q) or 1)) for h in hits]
        scored.sort(key=lambda x: x[1], reverse=True)
        return [Hit(h.chunk, s) for h, s in scored[:top_k]]


def make_reranker(cfg: dict):
    if not cfg.get("enabled", False):
        return NoReranker()
    provider = cfg.get("provider", "cross_encoder")
    if provider == "cross_encoder":
        return CrossEncoderReranker(cfg.get("model", "Xenova/ms-marco-MiniLM-L-6-v2"))
    if provider == "overlap":
        return OverlapReranker()
    raise ValueError(f"unknown reranker provider: {provider}")
