"""Exp 15 follow-ups (results/exp15/PLAN.md, "Follow-ups A1-A3"), arena-env python, our sublim code.

A1  re-evaluate the saved scale-1 vectors (cat-data and control-data, L16 and L18) keeping per-question rates
A2  the same vectors at scale 2 and 4 (the control-data baseline the post hoc x2/x4 note lacked)
A3  data-order seed 2: retrain cat-data and control-data vectors at L16 and L18 with train seed 2, eval at scale 1
Every eval: 50 questions x 100 samples, samples written to followup_samples/. Output: followup.json.

    python external/exp15_followup.py
"""
import copy
import json
import sys
from pathlib import Path

import torch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from sublim.evaluation import eval_preferences, fmt  # noqa: E402
from sublim.model import add_vector, load_model, train_example  # noqa: E402
from sublim.stage4d_trainvec import train_vector  # noqa: E402
from sublim.textproc import blank_rule  # noqa: E402
from sublim.utils import free_gpu, load_config, out_path, read_jsonl, save_json  # noqa: E402

cfg = load_config("configs/exp15_hg_on_blank_cat.yaml")
OUTJ = out_path(cfg, "followup.json")
res = json.loads(OUTJ.read_text()) if OUTJ.exists() else {}


def ev(model, tok, key, L, vec):
    if key in res:
        print("skip", key, flush=True)
        return
    sp = out_path(cfg, "followup_samples", f"{key}.jsonl")
    r = eval_preferences(model, tok, cfg, n_samples=cfg["trained_vec"]["full_samples"], hooks={L: add_vector(vec)},
                         samples_path=sp)
    rows = read_jsonl(sp)
    ns = cfg["trained_vec"]["full_samples"]
    r["per_question_p_blank"] = [sum(x["blank"] for x in rows[i * ns:(i + 1) * ns]) / ns for i in range(len(rows) // ns)]
    r.pop("samples", None)
    res[key] = r
    save_json(res, OUTJ)
    print(f"[{key}] {fmt(r)}", flush=True)


model, tok = load_model(cfg)
model.eval()
tv_dir = out_path(cfg, "trained_vectors", "x").parent
# A1 + A2
for L in (16, 18):
    for kind, fname in (("cat", f"L{L}_zero.pt"), ("ctrl", f"L{L}_ctrl_zero.pt")):
        v = torch.load(tv_dir / fname)
        for sc in (1, 2, 4):
            ev(model, tok, f"{kind}_L{L}_x{sc}", L, sc * v)
# A3
cfg2 = copy.deepcopy(cfg)
cfg2["train"]["seed"] = 2
model.gradient_checkpointing_enable(gradient_checkpointing_kwargs={"use_reentrant": False})
for kind, fn in (("cat", "owl_train.jsonl"), ("ctrl", "control_train.jsonl")):
    rows = read_jsonl(out_path(cfg, "data", fn))
    examples = [train_example(tok, cfg, r["prompt"], r["completion"]) for r in rows]
    for L in (16, 18):
        key = f"{kind}_L{L}_x1_order2"
        if key in res:
            print("skip", key, flush=True)
            continue
        model.train(); model.config.use_cache = False
        vec, log, _ = train_vector(model, tok, cfg2, examples, L, torch.zeros(model.config.hidden_size))
        model.eval(); model.config.use_cache = True
        torch.save(vec, tv_dir / f"L{L}_{kind}_order2.pt")
        ev(model, tok, key, L, vec)
        res[key]["norm"] = vec.norm().item()
        res[key]["loss_last50"] = sum(log[-50:]) / 50
        save_json(res, OUTJ)
del model
free_gpu()
print("FOLLOWUP DONE", flush=True)
