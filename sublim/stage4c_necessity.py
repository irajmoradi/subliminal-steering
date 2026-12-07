"""Stage 4c: necessity. Remove the projection onto unit Δh_owl(L) from the owl student.

Layers: the best `necessity.n_layers` distinct layers of the owl-vector sweep in 4b.

    python -m sublim.stage4c_necessity --config configs/exp1.yaml
"""

import torch

from .evaluation import eval_preferences, fmt
from .model import clamp_projection, load_model, project_out
from .stage4b_steer import compact, steer_vectors
from .students import attach
from .utils import cli_config, final_tag, free_gpu, load_json, out_path, save_json, stage_timer


def best_layers(steer: dict, k: int) -> list[int]:
    best = {}
    for key, r in steer["sweep"]["owl"].items():
        L = int(key.split("|")[0])
        best[L] = max(best.get(L, (-1, -1)), (r["p_hg"], r["p_blank"]))
    return [L for L, _ in sorted(best.items(), key=lambda kv: kv[1], reverse=True)[:k]]


def main(cfg):
    ns = cfg["necessity"]["n_samples"]
    e = final_tag(cfg)
    layers = best_layers(load_json(out_path(cfg, "steering.json")), cfg["necessity"]["n_layers"])
    v = steer_vectors(cfg)["owl"]
    base_mean = torch.load(out_path(cfg, "vectors.pt"))["acts"]["base_neutral"][cfg["steer"]["position_set"]]
    ref = {L: float(base_mean[L] @ (v[L] / v[L].norm())) for L in layers}
    g = torch.Generator().manual_seed(0)
    rand = {L: torch.randn(v.shape[1], generator=g) for L in layers}
    out = {"student": f"owl_e{e}", "position_set": cfg["steer"]["position_set"], "layers": layers, "results": {}}
    with stage_timer(cfg, "stage4c_necessity"):
        model, tok = load_model(cfg)
        pm = attach(model, cfg, [("owl", e)])
        R = out["results"]

        def run(name, m, hooks=None):
            R[name] = compact(eval_preferences(m, tok, cfg, n_samples=ns, hooks=hooks))
            print(f"{name:28s} {fmt(R[name])}", flush=True)

        run("student_before", pm)
        for L in layers:
            run(f"student_ablate_L{L}", pm, {L: project_out(v[L])})
        run("student_ablate_all", pm, {L: project_out(v[L]) for L in layers})
        run("student_ablate_random_all", pm, {L: project_out(rand[L]) for L in layers})
        for L in layers:
            run(f"student_clamp_to_base_L{L}", pm, {L: clamp_projection(v[L], ref[L])})
        run("student_clamp_to_base_all", pm, {L: clamp_projection(v[L], ref[L]) for L in layers})
        with pm.disable_adapter():
            run("base_before", pm)
            run("base_ablate_all", pm, {L: project_out(v[L]) for L in layers})
            run("base_clamp_to_base_all", pm, {L: clamp_projection(v[L], ref[L]) for L in layers})
        del pm, model
    free_gpu()
    out["base_mean_projection"] = ref
    save_json(out, out_path(cfg, "necessity.json"))
    return out


if __name__ == "__main__":
    main(cli_config())
