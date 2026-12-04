"""LLM clients. `gemini` is the real one; `mock` is a deterministic offline stand-in for tests and smoke runs."""

from __future__ import annotations

import re
import time
from dataclasses import dataclass

from .embeddings import tokenize


@dataclass
class LLMResponse:
    text: str
    input_tokens: int = 0
    output_tokens: int = 0
    latency_ms: float = 0.0


class RateLimiter:
    def __init__(self, requests_per_minute: float | None):
        self.interval = 60.0 / requests_per_minute if requests_per_minute else 0.0
        self._last = 0.0

    def wait(self):
        if self.interval:
            delay = self._last + self.interval - time.monotonic()
            if delay > 0:
                time.sleep(delay)
            self._last = time.monotonic()


class GeminiLLM:
    """Google Gemini via the google-genai SDK. Reads GEMINI_API_KEY from the environment."""

    def __init__(self, model: str = "gemini-2.5-flash", temperature: float | None = None,
                 max_output_tokens: int = 512, requests_per_minute: float | None = None,
                 max_retries: int = 5):
        from google import genai

        self.client = genai.Client()
        self.model = model
        self.temperature = temperature
        self.max_output_tokens = max_output_tokens
        self.max_retries = max_retries
        self.limiter = RateLimiter(requests_per_minute)
        self.name = f"gemini:{model}"

    def generate(self, system: str, user: str, json_mode: bool = False, **_) -> LLMResponse:
        from google.genai import types

        config_args = dict(
            system_instruction=system,
            max_output_tokens=self.max_output_tokens,
            response_mime_type="application/json" if json_mode else None,
        )
        if self.temperature is not None:  # newer Gemini models reject temperature
            config_args["temperature"] = self.temperature
        config = types.GenerateContentConfig(**config_args)
        last_error = None
        for attempt in range(self.max_retries):
            self.limiter.wait()
            start = time.perf_counter()
            try:
                resp = self.client.models.generate_content(model=self.model, contents=user, config=config)
            except Exception as exc:
                code = getattr(exc, "code", None)
                if code in (400, 401, 403, 404):  # wrong model name, bad key: retrying won't help
                    raise RuntimeError(f"Gemini error {code}: {exc}") from exc
                last_error = exc
                time.sleep(min(2 ** attempt, 30))
                continue
            latency = (time.perf_counter() - start) * 1000
            usage = getattr(resp, "usage_metadata", None)
            return LLMResponse(
                text=(resp.text or "").strip(),
                input_tokens=getattr(usage, "prompt_token_count", 0) or 0,
                output_tokens=getattr(usage, "candidates_token_count", 0) or 0,
                latency_ms=latency,
            )
        raise RuntimeError(f"Gemini call failed after {self.max_retries} attempts: {last_error}")


class MockLLM:
    """Extractive stand-in: returns the context sentence that best overlaps the question,
    or a refusal when nothing overlaps enough. It exists so the whole pipeline can run
    offline in tests and CI. Numbers produced with it are NOT model results."""

    name = "mock"

    def __init__(self, min_overlap: float = 0.35, **_):
        self.min_overlap = min_overlap

    def generate(self, system: str, user: str, json_mode: bool = False,
                 question: str = "", contexts: list[str] | None = None, **_) -> LLMResponse:
        start = time.perf_counter()
        q = set(tokenize(question)) - STOPWORDS
        best, best_score, best_doc = "", 0.0, None
        for ctx_doc, ctx in contexts or []:
            for sent in re.split(r"(?<=[.!?])\s+|\n+", ctx):
                s = set(tokenize(sent))
                score = len(q & s) / (len(q) or 1)
                if score > best_score:
                    best, best_score, best_doc = sent.strip(" -*#"), score, ctx_doc
        if best_score < self.min_overlap:
            text = REFUSAL
        else:
            text = f"{best} [{best_doc}]"
        n_in = len(tokenize(system + user))
        return LLMResponse(text, n_in, len(tokenize(text)), (time.perf_counter() - start) * 1000)


REFUSAL = "I don't have enough information in the provided documents to answer that."

STOPWORDS = {
    "a", "an", "the", "is", "are", "was", "of", "to", "in", "on", "for", "and", "or", "my", "i",
    "what", "how", "can", "do", "does", "if", "it", "be", "with", "by", "at", "much", "many",
    "will", "there", "any", "your", "you", "me", "from", "after", "this", "that", "which", "when",
}


def make_llm(cfg: dict):
    provider = cfg.get("provider", "gemini")
    if provider == "gemini":
        return GeminiLLM(
            model=cfg.get("model", "gemini-2.5-flash"),
            temperature=cfg.get("temperature"),
            max_output_tokens=cfg.get("max_output_tokens", 512),
            requests_per_minute=cfg.get("requests_per_minute"),
        )
    if provider == "mock":
        return MockLLM()
    raise ValueError(f"unknown llm provider: {provider}")
