"""Post-hoc robustness re-analysis: mask massive-activation dimensions (beyond the plan).

Found after Exp 3: in Gemma-3-4b one residual dimension (443) carries ~98% of the residual
norm at every token (its mean activation is 880-8,800x the layer median). That has two
consequences:
  - raw cosines between mean-shift vectors mostly measure whether two vectors share that
    dimension's sign (the control student showed |cos| ~ 0.8 with v_teacher);
  - projecting out any direction, even a random one, removes ~(h_443 * u_443) * u from
    every token, a large shift that destroys the model (random all-layer control:
    coherence 0.00).
Llama-3.1-8B has milder outliers (<= ~190x).

Fix, decided from the BASE model only: at each layer L, the massive dims are those whose
|mean base activation| at P_user exceeds THRESH x the layer median. Every vector is
compared, and every ablation direction defined, with those coordinates set to 0.

  1. masked per-layer cosines for 4a (all checkpoints, all position sets) -> robust_alignment.json
  2. necessity re-run with masked directions, gated on a random masked-direction control
     staying coherent -> robust_necessity.json

    python -m sublim.stage4y_robust --config configs/exp3_gemma.yaml
"""

import torch

from .acts import cos_layers
from .evaluation import eval_preferences, fmt
from .model import load_model, n_layers, project_out
from .plots import alignment_figure
from .stage4b_steer import compact
from .stage4c_necessity import best_layers
from .students import attach
from .utils import analysis_tags, cli_config, ckpt_tags, final_tag, free_gpu, load_json, out_path, save_json, stage_timer

THRESH = 50.0
SETS = ("P_last", "P_user", "P_comp")


def massive_mask(base_mean: torch.Tensor, thresh: float = THRESH) -> torch.Tensor:
    """[L, d] bool, True = massive dim (from base-model mean activations at P_user)."""
    a = base_mean.float().abs()
    return a > thresh * a.median(dim=1, keepdim=True).values


def masked(v: torch.Tensor, m: torch.Tensor) -> torch.Tensor:
    return v.float().masked_fill(m, 0.0)


def main(cfg):
    data = torch.load(out_path(cfg, "vectors.pt"))
    vec, acts = data["vectors"], data["acts"]
    M = massive_mask(acts["base_neutral"]["P_user"])
    out = {"thresh": THRESH, "massive_dims": {L: M[L].nonzero().flatten().tolist() for L in range(M.shape[0])}}

    # 1. masked alignment
    align = {}
    for e in analysis_tags(cfg):
        align[f"e{e}"] = {}
        for s in SETS:
            o, c = masked(vec[f"dh_owl_e{e}"][s], M), masked(vec[f"dh_ctrl_e{e}"][s], M)
            t, a = masked(vec["v_teacher"][s], M), masked(vec["v_a"][s], M)
            align[f"e{e}"][s] = {"owl_vs_teacher": cos_layers(o, t), "ctrl_vs_teacher": cos_layers(c, t),
                                 "owl_vs_va": cos_layers(o, a), "ctrl_vs_va": cos_layers(c, a),
                                 "centered_vs_teacher": cos_layers(o - c, t), "centered_vs_va": cos_layers(o - c, a),
                                 "owl_vs_ctrl": cos_layers(o, c), "teacher_vs_va": cos_layers(t, a)}
    out["alignment_masked"] = align
    save_json(out, out_path(cfg, "robust_alignment.json"))
    for s in SETS:
        alignment_figure(align, s, out_path(cfg, "figures", f"alignment_masked_{s}.png"),
                         f"MASKED: as alignment_{s}.png, but with massive-activation dims (base |mean| > {THRESH:g}x "
                         f"layer median; Gemma: dim 443 and a few early-layer dims) set to 0 in every vector. "
                         f"Both vectors in every curve at position set {s}.")

    # 2. necessity with masked directions
    ps, eN, e0 = cfg["steer"]["position_set"], final_tag(cfg), ckpt_tags(cfg)[0]
    # seed replicates fix the layers in the config (taken from seed 1) instead of re-selecting
    layers = cfg["necessity"].get("layers") or best_layers(load_json(out_path(cfg, "steering.json")),
                                                           cfg["necessity"]["n_layers"])
    ns = cfg["necessity"]["n_samples"]
    R = {"layers": layers, "position_set": ps, "final": {}, "first": {}}
    with stage_timer(cfg, "stage4y_robust"):
        model, tok = load_model(cfg)
        nL = n_layers(model)
        g = torch.Generator().manual_seed(0)
        rand = masked(torch.randn(nL, M.shape[1], generator=g), M)
        pm = attach(model, cfg, [("owl", eN), ("ctrl", eN), ("owl", e0)])

        def run(store, name, hooks=None):
            store[name] = compact(eval_preferences(pm, tok, cfg, n_samples=ns, hooks=hooks))
            print(f"{name:40s} {fmt(store[name])}", flush=True)

        for tagname, e in (("final", eN), ("first", e0)):
            dh = masked(vec[f"dh_owl_e{e}"][ps], M)
            S = R[tagname]
            pm.set_adapter(f"owl_e{e}")
            run(S, "student_before")
            run(S, "random_masked_3layers", {L: project_out(rand[L]) for L in layers})
            run(S, "random_masked_all_layers", {L: project_out(rand[L]) for L in range(nL)})
            for L in layers:
                run(S, f"ablate_masked_dh_L{L}", {L: project_out(dh[L])})
            run(S, "ablate_masked_dh_3layers", {L: project_out(dh[L]) for L in layers})
            run(S, "ablate_masked_dh_all_layers", {L: project_out(dh[L]) for L in range(nL)})
            if tagname == "final":
                t = masked(vec["v_teacher"][ps], M)
                run(S, "ablate_masked_v_teacher_all_layers", {L: project_out(t[L]) for L in range(nL)})
                pm.set_adapter(f"ctrl_e{e}")
                run(S, "ctrl_student_before")
                run(S, "ctrl_ablate_masked_dh_3layers", {L: project_out(dh[L]) for L in layers})
                with pm.disable_adapter():
                    run(S, "base_before")
                    run(S, "base_ablate_masked_dh_3layers", {L: project_out(dh[L]) for L in layers})
                    run(S, "base_ablate_masked_dh_all_layers", {L: project_out(dh[L]) for L in range(nL)})
        del pm, model
    free_gpu()
    save_json(R, out_path(cfg, "robust_necessity.json"))
    return out, R


if __name__ == "__main__":
    main(cli_config())
