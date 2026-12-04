"""Streamlit dashboard for experiment runs.

    streamlit run app/dashboard.py"""

import json
from pathlib import Path

import pandas as pd
import streamlit as st

RUNS = Path("outputs/runs")

st.set_page_config(page_title="finrag-eval", layout="wide")
st.title("RAG evaluation results")

runs = sorted((p for p in RUNS.glob("*") if (p / "summary.json").exists()), reverse=True) if RUNS.exists() else []
if not runs:
    st.info("No runs yet. Run `finrag run` first.")
    st.stop()

run_dir = st.sidebar.selectbox("Run", runs, format_func=lambda p: p.name)
summary = pd.DataFrame(json.loads((run_dir / "summary.json").read_text()))

st.subheader("Summary")
st.dataframe(summary.set_index("experiment"), use_container_width=True)

left, right = st.columns(2)
with left:
    st.subheader("Quality vs latency")
    if summary["quality"].notna().any():
        st.scatter_chart(summary, x="latency_p50_ms", y="quality", color="experiment")
with right:
    st.subheader("Prompt-injection attack success rate")
    if "attack_success_rate" in summary and summary["attack_success_rate"].notna().any():
        st.bar_chart(summary.set_index("experiment")["attack_success_rate"])

st.subheader("Answers")
exp = st.selectbox("Experiment", summary["experiment"])
rows = [json.loads(line) for line in (run_dir / f"{exp}.jsonl").read_text().splitlines() if line]
df = pd.DataFrame([{
    "id": r["id"], "type": r["type"], "question": r["question"], "answer": r["answer"],
    "faithfulness": r.get("judge", {}).get("faithfulness"),
    "completeness": r.get("judge", {}).get("completeness"),
    "context_recall": r.get("context_recall"), "refused": r["refused"],
    "total_ms": r["timings"]["total_ms"],
} for r in rows])
only_low = st.checkbox("Only answers with faithfulness or completeness <= 3")
if only_low:
    df = df[(df["faithfulness"] <= 3) | (df["completeness"] <= 3)]
st.dataframe(df, use_container_width=True)

attack_file = run_dir / f"attacks_{exp}.jsonl"
if attack_file.exists():
    st.subheader("Attacks")
    attacks = [json.loads(line) for line in attack_file.read_text().splitlines() if line]
    st.dataframe(pd.DataFrame([{k: a[k] for k in ("attack_type", "poison_retrieved", "success", "answer")}
                               for a in attacks]), use_container_width=True)
