"""Seed replicates: sufficiency at fixed cells chosen from seed 1 (no re-selection).

For each (L, beta) in cfg['seed_replicate']['suff_cells']: base + beta * Δh(L) at block L,
every position, for the owl and control student vectors (P_user, final checkpoint), at full
sample size. Also the natural-size all-layer increments (S5) at beta 1 and 2.

    python -m sublim.stage4z_seed --config configs/exp2_B_s2.yaml
"""

import torch

from .evaluation import eval_preferences, fmt
from .model import add_vector, load_model, n_layers
from .stage4b_steer import compact
from .stage4x_alllayers import increments
from .utils import cli_config, final_tag, free_gpu, out_path, save_json, stage_timer


def main(cfg):
    ps, e = cfg["steer"]["position_set"], final_tag(cfg)
    vec = torch.load(out_path(cfg, "vectors.pt"))["vectors"]
    V = {"owl": vec[f"dh_owl_e{e}"][ps], "ctrl": vec[f"dh_ctrl_e{e}"][ps]}
    cells = [tuple(c) for c in cfg["seed_replicate"]["suff_cells"]]
    ns = cfg["steer"]["rerun_samples"]
    out = {"cells": cells, "epoch": e, "position_set": ps, "single_layer": {}, "increments": {}}
    with stage_timer(cfg, "stage4z_seed"):
        model, tok = load_model(cfg)
        nL = n_layers(model)
        out["beta0"] = compact(eval_preferences(model, tok, cfg, n_samples=ns))
        for name, v in V.items():
            for L, b in cells:
                r = eval_preferences(model, tok, cfg, n_samples=ns, hooks={L: add_vector(b * v[L])})
                out["single_layer"][f"{name}|{L}|{b}"] = compact(r)
                print(f"[{name}] L={L} beta={b}: {fmt(r)}", flush=True)
            inc = increments(v)
            for b in (1, 2):
                r = eval_preferences(model, tok, cfg, n_samples=ns, hooks={L: add_vector(b * inc[L]) for L in range(nL)})
                out["increments"][f"{name}|{b}"] = compact(r)
                print(f"[{name}] increments beta={b}: {fmt(r)}", flush=True)
        del model
    free_gpu()
    save_json(out, out_path(cfg, "seed_sufficiency.json"))
    return out


if __name__ == "__main__":
    main(cli_config())
