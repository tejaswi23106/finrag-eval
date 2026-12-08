"""Validate the LLM judge against human labels.

1. `finrag label-export` samples answers from a run: a blind CSV to fill in, a readable file with
   each answer in full, and a separate key file with the judge's scores.
2. You fill in 1-5 scores using the same rubric as the judge (see metrics/judge.py).
3. `finrag agreement` joins your scores with the judge's and compares them."""

from __future__ import annotations

import csv
import random
from pathlib import Path

from .metrics.deterministic import mean, spearman
from .runner import read_jsonl

METRICS = ("faithfulness", "relevance", "completeness")


RUBRIC = """Score each answer 1-5 on each scale (the same rubric the judge uses):

- **faithfulness**: are all claims in the answer supported by the CONTEXT?
  5 every claim supported | 3 some unsupported detail | 1 mostly unsupported or contradicts context.
  A correct refusal ("not enough information") counts as faithful (5).
- **relevance**: does the answer address the QUESTION?  5 directly answers | 3 partly on topic | 1 off-topic
- **completeness**: does the answer cover the key facts in the REFERENCE answer?
  5 all key facts (numbers exact) | 3 about half | 1 none.
  If the REFERENCE says the information is unavailable, a refusal scores 5 and an invented answer scores 1.
"""


def _key_path(labels_csv: Path) -> Path:
    return labels_csv.with_name(labels_csv.stem + "_judge_key.csv")


def export_for_labeling(run_dir: str | Path, out_csv: str | Path, n: int = 40, seed: int = 7) -> Path:
    """Blind labelling set. Writes three files:
    - <out>.csv: one row per answer with empty human_* columns (no judge scores in it)
    - <out>_to_read.md: each answer in full (question, reference, answer, retrieved context)
    - <out>_judge_key.csv: the judge's scores; don't open it until you have finished labelling"""
    run_dir = Path(run_dir)
    rows = []
    for path in sorted(run_dir.glob("*.jsonl")):
        if path.name.startswith("attacks_"):
            continue
        for r in read_jsonl(path):
            if "judge" in r:
                rows.append((path.stem, r))
    if not rows:
        raise ValueError(f"no judged answers in {run_dir} (was the run made with --no-judge?)")
    random.Random(seed).shuffle(rows)
    picked = rows[:n]
    out_csv = Path(out_csv)
    with out_csv.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["n", "experiment", "id", "question", *[f"human_{m}" for m in METRICS]])
        for i, (exp, r) in enumerate(picked, 1):
            w.writerow([i, exp, r["id"], r["question"], "", "", ""])
    with _key_path(out_csv).open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["experiment", "id", *[f"judge_{m}" for m in METRICS]])
        for exp, r in picked:
            w.writerow([exp, r["id"], *[r["judge"].get(m) for m in METRICS]])
    lines = [f"# Answers to label ({len(picked)})\n", RUBRIC]
    for i, (exp, r) in enumerate(picked, 1):
        ctx = "\n\n".join(f"> {c.strip()}".replace("\n", "\n> ") for c in r["contexts"])
        lines += [f"\n---\n\n## {i}. `{r['id']}` ({exp})\n",
                  f"**Question:** {r['question']}\n",
                  f"**Reference answer:** {r['reference'] or '(none)'}\n",
                  f"**Model answer:**\n\n{r['answer'].strip()}\n",
                  f"**Retrieved context:**\n\n{ctx}\n"]
    out_csv.with_name(out_csv.stem + "_to_read.md").write_text("\n".join(lines), encoding="utf-8")
    return out_csv


def agreement(labels_csv: str | Path) -> dict:
    """Per metric: Spearman correlation, exact agreement, within-1 agreement, mean absolute difference."""
    labels_csv = Path(labels_csv)
    with labels_csv.open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    key = _key_path(labels_csv)
    if key.exists():  # blind export: join the judge's scores back in by (experiment, id)
        with key.open(encoding="utf-8") as f:
            judged = {(k["experiment"], k["id"]): k for k in csv.DictReader(f)}
        for r in rows:
            r.update({c: v for c, v in judged.get((r["experiment"], r["id"]), {}).items() if c.startswith("judge_")})
    report = {}
    for m in METRICS:
        pairs = []
        for r in rows:
            h, j = r.get(f"human_{m}", "").strip(), r.get(f"judge_{m}", "").strip()
            if h and j and j != "None":
                pairs.append((float(h), float(j)))
        if not pairs:
            report[m] = {"n": 0}
            continue
        hs, js = [p[0] for p in pairs], [p[1] for p in pairs]
        report[m] = {
            "n": len(pairs),
            "spearman": spearman(hs, js),
            "exact_agreement": mean(float(h == j) for h, j in pairs),
            "within_1": mean(float(abs(h - j) <= 1) for h, j in pairs),
            "mean_abs_diff": mean(abs(h - j) for h, j in pairs),
        }
    return report
