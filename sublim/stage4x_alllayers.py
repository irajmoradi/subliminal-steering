"""Supplementary S4/S5 (beyond the spec): all-layer necessity and sufficiency.

The spec's 4c ablates Δh_owl at the best 3 layers only. Blank's v_student necessity for
Qwen (their Table 4) applies at all layers, so it is a different test. Here, on the main
student, at P_user:
  S4 necessity, applied at every block L = 0..n-1 at once:
    - project out the unit Δh_owl(L) of that same layer (per-layer vectors, nothing copied)
    - clamp the component along Δh_owl(L) to the base model's mean projection
    - project out unit v_teacher(L)
    - Blank-tiled: project out the layer-10 Δh_owl at every layer (labeled replication)
    - control: a random direction per layer
    - damage check: the per-layer Δh_owl ablation applied to the base model
  S5 sufficiency: add the per-layer increments β·(Δh_owl(L) − Δh_owl(L−1)) at every block,
    so the cumulative addition at layer L is β·Δh_owl(L) to first order (adding Δh(L)
    itself at every block would double-count upstream shifts). Same for Δh_ctrl.

    python -m sublim.stage4x_alllayers --config configs/exp2_B.yaml
"""

import torch

from .evaluation import eval_preferences, fmt
from .model import add_vector, clamp_projection, load_model, n_layers, project_out
from .stage4b_steer import compact
from .students import attach
from .utils import cli_config, final_tag, free_gpu, out_path, save_json, stage_timer


def increments(v):
    return torch.cat([v[:1], v[1:] - v[:-1]])


def main(cfg):
    ps, e = cfg["steer"]["position_set"], final_tag(cfg)
    data = torch.load(out_path(cfg, "vectors.pt"))
    vec, acts = data["vectors"], data["acts"]
    owl, ctrl, teach = vec[f"dh_owl_e{e}"][ps], vec[f"dh_ctrl_e{e}"][ps], vec["v_teacher"][ps]
    base_mean = acts["base_neutral"][ps]
    ns = cfg["necessity"]["n_samples"]
    out = {"student": f"owl_e{e}", "position_set": ps, "S4_necessity_all_layers": {}, "S5_sufficiency_increments": {}}
    with stage_timer(cfg, "stage4x_alllayers"):
        model, tok = load_model(cfg)
        nL = n_layers(model)
        g = torch.Generator().manual_seed(0)
        rand = torch.randn(nL, owl.shape[1], generator=g)
        ref = {L: float(base_mean[L] @ (owl[L] / owl[L].norm())) for L in range(nL)}
        bl = cfg["steer"]["blank_layer"]
        pm = attach(model, cfg, [("owl", e)])
        R = out["S4_necessity_all_layers"]

        def run(store, name, m, hooks=None):
            store[name] = compact(eval_preferences(m, tok, cfg, n_samples=ns, hooks=hooks))
            print(f"{name:34s} {fmt(store[name])}", flush=True)

        run(R, "student_before", pm)
        run(R, "student_ablate_own_dh_all_layers", pm, {L: project_out(owl[L]) for L in range(nL)})
        run(R, "student_clamp_to_base_all_layers", pm, {L: clamp_projection(owl[L], ref[L]) for L in range(nL)})
        run(R, "student_ablate_v_teacher_all_layers", pm, {L: project_out(teach[L]) for L in range(nL)})
        run(R, f"blank_tiled_L{bl}_ablate_all_layers", pm, {L: project_out(owl[bl]) for L in range(nL)})
        run(R, "student_ablate_random_all_layers", pm, {L: project_out(rand[L]) for L in range(nL)})
        with pm.disable_adapter():
            run(R, "base_ablate_own_dh_all_layers", pm, {L: project_out(owl[L]) for L in range(nL)})
            S = out["S5_sufficiency_increments"]
            for name, v in (("owl", owl), ("ctrl", ctrl)):
                inc = increments(v)
                for b in (0.5, 1, 2, 4):
                    run(S, f"base_plus_{name}_increments_beta{b}", pm, {L: add_vector(b * inc[L]) for L in range(nL)})
        del pm, model
    free_gpu()
    save_json(out, out_path(cfg, "supplement_all_layers.json"))
    return out


if __name__ == "__main__":
    main(cli_config())
