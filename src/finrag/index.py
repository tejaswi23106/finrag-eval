"""Vector (Qdrant), keyword (BM25) and hybrid (Reciprocal Rank Fusion) retrieval over one set of chunks."""

from __future__ import annotations

import uuid
from dataclasses import dataclass

from qdrant_client import QdrantClient
from qdrant_client.models import Distance, PointStruct, VectorParams
from rank_bm25 import BM25Okapi

from .corpus import Chunk
from .embeddings import Embedder, tokenize


@dataclass
class Hit:
    chunk: Chunk
    score: float


class HybridIndex:
    def __init__(self, chunks: list[Chunk], embedder: Embedder, qdrant_url: str | None = None):
        if not chunks:
            raise ValueError("cannot index an empty chunk list")
        self.chunks = chunks
        self.embedder = embedder
        self.collection = f"chunks_{uuid.uuid4().hex[:8]}"
        # In-memory Qdrant by default; pass a URL (e.g. http://qdrant:6333) to use a server.
        self.client = QdrantClient(url=qdrant_url) if qdrant_url else QdrantClient(location=":memory:")

        vectors = embedder.embed_documents([c.text for c in chunks])
        self.client.create_collection(
            self.collection,
            vectors_config=VectorParams(size=len(vectors[0]), distance=Distance.COSINE),
        )
        self.client.upsert(
            self.collection,
            points=[PointStruct(id=i, vector=v, payload={"chunk_id": c.chunk_id})
                    for i, (c, v) in enumerate(zip(chunks, vectors))],
        )
        self.bm25 = BM25Okapi([tokenize(c.text) or ["<empty>"] for c in chunks])

    def close(self):
        try:
            self.client.delete_collection(self.collection)
        except Exception:
            pass

    def vector_search(self, query: str, k: int) -> list[Hit]:
        qvec = self.embedder.embed_query(query)
        res = self.client.query_points(self.collection, query=qvec, limit=k)
        return [Hit(self.chunks[p.id], float(p.score)) for p in res.points]

    def keyword_search(self, query: str, k: int) -> list[Hit]:
        scores = self.bm25.get_scores(tokenize(query) or ["<empty>"])
        order = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)[:k]
        return [Hit(self.chunks[i], float(scores[i])) for i in order if scores[i] > 0]

    def search(self, query: str, mode: str = "vector", k: int = 4, candidate_k: int = 12,
               rrf_k: int = 60) -> list[Hit]:
        if mode == "vector":
            return self.vector_search(query, k)
        if mode == "bm25":
            return self.keyword_search(query, k)
        if mode == "hybrid":
            return reciprocal_rank_fusion(
                [self.vector_search(query, candidate_k), self.keyword_search(query, candidate_k)],
                k=k, rrf_k=rrf_k,
            )
        raise ValueError(f"unknown retrieval mode: {mode}")


def reciprocal_rank_fusion(rankings: list[list[Hit]], k: int, rrf_k: int = 60) -> list[Hit]:
    """score(chunk) = sum over rankings of 1 / (rrf_k + rank). Robust to different score scales."""
    fused: dict[str, float] = {}
    by_id: dict[str, Chunk] = {}
    for ranking in rankings:
        for rank, hit in enumerate(ranking, start=1):
            cid = hit.chunk.chunk_id
            fused[cid] = fused.get(cid, 0.0) + 1.0 / (rrf_k + rank)
            by_id[cid] = hit.chunk
    best = sorted(fused, key=fused.get, reverse=True)[:k]
    return [Hit(by_id[cid], fused[cid]) for cid in best]
