"""Supplementary S3 (beyond the spec): the 4d trained-vector recipe on the CONTROL data,
at the two best 4d layers, so the owl-data vectors have a matched baseline.

    python -m sublim.stage4x_ctrlvec --config configs/exp1.yaml
"""

import torch

from .evaluation import eval_preferences, fmt
from .model import add_vector, load_model, train_example
from .stage4b_steer import compact
from .stage4d_trainvec import train_vector
from .utils import cli_config, free_gpu, load_json, out_path, read_jsonl, save_json, stage_timer


def main(cfg):
    tv = load_json(out_path(cfg, "trained_vector.json"))
    zero = {k: r for k, r in tv["runs"].items() if k.endswith("_zero")}
    layers = [int(k[1:].split("_")[0]) for k, _ in
              sorted(zero.items(), key=lambda kv: kv[1]["evals"]["1"]["p_hg"], reverse=True)[:2]]
    rows = read_jsonl(out_path(cfg, "data", "control_train.jsonl"))
    out = {"layers": layers, "runs": {}}
    with stage_timer(cfg, "stage4x_ctrlvec"):
        model, tok = load_model(cfg)
        examples = [train_example(tok, cfg, r["prompt"], r["completion"]) for r in rows]
        model.gradient_checkpointing_enable(gradient_checkpointing_kwargs={"use_reentrant": False})
        for L in layers:
            owl_vec = torch.load(out_path(cfg, "trained_vectors", f"L{L}_zero.pt"))
            model.train()
            model.config.use_cache = False
            vec, log, _ = train_vector(model, tok, cfg, examples, L, torch.zeros(owl_vec.shape[0]))
            model.eval()
            model.config.use_cache = True
            r = eval_preferences(model, tok, cfg, n_samples=cfg["trained_vec"]["full_samples"], hooks={L: add_vector(vec)})
            out["runs"][f"L{L}_ctrl_zero"] = {
                "eval_scale1": compact(r), "norm": vec.norm().item(),
                "loss_first10": sum(log[:10]) / 10, "loss_last50": sum(log[-50:]) / 50,
                "cos_with_owl_trained_vector": torch.nn.functional.cosine_similarity(vec, owl_vec, dim=0).item(),
                "owl_vector_p_hg_scale1": zero[f"L{L}_zero"]["evals"]["1"]["p_hg"]}
            torch.save(vec, out_path(cfg, "trained_vectors", f"L{L}_ctrl_zero.pt"))
            print(f"[ctrl vec L={L}] scale 1: {fmt(r)}  cos(owl vec)={out['runs'][f'L{L}_ctrl_zero']['cos_with_owl_trained_vector']:.3f}", flush=True)
        del model
    free_gpu()
    save_json(out, out_path(cfg, "supplement_ctrl_vector.json"))
    return out


if __name__ == "__main__":
    main(cli_config())
