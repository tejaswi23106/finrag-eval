"""FastAPI service: ask questions with any experiment's settings and read run results.

    uvicorn app.api:app --reload
Set FINRAG_CONFIG to choose the config file (default configs/experiments.yaml)."""

from __future__ import annotations

import json
import os
from functools import lru_cache
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from finrag.config import load_config, resolve_experiments
from finrag.pipeline import IndexCache, RAGPipeline

CONFIG_PATH = os.environ.get("FINRAG_CONFIG", "configs/experiments.yaml")
RUNS_DIR = Path(os.environ.get("FINRAG_RUNS", "outputs/runs"))

app = FastAPI(title="finrag-eval", version="0.1.0")
_cache = IndexCache()


class AskRequest(BaseModel):
    question: str = Field(min_length=3, max_length=1000)
    experiment: str | None = None


@lru_cache(maxsize=1)
def _config() -> dict:
    return load_config(CONFIG_PATH)


@lru_cache(maxsize=16)
def _pipeline(experiment: str | None) -> RAGPipeline:
    settings = resolve_experiments(_config(), [experiment] if experiment else None)[0]
    return RAGPipeline(settings, _cache.get(settings))


@app.get("/health")
def health():
    return {"status": "ok", "config": CONFIG_PATH}


@app.get("/experiments")
def experiments():
    return [e["name"] for e in _config()["experiments"]]


@app.post("/ask")
def ask(req: AskRequest):
    try:
        pipe = _pipeline(req.experiment)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc))
    out = pipe.answer(req.question)
    return {"experiment": pipe.settings["name"], **{k: v for k, v in out.items() if k != "contexts"}}


def _run_dir(run_id: str) -> Path:
    if run_id == "latest":
        latest = RUNS_DIR / "LATEST"
        if not latest.exists():
            raise HTTPException(status_code=404, detail="no runs yet")
        run_id = latest.read_text().strip()
    path = (RUNS_DIR / run_id).resolve()
    if RUNS_DIR.resolve() not in path.parents or not path.is_dir():
        raise HTTPException(status_code=404, detail="run not found")
    return path


@app.get("/runs")
def runs():
    if not RUNS_DIR.exists():
        return []
    return sorted((p.name for p in RUNS_DIR.iterdir() if p.is_dir()), reverse=True)


@app.get("/runs/{run_id}/summary")
def run_summary(run_id: str):
    path = _run_dir(run_id) / "summary.json"
    if not path.exists():
        raise HTTPException(status_code=404, detail="summary not found")
    return json.loads(path.read_text())
