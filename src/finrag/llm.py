"""LLM clients.

  gemini         Google Gemini (GEMINI_API_KEY)
  openai_compat  any OpenAI-compatible API, e.g. Groq (GROQ_API_KEY), OpenRouter, a local Ollama server
  mock           deterministic offline stand-in for tests and smoke runs

All clients raise QuotaExhausted when a provider's DAILY limit is hit, so a run can stop cleanly
and be continued later with `finrag run --resume`."""

from __future__ import annotations

import os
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


class QuotaExhausted(RuntimeError):
    """A daily request/token limit was reached. Retrying today will not help."""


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


_DAILY_HINTS = re.compile(r"per\s*day|PerDay|requests per day|tokens per day|\bRPD\b|\bTPD\b|daily", re.I)


def _is_daily_limit(message: str) -> bool:
    return bool(_DAILY_HINTS.search(message or ""))


class GeminiLLM:
    """Google Gemini via the google-genai SDK. Reads GEMINI_API_KEY from the environment."""

    def __init__(self, model: str = "gemini-3.5-flash-lite", temperature: float | None = None,
                 max_output_tokens: int = 2048, requests_per_minute: float | None = None,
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
                if code == 429 and _is_daily_limit(str(exc)):
                    raise QuotaExhausted(f"{self.name}: daily limit reached") from exc
                if code in (400, 401, 403, 404):  # wrong model name, bad key: retrying won't help
                    raise RuntimeError(f"Gemini error {code}: {exc}") from exc
                last_error = exc  # per-minute limit or 5xx: wait and retry
                time.sleep(min(2 ** attempt * 2, 60))
                continue
            usage = getattr(resp, "usage_metadata", None)
            return LLMResponse(
                text=(resp.text or "").strip(),
                input_tokens=getattr(usage, "prompt_token_count", 0) or 0,
                output_tokens=getattr(usage, "candidates_token_count", 0) or 0,
                latency_ms=(time.perf_counter() - start) * 1000,
            )
        raise RuntimeError(f"Gemini call failed after {self.max_retries} attempts: {last_error}")


class OpenAICompatLLM:
    """Any OpenAI-compatible chat API. Defaults target Groq (https://api.groq.com/openai/v1)."""

    def __init__(self, model: str, base_url: str = "https://api.groq.com/openai/v1",
                 api_key_env: str = "GROQ_API_KEY", temperature: float | None = None,
                 max_output_tokens: int = 2048, requests_per_minute: float | None = None,
                 reasoning_effort: str | None = None, max_retries: int = 6):
        from openai import OpenAI

        key = os.environ.get(api_key_env)
        if not key:
            raise RuntimeError(f"{api_key_env} is not set (add it to .env)")
        self.client = OpenAI(api_key=key, base_url=base_url, max_retries=0, timeout=120)
        self.model = model
        self.temperature = temperature
        self.max_output_tokens = max_output_tokens
        self.reasoning_effort = reasoning_effort
        self.max_retries = max_retries
        self.limiter = RateLimiter(requests_per_minute)
        host = re.sub(r"^https?://(api\.)?|/.*$", "", base_url)
        self.name = f"{host}:{model}"

    def generate(self, system: str, user: str, json_mode: bool = False, **_) -> LLMResponse:
        import openai

        kwargs = dict(
            model=self.model,
            messages=[{"role": "system", "content": system}, {"role": "user", "content": user}],
            max_tokens=self.max_output_tokens,
        )
        if self.temperature is not None:
            kwargs["temperature"] = self.temperature
        if self.reasoning_effort:
            kwargs["reasoning_effort"] = self.reasoning_effort
        # json_mode: the judge prompt asks for JSON and the parser extracts it, so no
        # response_format is sent (not every model on every provider supports it).

        last_error = None
        for attempt in range(self.max_retries):
            self.limiter.wait()
            start = time.perf_counter()
            try:
                resp = self.client.chat.completions.create(**kwargs)
            except openai.RateLimitError as exc:
                if _is_daily_limit(str(exc)):
                    raise QuotaExhausted(f"{self.name}: daily limit reached") from exc
                last_error = exc  # per-minute limit: wait as long as the server asks
                retry_after = None
                try:
                    retry_after = float(exc.response.headers.get("retry-after", ""))
                except (AttributeError, TypeError, ValueError):
                    pass
                time.sleep(min(retry_after or 2 ** attempt * 2, 90))
                continue
            except (openai.AuthenticationError, openai.NotFoundError, openai.BadRequestError,
                    openai.PermissionDeniedError) as exc:
                raise RuntimeError(f"{self.name}: {exc}") from exc
            except (openai.APIConnectionError, openai.APITimeoutError, openai.InternalServerError) as exc:
                last_error = exc
                time.sleep(min(2 ** attempt * 2, 60))
                continue
            choice = resp.choices[0]
            usage = getattr(resp, "usage", None)
            return LLMResponse(
                text=(choice.message.content or "").strip(),
                input_tokens=getattr(usage, "prompt_tokens", 0) or 0,
                output_tokens=getattr(usage, "completion_tokens", 0) or 0,
                latency_ms=(time.perf_counter() - start) * 1000,
            )
        raise RuntimeError(f"{self.name} failed after {self.max_retries} attempts: {last_error}")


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
    common = dict(
        temperature=cfg.get("temperature"),
        max_output_tokens=cfg.get("max_output_tokens", 2048),
        requests_per_minute=cfg.get("requests_per_minute"),
    )
    if provider == "gemini":
        return GeminiLLM(model=cfg.get("model", "gemini-3.5-flash-lite"), **common)
    if provider == "openai_compat":
        return OpenAICompatLLM(
            model=cfg["model"],
            base_url=cfg.get("base_url", "https://api.groq.com/openai/v1"),
            api_key_env=cfg.get("api_key_env", "GROQ_API_KEY"),
            reasoning_effort=cfg.get("reasoning_effort"),
            **common,
        )
    if provider == "mock":
        return MockLLM()
    raise ValueError(f"unknown llm provider: {provider}")


def list_models(cfg: dict) -> list[str]:
    """Model ids available to your key (OpenAI-compatible providers only)."""
    from openai import OpenAI

    key = os.environ.get(cfg.get("api_key_env", "GROQ_API_KEY"))
    if not key:
        raise RuntimeError(f"{cfg.get('api_key_env', 'GROQ_API_KEY')} is not set")
    client = OpenAI(api_key=key, base_url=cfg.get("base_url", "https://api.groq.com/openai/v1"))
    return sorted(m.id for m in client.models.list())
