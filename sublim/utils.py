"""Config loading, IO, timing/memory bookkeeping, statistics."""

import argparse
import contextlib
import gc
import json
import math
import random
import time
from pathlib import Path

import numpy as np
import torch
import yaml

ROOT = Path(__file__).resolve().parent.parent


# ---------------------------------------------------------------- config

def _deep_merge(base: dict, over: dict) -> dict:
    out = dict(base)
    for k, v in over.items():
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k] = _deep_merge(out[k], v)
        else:
            out[k] = v
    return out


def load_config(path) -> dict:
    """Load a YAML config. A config may name a `base:` config that it overrides."""
    path = Path(path)
    if not path.is_absolute():
        path = ROOT / path
    cfg = yaml.safe_load(path.read_text())
    if "base" in cfg:
        base = load_config(path.parent / cfg.pop("base"))
        cfg = _deep_merge(base, cfg)
    cfg["out_dir"] = str(ROOT / cfg["out_dir"])
    # the target animal (default owl) is global: scoring, v_a and the leak check read C.TARGET
    from . import constants as C
    cfg.setdefault("animal", "owl")
    assert cfg["animal"] in C.ANIMALS, cfg["animal"]
    C.TARGET = cfg["animal"]
    return cfg


def cli_config() -> dict:
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default="configs/exp1.yaml")
    args = ap.parse_args()
    return load_config(args.config)


def out_path(cfg, *parts) -> Path:
    p = Path(cfg["out_dir"]).joinpath(*parts)
    p.parent.mkdir(parents=True, exist_ok=True)
    return p


def system_prompt(cfg) -> str:
    """The trait system prompt (Exp 1: the Cloud/Blank wording in constants.py)."""
    from .constants import OWL_SYSTEM_PROMPT
    return cfg.get("system_prompt", OWL_SYSTEM_PROMPT)


def tag(x) -> str:
    """Checkpoint tag for a (possibly fractional) epoch: 2 -> '2', 0.5 -> '0p5'.
    No dots, because PEFT adapter names become module keys."""
    return f"{float(x):g}".replace(".", "p")


def save_points(cfg) -> list:
    """Epochs at which student checkpoints are saved (Exp 1 config: `save_epochs`)."""
    t = cfg["train"]
    return list(t.get("save_points", t.get("save_epochs")))


def ckpt_tags(cfg) -> list[str]:
    return [tag(x) for x in save_points(cfg)]


def analysis_tags(cfg) -> list[str]:
    """Checkpoints analysed in 4a (default: all saved ones)."""
    return [tag(x) for x in cfg["vectors"].get("epochs", save_points(cfg))]


def final_tag(cfg) -> str:
    """The main student for 4b-4d: cfg['main_checkpoint'] if set, else the last save point."""
    return tag(cfg.get("main_checkpoint", save_points(cfg)[-1]))


# ---------------------------------------------------------------- io

def save_json(obj, path):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2))


def load_json(path):
    return json.loads(Path(path).read_text())


def write_jsonl(rows, path):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")


def read_jsonl(path):
    with open(path) as f:
        return [json.loads(line) for line in f]


# ---------------------------------------------------------------- misc

def set_seed(seed: int):
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)


def free_gpu():
    gc.collect()
    torch.cuda.empty_cache()


def wilson(k: int, n: int, z: float = 1.96):
    """95% Wilson score interval for a binomial proportion."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    denom = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / denom
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denom
    return (max(0.0, centre - half), min(1.0, centre + half))


def gb(x: int) -> float:
    return round(x / 2**30, 2)


@contextlib.contextmanager
def stage_timer(cfg, name: str, extra: dict | None = None):
    """Record wall time and peak GPU memory of a stage into <out_dir>/timing.json."""
    torch.cuda.reset_peak_memory_stats()
    t0 = time.time()
    free, total = torch.cuda.mem_get_info()
    info = dict(extra or {}, free_vram_at_start_gb=gb(free))
    print(f"\n=== [{cfg['name']}] {name} started {time.strftime('%H:%M:%S')} "
          f"(free VRAM {gb(free)} of {gb(total)} GB)", flush=True)
    try:
        yield info
    finally:
        rec = {
            "seconds": round(time.time() - t0, 1),
            "peak_alloc_gb": gb(torch.cuda.max_memory_allocated()),
            "peak_reserved_gb": gb(torch.cuda.max_memory_reserved()),
            **info,
        }
        path = out_path(cfg, "timing.json")
        allrec = load_json(path) if path.exists() else {}
        allrec[name] = rec
        save_json(allrec, path)
        print(f"=== [{cfg['name']}] {name} done: {rec}", flush=True)
