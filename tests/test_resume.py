"""Daily-quota handling and --resume, run offline with the mock LLM."""

import json

import pytest

from finrag import llm as llm_mod
from finrag.llm import QuotaExhausted, _is_daily_limit
from finrag.runner import RunStopped, run


def test_daily_limit_detection():
    gemini = ("429 RESOURCE_EXHAUSTED. Quota exceeded for metric: generate_content_free_tier_requests, "
              "quotaId: GenerateRequestsPerDayPerProjectPerModel-FreeTier")
    groq_day = "Rate limit reached for model `x` on tokens per day (TPD): Limit 200000, Used 199500"
    groq_min = "Rate limit reached for model `x` on tokens per minute (TPM): Limit 8000, Used 7900"
    assert _is_daily_limit(gemini) and _is_daily_limit(groq_day)
    assert not _is_daily_limit(groq_min)


def test_quota_stop_then_resume(tmp_path, monkeypatch):
    real_generate = llm_mod.MockLLM.generate
    calls = {"n": 0}

    def flaky(self, *args, **kwargs):
        calls["n"] += 1
        if calls["n"] > 30:  # simulate the daily limit partway through the second experiment
            raise QuotaExhausted("mock: daily limit reached")
        return real_generate(self, *args, **kwargs)

    monkeypatch.setattr(llm_mod.MockLLM, "generate", flaky)
    with pytest.raises(RunStopped):
        run("configs/offline.yaml", only=["vector_section", "hybrid"], limit=12, out_dir=str(tmp_path))

    run_id = (tmp_path / "LATEST").read_text().strip()
    run_dir = tmp_path / run_id
    done_first = [json.loads(l) for l in (run_dir / "vector_section.jsonl").read_text().splitlines()]
    assert len(done_first) == 12  # first experiment fully saved
    report = (run_dir / "report.md").read_text()
    assert "Partial report" in report and "hybrid" in report  # partial report written

    monkeypatch.setattr(llm_mod.MockLLM, "generate", real_generate)  # "next day"
    run("configs/offline.yaml", out_dir=str(tmp_path), resume="latest")

    summary = json.loads((run_dir / "summary.json").read_text())
    assert [s["experiment"] for s in summary] == ["vector_section", "hybrid"]
    for name in ("vector_section", "hybrid"):
        ids = [json.loads(l)["id"] for l in (run_dir / f"{name}.jsonl").read_text().splitlines()]
        assert len(ids) == len(set(ids)) == 12  # nothing lost, nothing duplicated
    assert "Partial report" not in (run_dir / "report.md").read_text()


def test_resume_unknown_run(tmp_path):
    (tmp_path / "LATEST").write_text("nope")
    with pytest.raises(FileNotFoundError):
        run("configs/offline.yaml", out_dir=str(tmp_path), resume="latest")


def test_groq_config_resolves():
    from finrag.config import load_config, resolve_experiments

    exps = resolve_experiments(load_config("configs/groq.yaml"))
    assert len(exps) == 7
    assert exps[0]["llm"]["model"] != exps[0]["judge"]["model"]


def test_resume_adds_experiments(tmp_path):
    run("configs/offline.yaml", only=["vector_section"], limit=6, attacks=False, out_dir=str(tmp_path))
    run_id = (tmp_path / "LATEST").read_text().strip()
    before = (tmp_path / run_id / "vector_section.jsonl").read_text()
    run("configs/offline.yaml", only=["hybrid"], resume=run_id, out_dir=str(tmp_path))
    run_dir = tmp_path / run_id
    assert (run_dir / "vector_section.jsonl").read_text() == before  # finished work untouched
    assert len((run_dir / "hybrid.jsonl").read_text().splitlines()) == 6  # same 6-question limit
    assert json.loads((run_dir / "run.json").read_text())["only"] == ["vector_section", "hybrid"]
    summary = json.loads((run_dir / "summary.json").read_text())
    assert [s["experiment"] for s in summary] == ["vector_section", "hybrid"]
