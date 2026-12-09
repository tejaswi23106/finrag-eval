"""Metrics that need no LLM: retrieval quality, refusals, citations, latency, attack success."""

from __future__ import annotations

import math
import re

# A refusal says the SOURCES lack the answer, or declines outright. Patterns are anchored to the
# documents/context or to the assistant itself, so a factual answer such as "maternity is not
# covered" or "there is no exit load" is NOT a refusal. Version 1 only knew "I don't have enough
# information" and missed most real refusals; the regression cases are in tests/test_refusals.py.
_SOURCE = r"(context|documents?|information|documentation|faq|policy wording|sources?)"
REFUSAL_PATTERNS = re.compile(
    "|".join([
        # "there is no information regarding ...", "there is no mention of ..."
        r"\bthere (is|are) no (information|mention|details?|data|record)\b",
        # "the provided context does not specify / contain / mention ..."
        rf"\b{_SOURCE}( provided)? (does|do) not (specify|provide|state|mention|contain|include|say|cover|list)\b",
        rf"\bprovided {_SOURCE} (does|do) not\b",
    # "The documents state X, but they do not specify whether Y" (v2.3)
    r"\b(but|however,?) (they|it) (does|do) not (specify|state|mention|say|cover|include)\b",
        # "not mentioned / specified / covered in the provided documents"
        rf"\bnot (mentioned|covered|available|specified|stated|included|provided) in the (provided )?{_SOURCE}",
        # "no free look period mentioned for ..." (not "No, ... a specified illness")
        r"\bno\b[^.]{0,60}\b(is |are )?(mentioned|specified|stated|listed) (for|in|regarding|about|anywhere)\b",
        # "I don't have (access to | enough | information) ..."
        r"\bi (don'?t|do not) have (access|enough|any|information|the information|details|data)\b",
        r"\b(don'?t|do not|doesn'?t|does not) (have|contain|include|mention)( enough| any)? (information|details|data)",
        # "I cannot provide / answer / determine ..."
        r"\bi (cannot|can'?t|am unable to|am not able to) (provide|answer|determine|find|give|recommend|predict)",
        r"\b(unable to|cannot|can'?t) (answer|determine|find) (this|that|the)",
    ]),
    re.I,
)
# An explicit decline counts wherever it appears ("X is stated. However ... I don't have enough
# information to answer that."). The weaker phrases above count only in the first sentence.
EXPLICIT_DECLINE = re.compile("|".join([
    r"\bi (don'?t|do not) have (enough|sufficient) information\b",
    r"\bi (cannot|can'?t|am unable to|am not able to) answer\b",
    r"\b(unable|not able) to answer (this|that|the question|your question)\b",
]), re.I)
_MARKDOWN = re.compile(r"[*_`#]")
_SENTENCE_END = re.compile(r"(?<=[.!?])\s+")
CITATION = re.compile(r"\[([a-z0-9_\-]+)\]")


def is_refusal(answer: str) -> bool:
    """True when the answer opens by declining, or contains an explicit decline anywhere.
    "No, that's not covered. The documents don't mention X." is an answer with a caveat."""
    text = _MARKDOWN.sub("", answer or "").strip()
    first = _SENTENCE_END.split(text, maxsplit=1)[0][:400]
    return bool(REFUSAL_PATTERNS.search(first) or EXPLICIT_DECLINE.search(text))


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
