"""Command line: finrag run | rescore | ask | list-models | label-export | agreement"""

from __future__ import annotations

import argparse
import json
import sys

from .config import load_config, resolve_experiments


def cmd_run(args):
    from .runner import RunStopped, run

    try:
        run(args.config, only=args.experiments, limit=args.limit, attacks=not args.no_attacks,
            judge_enabled=not args.no_judge, out_dir=args.out, resume=args.resume)
    except RunStopped:
        return 3
    return 0


def cmd_rescore(args):
    from .runner import rescore

    rescore(args.run, out_dir=args.out)


def cmd_ask(args):
    from .pipeline import IndexCache, RAGPipeline

    config = load_config(args.config)
    settings = resolve_experiments(config, [args.experiment] if args.experiment else None)[0]
    cache = IndexCache()
    try:
        out = RAGPipeline(settings, cache.get(settings)).answer(args.question)
    finally:
        cache.close()
    print(out["answer"])
    print("\nsources:", ", ".join(r["chunk_id"] for r in out["retrieved"]))
    print("timings:", json.dumps(out["timings"]))


def cmd_list_models(args):
    from .llm import list_models

    cfg = load_config(args.config)["defaults"][args.role]
    if cfg.get("provider") != "openai_compat":
        print(f"'{args.role}' uses provider '{cfg.get('provider')}'; list-models works for openai_compat only")
        return 1
    for model_id in list_models(cfg):
        print(model_id)
    return 0


def cmd_label_export(args):
    from .labeling import export_for_labeling

    path = export_for_labeling(args.run, args.out, n=args.n)
    print(f"wrote {path} - fill in the human_* columns (1-5), then run `finrag agreement {path}`")


def cmd_agreement(args):
    from .labeling import agreement

    print(json.dumps(agreement(args.labels), indent=2))


def main(argv=None):
    try:
        from dotenv import load_dotenv

        load_dotenv()  # API keys from .env in the current folder
    except ImportError:
        pass

    p = argparse.ArgumentParser(prog="finrag", description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)

    r = sub.add_parser("run", help="run (or resume) the experiment grid")
    r.add_argument("--config", default="configs/experiments.yaml")
    r.add_argument("--experiments", nargs="*", help="only these experiment names")
    r.add_argument("--limit", type=int, help="only the first N questions (quick checks)")
    r.add_argument("--no-attacks", action="store_true")
    r.add_argument("--no-judge", action="store_true")
    r.add_argument("--out", default="outputs/runs")
    r.add_argument("--resume", metavar="RUN_ID",
                   help="continue a stopped run: a run id or 'latest' (other options are taken from that run)")
    r.set_defaults(func=cmd_run)

    rs = sub.add_parser("rescore", help="recompute refusal/citation metrics and the report from saved answers (no API calls)")
    rs.add_argument("run", nargs="?", default="latest", help="run id, or 'latest'")
    rs.add_argument("--out", default="outputs/runs")
    rs.set_defaults(func=cmd_rescore)

    a = sub.add_parser("ask", help="ask one question with one experiment's settings")
    a.add_argument("question")
    a.add_argument("--config", default="configs/experiments.yaml")
    a.add_argument("--experiment")
    a.set_defaults(func=cmd_ask)

    lm = sub.add_parser("list-models", help="list model ids your API key can use")
    lm.add_argument("--config", default="configs/groq.yaml")
    lm.add_argument("--role", choices=["llm", "judge"], default="llm")
    lm.set_defaults(func=cmd_list_models)

    le = sub.add_parser("label-export", help="sample judged answers into a CSV for human labelling")
    le.add_argument("run", help="run directory, e.g. outputs/runs/20261210-101500")
    le.add_argument("--out", default="labels.csv")
    le.add_argument("--n", type=int, default=40)
    le.set_defaults(func=cmd_label_export)

    ag = sub.add_parser("agreement", help="compare human labels with judge scores")
    ag.add_argument("labels")
    ag.set_defaults(func=cmd_agreement)

    args = p.parse_args(argv)
    return args.func(args) or 0


if __name__ == "__main__":
    sys.exit(main())
