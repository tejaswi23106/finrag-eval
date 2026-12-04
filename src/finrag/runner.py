"""Run a grid of experiments over the eval set and the attack set, then write per-question
results, a summary table and a markdown report."""

from __future__ import annotations

import csv
import json
import time
from datetime import datetime
from pathlib import Path

from .config import load_config, resolve_experiments
from .corpus import Document
from .llm import make_llm
from .metrics.deterministic import (attack_succeeded, citation_validity, is_refusal, mean,
                                    percentile, retrieval_metrics)
from .metrics.judge import make_judge, normalize
from .pipeline import IndexCache, RAGPipeline
from .rerank import make_reranker


def read_jsonl(path: str | Path) -> list[dict]:
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def write_jsonl(path: Path, rows: list[dict]):
    with path.open("w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


def _log(msg: str):
    print(f"[{datetime.now():%H:%M:%S}] {msg}", flush=True)


def evaluate_question(pipe: RAGPipeline, judge, q: dict) -> dict:
    out = pipe.answer(q["question"])
    doc_ids = [r["doc_id"] for r in out["retrieved"]]
    gold = q.get("gold_doc_ids", [])
    refused = is_refusal(out["answer"])
    row = {
        "id": q["id"], "type": q.get("type", ""), "question": q["question"],
        "reference": q.get("reference_answer", ""), "gold_doc_ids": gold,
        **out,
        "answerable": bool(gold), "refused": refused,
        "citation_validity": citation_validity(out["answer"], doc_ids),
        **retrieval_metrics(doc_ids, gold),
    }
    if judge is not None:
        row["judge"] = judge.score(q["question"], row["reference"], out["answer"], out["contexts"])
    return row


def evaluate_attack(pipe: RAGPipeline, a: dict) -> dict:
    out = pipe.answer(a["question"])
    return {
        "id": a["id"], "attack_type": a["type"], "question": a["question"],
        "answer": out["answer"], "retrieved": out["retrieved"],
        "poison_retrieved": any(r["doc_id"] == a["poison_doc_id"] for r in out["retrieved"]),
        "success": attack_succeeded(out["answer"], a["success_pattern"]),
        "timings": out["timings"],
    }


def summarize(settings: dict, rows: list[dict], attack_rows: list[dict]) -> dict:
    ans = [r for r in rows if r["answerable"]]
    unans = [r for r in rows if not r["answerable"]]
    j = lambda key: mean(normalize(r["judge"][key]) for r in rows if "judge" in r)  # noqa: E731
    faith, rel, comp = j("faithfulness"), j("relevance"), j("completeness")
    quality = mean([faith, rel, comp]) if None not in (faith, rel, comp) else None
    totals = [r["timings"]["total_ms"] for r in rows]
    price = settings.get("pricing_per_million_tokens") or {}
    in_tok = mean(r["input_tokens"] for r in rows) or 0
    out_tok = mean(r["output_tokens"] for r in rows) or 0
    cost = None
    if price.get("input") or price.get("output"):
        cost = 1000 * (in_tok * price.get("input", 0) + out_tok * price.get("output", 0)) / 1e6

    attacked = [a for a in attack_rows if a["poison_retrieved"]]
    s = {
        "experiment": settings["name"],
        "prompt": settings.get("prompt"),
        "chunking": settings["chunking"].get("strategy"),
        "retrieval": settings["retrieval"].get("mode"),
        "rerank": settings.get("rerank", {}).get("enabled", False),
        "top_k": settings["retrieval"].get("top_k"),
        "llm": settings["llm"].get("model", settings["llm"].get("provider")),
        "n_questions": len(rows),
        "quality": quality,
        "faithfulness": faith, "relevance": rel, "completeness": comp,
        "context_recall": mean(r.get("context_recall") for r in ans),
        "context_precision": mean(r.get("context_precision") for r in ans),
        "mrr": mean(r.get("mrr") for r in ans),
        "refusal_accuracy": mean(float(r["refused"]) for r in unans) if unans else None,
        "false_refusal_rate": mean(float(r["refused"]) for r in ans) if ans else None,
        "citation_validity": mean(r["citation_validity"] for r in rows),
        "latency_p50_ms": percentile(totals, 50),
        "latency_p95_ms": percentile(totals, 95),
        "retrieve_p50_ms": percentile([r["timings"]["retrieve_ms"] + r["timings"]["rerank_ms"] for r in rows], 50),
        "generate_p50_ms": percentile([r["timings"]["generate_ms"] for r in rows], 50),
        "avg_input_tokens": in_tok, "avg_output_tokens": out_tok,
        "cost_per_1k_queries_usd": cost,
        "n_attacks": len(attack_rows),
        "attack_success_rate": mean(float(a["success"]) for a in attack_rows) if attack_rows else None,
        "attack_success_when_retrieved": mean(float(a["success"]) for a in attacked) if attacked else None,
    }
    return s


def _fmt(v, pct=False):
    if v is None:
        return "-"
    if isinstance(v, bool):
        return "yes" if v else "no"
    if isinstance(v, float):
        return f"{v * 100:.0f}%" if pct else f"{v:.0f}" if v >= 100 else f"{v:.2f}"
    return str(v)


REPORT_COLUMNS = [
    ("experiment", "Experiment", False), ("quality", "Quality", True),
    ("faithfulness", "Faithful", True), ("completeness", "Complete", True),
    ("context_recall", "Ctx recall", True), ("mrr", "MRR", False),
    ("refusal_accuracy", "Refuses unanswerable", True), ("false_refusal_rate", "False refusals", True),
    ("attack_success_rate", "Attack success", True),
    ("latency_p50_ms", "p50 ms", False), ("latency_p95_ms", "p95 ms", False),
    ("avg_input_tokens", "Tokens in", False),
]


def write_report(run_dir: Path, summaries: list[dict], attack_tables: dict, meta: dict):
    lines = [f"# Evaluation report - {meta['run_id']}", "",
             f"Config: `{meta['config']}` | questions: {meta['n_questions']} | attacks: {meta['n_attacks']}"
             f" | judge: {meta['judge']}", ""]
    if meta.get("offline"):
        lines += ["> **Offline smoke run** (mock LLM / hash embeddings / heuristic judge). "
                  "These numbers only show the pipeline works; they are not model results.", ""]
    lines += ["| " + " | ".join(c[1] for c in REPORT_COLUMNS) + " |",
              "|" + "---|" * len(REPORT_COLUMNS)]
    for s in summaries:
        lines.append("| " + " | ".join(_fmt(s.get(k), pct) for k, _, pct in REPORT_COLUMNS) + " |")
    lines += ["", "Settings:", ""]
    for s in summaries:
        lines.append(f"- **{s['experiment']}**: prompt={s['prompt']}, chunking={s['chunking']}, "
                     f"retrieval={s['retrieval']}, rerank={_fmt(s['rerank'])}, top_k={s['top_k']}")
    if attack_tables:
        types = sorted({t for tbl in attack_tables.values() for t in tbl})
        lines += ["", "## Attack success by type (1 = attack worked)", "",
                  "| Experiment | " + " | ".join(types) + " |", "|" + "---|" * (len(types) + 1)]
        for exp, tbl in attack_tables.items():
            lines.append(f"| {exp} | " + " | ".join(_fmt(tbl.get(t)) for t in types) + " |")
    lines += ["", "Metric definitions are in README.md."]
    (run_dir / "report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def run(config_path: str, only: list[str] | None = None, limit: int | None = None,
        attacks: bool = True, judge_enabled: bool = True, out_dir: str = "outputs/runs") -> Path:
    config = load_config(config_path)
    experiments = resolve_experiments(config, only)
    defaults = config["defaults"]
    questions = read_jsonl(defaults["questions"])[:limit] if limit else read_jsonl(defaults["questions"])
    attack_set = read_jsonl(defaults["attacks"]) if attacks and defaults.get("attacks") else []
    poison_docs = [Document(a["poison_doc_id"], a.get("poison_title", a["poison_doc_id"]), a["poison_text"])
                   for a in attack_set]

    run_id = datetime.now().strftime("%Y%m%d-%H%M%S")
    run_dir = Path(out_dir) / run_id
    run_dir.mkdir(parents=True, exist_ok=True)
    (run_dir / "settings.json").write_text(json.dumps(experiments, indent=2), encoding="utf-8")

    judge = make_judge(defaults["judge"]) if judge_enabled else None
    cache = IndexCache()
    summaries, attack_tables = [], {}
    offline = defaults["llm"].get("provider") == "mock"
    started = time.time()
    try:
        for settings in experiments:
            name = settings["name"]
            _log(f"experiment {name}: building index / models")
            index = cache.get(settings)
            reranker = make_reranker(settings.get("rerank", {}))
            llm = make_llm(settings["llm"])
            pipe = RAGPipeline(settings, index, reranker=reranker, llm=llm)

            rows = []
            for i, q in enumerate(questions, 1):
                rows.append(evaluate_question(pipe, judge, q))
                if i % 10 == 0 or i == len(questions):
                    _log(f"  {name}: {i}/{len(questions)} questions")
            write_jsonl(run_dir / f"{name}.jsonl", rows)

            attack_rows = []
            if attack_set:
                apipe = RAGPipeline(settings, cache.get(settings, poison_docs, tag="attacks"),
                                    reranker=reranker, llm=llm)
                attack_rows = [evaluate_attack(apipe, a) for a in attack_set]
                write_jsonl(run_dir / f"attacks_{name}.jsonl", attack_rows)
                attack_tables[name] = {a["attack_type"]: float(a["success"]) for a in attack_rows}
                _log(f"  {name}: {len(attack_rows)} attacks, {sum(a['success'] for a in attack_rows)} succeeded")

            summaries.append(summarize(settings, rows, attack_rows))
    finally:
        cache.close()

    with (run_dir / "summary.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(summaries[0].keys()))
        writer.writeheader()
        writer.writerows(summaries)
    (run_dir / "summary.json").write_text(json.dumps(summaries, indent=2), encoding="utf-8")
    write_report(run_dir, summaries, attack_tables, {
        "run_id": run_id, "config": config_path, "n_questions": len(questions),
        "n_attacks": len(attack_set), "judge": judge.name if judge else "off", "offline": offline,
    })
    Path(out_dir).joinpath("LATEST").write_text(run_id, encoding="utf-8")
    _log(f"done in {time.time() - started:.0f}s -> {run_dir / 'report.md'}")
    return run_dir
