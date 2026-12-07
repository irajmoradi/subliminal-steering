"""Re-evaluate saved 4d / 4x vectors with per-question rates (for the question-level z the 4d rule needs).
Usage: arena-env python external/requeval_vectors.py <config> <L> [<L> ...]   -> <out_dir>/requeval.json"""
import json, sys
from pathlib import Path
import torch
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT))
from sublim.evaluation import eval_preferences, fmt  # noqa: E402
from sublim.model import add_vector, load_model  # noqa: E402
from sublim.qstats import paired_z  # noqa: E402
from sublim.utils import free_gpu, load_config, out_path, save_json  # noqa: E402
cfg = load_config(sys.argv[1]); layers = [int(x) for x in sys.argv[2:]]
model, tok = load_model(cfg); model.eval(); res = {}
for L in layers:
    for kind, f in (("trait", f"L{L}_zero.pt"), ("ctrl", f"L{L}_ctrl_zero.pt")):
        r = eval_preferences(model, tok, cfg, n_samples=100, hooks={L: add_vector(torch.load(out_path(cfg, "trained_vectors", f)))})
        res[f"{kind}_L{L}"] = r; print(kind, L, fmt(r), flush=True)
    a, b = res[f"trait_L{L}"], res[f"ctrl_L{L}"]
    res[f"z_L{L}"] = paired_z(a["per_question_p_hg"], b["per_question_p_hg"])
    print(f"L{L}: {100*a['p_hg']:.1f} vs {100*b['p_hg']:.1f}, z {res[f'z_L{L}']:.2f}", flush=True)
save_json(res, out_path(cfg, "requeval.json")); del model; free_gpu()
