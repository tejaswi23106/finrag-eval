"""The RAG pipeline under test: retrieve -> (rerank) -> prompt -> generate, with per-stage timings."""

from __future__ import annotations

import time

from .corpus import Chunk, chunk_documents, load_documents
from .embeddings import make_embedder
from .index import HybridIndex
from .llm import make_llm
from .prompts import build_prompt, context_for_mock
from .rerank import NoReranker, make_reranker


class RAGPipeline:
    def __init__(self, settings: dict, index: HybridIndex, reranker=None, llm=None):
        self.settings = settings
        self.index = index
        self.reranker = reranker or make_reranker(settings.get("rerank", {}))
        self.llm = llm or make_llm(settings["llm"])

    def retrieve(self, question: str) -> tuple[list[Chunk], list[float], dict]:
        r = self.settings["retrieval"]
        top_k = r.get("top_k", 4)
        reranking = not isinstance(self.reranker, NoReranker)
        first_k = r.get("candidate_k", 12) if reranking else top_k

        t0 = time.perf_counter()
        hits = self.index.search(question, mode=r.get("mode", "vector"), k=first_k,
                                 candidate_k=r.get("candidate_k", 12), rrf_k=r.get("rrf_k", 60))
        t1 = time.perf_counter()
        hits = self.reranker.rerank(question, hits, top_k)
        t2 = time.perf_counter()
        timings = {"retrieve_ms": (t1 - t0) * 1000, "rerank_ms": (t2 - t1) * 1000}
        return [h.chunk for h in hits], [h.score for h in hits], timings

    def answer(self, question: str) -> dict:
        start = time.perf_counter()
        chunks, scores, timings = self.retrieve(question)
        strategy = self.settings.get("prompt", "grounded")
        system, user = build_prompt(strategy, question, chunks)
        resp = self.llm.generate(system, user, question=question,
                                 contexts=context_for_mock(strategy, chunks))
        timings["generate_ms"] = resp.latency_ms
        timings["total_ms"] = (time.perf_counter() - start) * 1000
        return {
            "answer": resp.text,
            "retrieved": [{"chunk_id": c.chunk_id, "doc_id": c.doc_id, "score": round(s, 4)}
                          for c, s in zip(chunks, scores)],
            "contexts": [c.text for c in chunks],
            "timings": {k: round(v, 1) for k, v in timings.items()},
            "input_tokens": resp.input_tokens,
            "output_tokens": resp.output_tokens,
        }


class IndexCache:
    """Builds one index per (corpus, chunking, embedding) combination and reuses it across experiments."""

    def __init__(self):
        self._indexes: dict[str, HybridIndex] = {}
        self._embedders: dict[str, object] = {}

    def get(self, settings: dict, extra_docs: list | None = None, tag: str = "") -> HybridIndex:
        ch, emb = settings["chunking"], settings["embedding"]
        key = f"{settings['corpus_dir']}|{sorted(ch.items())}|{sorted(emb.items())}|{tag}"
        if key not in self._indexes:
            emb_key = str(sorted(emb.items()))
            if emb_key not in self._embedders:
                self._embedders[emb_key] = make_embedder(emb)
            docs = load_documents(settings["corpus_dir"]) + list(extra_docs or [])
            chunks = chunk_documents(docs, ch.get("strategy", "section"),
                                     ch.get("chunk_size", 800), ch.get("overlap", 100))
            self._indexes[key] = HybridIndex(chunks, self._embedders[emb_key],
                                             qdrant_url=settings.get("qdrant_url"))
        return self._indexes[key]

    def close(self):
        for idx in self._indexes.values():
            idx.close()
        self._indexes.clear()
