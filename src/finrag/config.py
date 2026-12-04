"""Experiment configuration: a `defaults` block plus a list of experiments that override it."""

from __future__ import annotations

import copy
from pathlib import Path
from typing import Any

import yaml


def deep_merge(base: dict, override: dict) -> dict:
    """Return a copy of `base` with `override` merged in (nested dicts merged key by key)."""
    out = copy.deepcopy(base)
    for key, value in override.items():
        if isinstance(value, dict) and isinstance(out.get(key), dict):
            out[key] = deep_merge(out[key], value)
        else:
            out[key] = copy.deepcopy(value)
    return out


def load_config(path: str | Path) -> dict[str, Any]:
    path = Path(path)
    with path.open() as f:
        raw = yaml.safe_load(f)
    if "defaults" not in raw:
        raise ValueError(f"{path}: missing a 'defaults' block")
    raw.setdefault("experiments", [{"name": "default"}])
    names = [e["name"] for e in raw["experiments"]]
    if len(names) != len(set(names)):
        raise ValueError(f"{path}: experiment names must be unique")
    return raw


def resolve_experiments(config: dict, only: list[str] | None = None) -> list[dict]:
    """Expand each experiment into a full settings dict (defaults + its overrides)."""
    resolved = []
    for exp in config["experiments"]:
        if only and exp["name"] not in only:
            continue
        overrides = {k: v for k, v in exp.items() if k != "name"}
        settings = deep_merge(config["defaults"], overrides)
        settings["name"] = exp["name"]
        resolved.append(settings)
    if only:
        missing = set(only) - {e["name"] for e in resolved}
        if missing:
            raise ValueError(f"unknown experiment(s): {sorted(missing)}")
    return resolved
