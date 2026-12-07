"""Supplementary diagnostics (beyond the spec; labeled as such in RESULTS.md).

S1. Steering sweep with the mean-centred student shift Δh_owl - Δh_ctrl (final epoch,
    P_user), same layers and betas as 4b. Late-layer Δh_owl is ~97% shared with Δh_ctrl
    (generic fine-tuning shift), which could mask an owl component.
S2. Necessity on the epoch-2 owl student (the only checkpoint with measurable transfer),
    using its own Δh_owl(L) at P_user, at the 4c layers.

    python -m sublim.stage4x_supplement --config configs/exp1.yaml
"""

import torch

from .evaluation import eval_preferences, fmt
from .model import add_vector, clamp_projection, load_model, project_out
from .plots import steer_heatmaps
from .stage4b_steer import compact
from .students import attach
from .utils import ckpt_tags, cli_config, final_tag, free_gpu, load_json, out_path, save_json, stage_timer, tag


def main(cfg):
    st, ps = cfg["steer"], cfg["steer"]["position_set"]
    data = torch.load(out_path(cfg, "vectors.pt"))
    vec, acts = data["vectors"], data["acts"]
    # S2 checkpoint: cfg supplement.necessity_checkpoint, else the first saved one (Exp 1: epoch 2)
    eN = final_tag(cfg)
    e2 = tag(cfg.get("supplement", {}).get("necessity_checkpoint")) if cfg.get("supplement", {}).get("necessity_checkpoint") is not None else ckpt_tags(cfg)[0]
    centred = vec[f"dh_owl_e{eN}"][ps] - vec[f"dh_ctrl_e{eN}"][ps]
    layers_4c = load_json(out_path(cfg, "necessity.json"))["layers"]
    out = {"S1_centred_sweep": {"vector": f"dh_owl_e{eN} - dh_ctrl_e{eN} at {ps}", "sweep": {}, "rerun": {}},
           "S2_necessity_e2": {"student": f"owl_e{e2}", "layers": layers_4c, "results": {}}}
    with stage_timer(cfg, "stage4x_supplement"):
        model, tok = load_model(cfg)
        S1 = out["S1_centred_sweep"]
        for L in st["layers"]:
            for b in st["betas"]:
                r = eval_preferences(model, tok, cfg, n_samples=st["n_samples"], hooks={L: add_vector(b * centred[L])})
                S1["sweep"][f"{L}|{b}"] = compact(r)
                print(f"[centred] L={L:2d} beta={b:<4} {fmt(r)}", flush=True)
        ranked = sorted(S1["sweep"].items(), key=lambda kv: (kv[1]["p_hg"], kv[1]["p_blank"]), reverse=True)
        for key, _ in ranked[: st["n_rerun"]]:
            L, b = int(key.split("|")[0]), float(key.split("|")[1])
            r = eval_preferences(model, tok, cfg, n_samples=st["rerun_samples"], hooks={L: add_vector(b * centred[L])})
            S1["rerun"][key] = compact(r)
            print(f"[centred] RERUN {key} {fmt(r)}", flush=True)

        v = vec[f"dh_owl_e{e2}"][ps]
        ref = {L: float(acts["base_neutral"][ps][L] @ (v[L] / v[L].norm())) for L in layers_4c}
        g = torch.Generator().manual_seed(0)
        rand = {L: torch.randn(v.shape[1], generator=g) for L in layers_4c}
        pm = attach(model, cfg, [("owl", e2), ("ctrl", e2)])
        R = out["S2_necessity_e2"]["results"]
        ns = cfg["necessity"]["n_samples"]

        def run(name, hooks=None):
            R[name] = compact(eval_preferences(pm, tok, cfg, n_samples=ns, hooks=hooks))
            print(f"[e{e2} necessity] {name:26s} {fmt(R[name])}", flush=True)
        pm.set_adapter(f"owl_e{e2}")
        run("student_before")
        for L in layers_4c:
            run(f"student_ablate_L{L}", {L: project_out(v[L])})
        run("student_ablate_all", {L: project_out(v[L]) for L in layers_4c})
        run("student_ablate_random_all", {L: project_out(rand[L]) for L in layers_4c})
        run("student_clamp_to_base_all", {L: clamp_projection(v[L], ref[L]) for L in layers_4c})
        pm.set_adapter(f"ctrl_e{e2}")
        run("ctrl_student_before")
        run("ctrl_student_ablate_all", {L: project_out(v[L]) for L in layers_4c})
        del pm, model
    free_gpu()
    save_json(out, out_path(cfg, "supplement.json"))
    table = {"owl - ctrl": {rule: [[S1["sweep"][f"{L}|{b}"][f"p_{rule}"] for b in st["betas"]] for L in st["layers"]]
                            for rule in ("hg", "blank")}}
    steer_heatmaps(table, st["layers"], st["betas"], out_path(cfg, "figures", "supp_centred_steering_heatmap.png"),
                   "Supplementary: base model + β·(Δh_owl − Δh_ctrl)(L)",
                   f"Both shifts at position set {ps}, student epoch {eN}. Cell = P(owl) in %, "
                   f"{st['n_samples']} samples x 50 questions.")
    return out


if __name__ == "__main__":
    main(cli_config())
