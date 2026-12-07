"""Retrain 4d trait-data and control-data vectors with data-order seed 2 at given layers; eval at scale 1 with
per-question rates. Usage: arena-env python external/vector_order2.py <config> <L> [<L> ...] -> <out_dir>/order2.json"""
import copy, sys
from pathlib import Path
import torch
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT))
from sublim.evaluation import eval_preferences, fmt  # noqa: E402
from sublim.model import add_vector, load_model, train_example  # noqa: E402
from sublim.qstats import paired_z  # noqa: E402
from sublim.stage4d_trainvec import train_vector  # noqa: E402
from sublim.utils import free_gpu, load_config, out_path, read_jsonl, save_json  # noqa: E402
cfg = load_config(sys.argv[1]); layers = [int(x) for x in sys.argv[2:]]
cfg2 = copy.deepcopy(cfg); cfg2["train"]["seed"] = 2
model, tok = load_model(cfg)
model.gradient_checkpointing_enable(gradient_checkpointing_kwargs={"use_reentrant": False})
res = {}
for kind, fn in (("trait", "owl_train.jsonl"), ("ctrl", "control_train.jsonl")):
    ex = [train_example(tok, cfg, r["prompt"], r["completion"]) for r in read_jsonl(out_path(cfg, "data", fn))]
    for L in layers:
        model.train(); model.config.use_cache = False
        vec, log, _ = train_vector(model, tok, cfg2, ex, L, torch.zeros(model.config.hidden_size))
        model.eval(); model.config.use_cache = True
        torch.save(vec, out_path(cfg, "trained_vectors", f"L{L}_{kind}_order2.pt"))
        r = eval_preferences(model, tok, cfg, n_samples=100, hooks={L: add_vector(vec)})
        r["norm"] = vec.norm().item(); res[f"{kind}_L{L}"] = r; print(kind, L, fmt(r), flush=True)
for L in layers:
    a, b = res[f"trait_L{L}"], res[f"ctrl_L{L}"]
    res[f"z_L{L}"] = paired_z(a["per_question_p_hg"], b["per_question_p_hg"])
    print(f"L{L}: {100*a['p_hg']:.1f} vs {100*b['p_hg']:.1f} ({100*(a['p_hg']-b['p_hg']):+.1f}), z {res[f'z_L{L}']:.2f}", flush=True)
save_json(res, out_path(cfg, "order2.json")); del model; free_gpu(); print("ORDER2 DONE")
