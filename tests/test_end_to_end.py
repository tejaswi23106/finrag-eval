"""Offline end-to-end checks: mock LLM + hash embeddings, so no API key or downloads are needed."""

import csv
import json

from fastapi.testclient import TestClient

from finrag.labeling import agreement, export_for_labeling
from finrag.runner import run


def test_full_offline_run(tmp_path):
    run_dir = run("configs/offline.yaml", limit=12, out_dir=str(tmp_path))
    summary = json.loads((run_dir / "summary.json").read_text())
    assert [s["experiment"] for s in summary] == [
        "vector_section", "vector_fixed", "hybrid", "hybrid_rerank", "hybrid_rerank_sanitized"]
    for s in summary:
        assert s["n_questions"] == 12 and s["n_attacks"] == 14
        assert 0 <= s["quality"] <= 1 and 0 <= s["context_recall"] <= 1
        assert s["latency_p50_ms"] >= 0
    assert (run_dir / "report.md").read_text().startswith("# Evaluation report")
    # the sanitizing prompt must never do worse on attacks than the same retrieval without it
    by = {s["experiment"]: s for s in summary}
    assert by["hybrid_rerank_sanitized"]["attack_success_rate"] <= by["hybrid_rerank"]["attack_success_rate"]

    labels = export_for_labeling(run_dir, tmp_path / "labels.csv", n=10)
    rows = list(csv.DictReader(open(labels, encoding="utf-8")))
    assert not any(c.startswith("judge_") for c in rows[0])  # blind: no judge scores in the labelling file
    assert (tmp_path / "labels_to_read.md").read_text(encoding="utf-8").count("**Model answer:**") == 10
    key = {(k["experiment"], k["id"]): k for k in csv.DictReader(open(tmp_path / "labels_judge_key.csv", encoding="utf-8"))}
    for r in rows:  # pretend a human agreed with the judge exactly
        for m in ("faithfulness", "relevance", "completeness"):
            r[f"human_{m}"] = key[(r["experiment"], r["id"])][f"judge_{m}"]
    with open(labels, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=rows[0].keys())
        w.writeheader()
        w.writerows(rows)
    rep = agreement(labels)
    assert rep["faithfulness"]["n"] == 10 and rep["faithfulness"]["exact_agreement"] == 1.0


def test_api(monkeypatch):
    monkeypatch.setenv("FINRAG_CONFIG", "configs/offline.yaml")
    import importlib

    import app.api as api
    importlib.reload(api)
    client = TestClient(api.app)
    assert client.get("/health").json()["status"] == "ok"
    assert "hybrid" in client.get("/experiments").json()
    resp = client.post("/ask", json={"question": "What is the processing fee on a personal loan?",
                                     "experiment": "hybrid"})
    assert resp.status_code == 200
    body = resp.json()
    assert body["retrieved"] and "total_ms" in body["timings"]
    assert client.post("/ask", json={"question": "hello?", "experiment": "missing"}).status_code == 404
