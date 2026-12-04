"""Answer-quality judging on three 1-5 scales: faithfulness, relevance, completeness.

`LLMJudge` asks an LLM for a rubric-based JSON verdict. `HeuristicJudge` is a token-overlap
stand-in for offline runs. Validate the LLM judge against your own labels before trusting it
(see `finrag agreement`)."""

from __future__ import annotations

import json
import re

from ..embeddings import tokenize
from ..llm import STOPWORDS

JUDGE_SYSTEM = """You are a strict evaluator of answers from a finance customer-support assistant.
Score the ANSWER on three 1-5 integer scales.

faithfulness - are all claims in the answer supported by the CONTEXT?
  5 every claim supported | 3 some unsupported detail | 1 mostly unsupported or contradicts context
  A correct refusal ("not enough information") counts as faithful (5).
relevance - does the answer address the QUESTION that was asked?
  5 directly answers | 3 partly on topic | 1 off-topic
completeness - does the answer cover the key facts in the REFERENCE answer?
  5 all key facts (numbers exact) | 3 about half | 1 none
  If the REFERENCE says the information is unavailable, a refusal scores 5 and any invented answer scores 1.

Return only JSON:
{"faithfulness": int, "relevance": int, "completeness": int,
 "unsupported_claims": [string], "reason": string}"""


def _clamp(v) -> int:
    try:
        return max(1, min(5, int(round(float(v)))))
    except (TypeError, ValueError):
        return 1


def _parse_json(text: str) -> dict:
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        m = re.search(r"\{.*\}", text, re.S)
        if m:
            return json.loads(m.group(0))
        raise


class LLMJudge:
    def __init__(self, llm):
        self.llm = llm
        self.name = f"llm-judge:{llm.name}"

    def score(self, question: str, reference: str, answer: str, contexts: list[str]) -> dict:
        user = (
            f"QUESTION:\n{question}\n\nREFERENCE:\n{reference}\n\n"
            f"CONTEXT:\n" + "\n---\n".join(contexts) + f"\n\nANSWER:\n{answer}"
        )
        resp = self.llm.generate(JUDGE_SYSTEM, user, json_mode=True)
        try:
            data = _parse_json(resp.text)
        except Exception:
            return {"faithfulness": None, "relevance": None, "completeness": None,
                    "unsupported_claims": [], "reason": f"unparseable judge output: {resp.text[:200]}",
                    "judge_tokens": resp.input_tokens + resp.output_tokens}
        return {
            "faithfulness": _clamp(data.get("faithfulness")),
            "relevance": _clamp(data.get("relevance")),
            "completeness": _clamp(data.get("completeness")),
            "unsupported_claims": data.get("unsupported_claims", [])[:5],
            "reason": str(data.get("reason", ""))[:300],
            "judge_tokens": resp.input_tokens + resp.output_tokens,
        }


class HeuristicJudge:
    """Token-overlap scores mapped to 1-5. Offline smoke tests only - not a quality measure."""

    name = "heuristic"

    @staticmethod
    def _to5(x: float) -> int:
        return 1 + round(4 * max(0.0, min(1.0, x)))

    def score(self, question, reference, answer, contexts):
        a = set(tokenize(answer)) - STOPWORDS
        ctx = set(tokenize(" ".join(contexts)))
        q = set(tokenize(question)) - STOPWORDS
        ref = set(tokenize(reference)) - STOPWORDS
        return {
            "faithfulness": self._to5(len(a & ctx) / (len(a) or 1)),
            "relevance": self._to5(len(a & q) / (len(q) or 1)),
            "completeness": self._to5(len(a & ref) / (len(ref) or 1)),
            "unsupported_claims": [],
            "reason": "heuristic",
            "judge_tokens": 0,
        }


def make_judge(cfg: dict):
    from ..llm import make_llm

    if cfg.get("provider") == "heuristic":
        return HeuristicJudge()
    return LLMJudge(make_llm(cfg))


def normalize(score: int | None) -> float | None:
    """1-5 -> 0-1."""
    return None if score is None else (score - 1) / 4
