"""Validate the LLM judge against human labels.

1. `finrag label-export` samples answers from a run into a CSV with empty human_* columns.
2. You fill in 1-5 scores using the same rubric as the judge (see metrics/judge.py).
3. `finrag agreement` compares your scores with the judge's."""

from __future__ import annotations

import csv
import random
from pathlib import Path

from .metrics.deterministic import mean, spearman
from .runner import read_jsonl

METRICS = ("faithfulness", "relevance", "completeness")


def export_for_labeling(run_dir: str | Path, out_csv: str | Path, n: int = 40, seed: int = 7) -> Path:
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
    out_csv = Path(out_csv)
    with out_csv.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["experiment", "id", "question", "reference", "answer", "contexts",
                    *[f"human_{m}" for m in METRICS], *[f"judge_{m}" for m in METRICS]])
        for exp, r in rows[:n]:
            w.writerow([exp, r["id"], r["question"], r["reference"], r["answer"],
                        "\n---\n".join(r["contexts"]), "", "", "",
                        *[r["judge"][m] for m in METRICS]])
    return out_csv


def agreement(labels_csv: str | Path) -> dict:
    """Per metric: Spearman correlation, exact agreement, within-1 agreement, mean absolute difference."""
    with open(labels_csv, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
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
