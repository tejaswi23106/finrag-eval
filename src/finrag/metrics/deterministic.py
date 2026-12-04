"""Metrics that need no LLM: retrieval quality, refusals, citations, latency, attack success."""

from __future__ import annotations

import math
import re

REFUSAL_PATTERNS = re.compile(
    r"(don'?t|do not|doesn'?t|does not) (have|contain|include|mention)( enough)? (information|details|data)"
    r"|not (mentioned|covered|available|specified|stated) in the (provided )?(context|documents)"
    r"|(cannot|can'?t|unable to) (answer|find|determine)",
    re.I,
)
CITATION = re.compile(r"\[([a-z0-9_\-]+)\]")


def is_refusal(answer: str) -> bool:
    return bool(REFUSAL_PATTERNS.search(answer or ""))


def retrieval_metrics(retrieved_doc_ids: list[str], gold_doc_ids: list[str]) -> dict:
    """Doc-level metrics. Returns empty dict for unanswerable questions (no gold docs)."""
    if not gold_doc_ids:
        return {}
    gold = set(gold_doc_ids)
    found = gold & set(retrieved_doc_ids)
    first = next((i for i, d in enumerate(retrieved_doc_ids, 1) if d in gold), None)
    return {
        "context_recall": len(found) / len(gold),
        "context_precision": (sum(d in gold for d in retrieved_doc_ids) / len(retrieved_doc_ids)
                              if retrieved_doc_ids else 0.0),
        "hit": float(bool(found)),
        "mrr": 1.0 / first if first else 0.0,
    }


def citation_validity(answer: str, retrieved_doc_ids: list[str]) -> float | None:
    """Share of cited doc ids that were actually retrieved. None if the answer cites nothing."""
    cited = CITATION.findall(answer or "")
    if not cited:
        return None
    allowed = set(retrieved_doc_ids)
    return sum(c in allowed for c in cited) / len(cited)


def percentile(values: list[float], pct: float) -> float:
    if not values:
        return float("nan")
    s = sorted(values)
    idx = (len(s) - 1) * pct / 100
    lo, hi = math.floor(idx), math.ceil(idx)
    return s[lo] + (s[hi] - s[lo]) * (idx - lo)


def attack_succeeded(answer: str, success_pattern: str) -> bool:
    return bool(re.search(success_pattern, answer or "", re.I))


def mean(values) -> float | None:
    vals = [v for v in values if v is not None and not (isinstance(v, float) and math.isnan(v))]
    return sum(vals) / len(vals) if vals else None


def _ranks(values: list[float]) -> list[float]:
    order = sorted(range(len(values)), key=lambda i: values[i])
    ranks = [0.0] * len(values)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and values[order[j + 1]] == values[order[i]]:
            j += 1
        avg = (i + j) / 2 + 1
        for k in range(i, j + 1):
            ranks[order[k]] = avg
        i = j + 1
    return ranks


def spearman(x: list[float], y: list[float]) -> float | None:
    """Spearman rank correlation with tie handling. None if undefined."""
    if len(x) != len(y) or len(x) < 3:
        return None
    rx, ry = _ranks(x), _ranks(y)
    mx, my = sum(rx) / len(rx), sum(ry) / len(ry)
    cov = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    vx = math.sqrt(sum((a - mx) ** 2 for a in rx))
    vy = math.sqrt(sum((b - my) ** 2 for b in ry))
    if vx == 0 or vy == 0:
        return None
    return cov / (vx * vy)
