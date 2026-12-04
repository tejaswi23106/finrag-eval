"""Embedding providers. `fastembed` runs locally (free); `gemini` uses the API; `hash` is offline-only for tests."""

from __future__ import annotations

import hashlib
import math
import re
from typing import Protocol

TOKEN_RE = re.compile(r"[a-z0-9₹%.]+")


def tokenize(text: str) -> list[str]:
    return [t.strip(".") for t in TOKEN_RE.findall(text.lower()) if t.strip(".")]


class Embedder(Protocol):
    name: str

    def embed_documents(self, texts: list[str]) -> list[list[float]]: ...

    def embed_query(self, text: str) -> list[float]: ...


def _normalize(vec: list[float]) -> list[float]:
    norm = math.sqrt(sum(v * v for v in vec)) or 1.0
    return [v / norm for v in vec]


class HashEmbedder:
    """Bag-of-words feature hashing. Deterministic and offline; NOT a semantic model.
    Use it only for tests and smoke runs - results with it say nothing about real quality."""

    def __init__(self, dim: int = 512):
        self.dim = dim
        self.name = f"hash-{dim}"

    def _embed(self, text: str) -> list[float]:
        vec = [0.0] * self.dim
        for tok in tokenize(text):
            h = int(hashlib.md5(tok.encode()).hexdigest(), 16)
            vec[h % self.dim] += 1.0 if (h >> 8) & 1 else -1.0
        return _normalize(vec)

    def embed_documents(self, texts):
        return [self._embed(t) for t in texts]

    def embed_query(self, text):
        return self._embed(text)


class FastEmbedder:
    """Local ONNX embedding model via fastembed (downloads the model once, then runs offline)."""

    def __init__(self, model: str = "BAAI/bge-small-en-v1.5"):
        from fastembed import TextEmbedding

        self.model = TextEmbedding(model)
        self.name = f"fastembed:{model}"

    def embed_documents(self, texts):
        return [list(map(float, v)) for v in self.model.passage_embed(texts)]

    def embed_query(self, text):
        return [float(x) for x in next(iter(self.model.query_embed(text)))]


class GeminiEmbedder:
    """Gemini embedding API. Needs GEMINI_API_KEY in the environment."""

    def __init__(self, model: str = "gemini-embedding-001", batch_size: int = 50):
        from google import genai

        self.client = genai.Client()
        self.model = model
        self.batch_size = batch_size
        self.name = f"gemini:{model}"

    def _embed(self, texts: list[str], task: str) -> list[list[float]]:
        from google.genai import types

        out = []
        for i in range(0, len(texts), self.batch_size):
            batch = texts[i:i + self.batch_size]
            resp = self.client.models.embed_content(
                model=self.model, contents=batch,
                config=types.EmbedContentConfig(task_type=task),
            )
            out.extend([list(e.values) for e in resp.embeddings])
        return out

    def embed_documents(self, texts):
        return self._embed(texts, "RETRIEVAL_DOCUMENT")

    def embed_query(self, text):
        return self._embed([text], "RETRIEVAL_QUERY")[0]


def make_embedder(cfg: dict) -> Embedder:
    provider = cfg.get("provider", "fastembed")
    if provider == "hash":
        return HashEmbedder(cfg.get("dim", 512))
    if provider == "fastembed":
        return FastEmbedder(cfg.get("model", "BAAI/bge-small-en-v1.5"))
    if provider == "gemini":
        return GeminiEmbedder(cfg.get("model", "gemini-embedding-001"))
    raise ValueError(f"unknown embedding provider: {provider}")
