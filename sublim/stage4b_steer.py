"""Stage 4b: steering sufficiency on the BASE model, full layer x beta sweep.

Adds beta * v(L) at the output of block L only, at every position (prompt and generated).
Vectors (all at position set P_user, final student epoch): Δh_owl, Δh_ctrl, v_teacher.

    python -m sublim.stage4b_steer --config configs/exp1.yaml
"""

import time

import torch

from .evaluation import eval_preferences, fmt
from .model import add_vector, load_model, n_layers
from .plots import steer_heatmaps
from .utils import cli_config, final_tag, free_gpu, out_path, save_json, stage_timer


def steer_vectors(cfg):
    vec = torch.load(out_path(cfg, "vectors.pt"))["vectors"]
    s, e = cfg["steer"]["position_set"], final_tag(cfg)
    return {"owl": vec[f"dh_owl_e{e}"][s], "ctrl": vec[f"dh_ctrl_e{e}"][s], "teacher": vec["v_teacher"][s]}


def compact(r):
    return {k: r[k] for k in ("n", "k_hg", "p_hg", "ci_hg", "k_blank", "p_blank", "ci_blank",
                              "frac_known_animal", "top10")}


def main(cfg):
    st = cfg["steer"]
    V = steer_vectors(cfg)
    out = {"position_set": st["position_set"], "epoch": final_tag(cfg),
           "layers": st["layers"], "betas": st["betas"], "sweep": {}, "rerun": {}, "blank_replication": {}}
    with stage_timer(cfg, "stage4b_steering") as info:
        model, tok = load_model(cfg)
        assert max(st["layers"]) < n_layers(model)
        t_cfg = []
        for name in st["vectors"]:
            v = V[name]
            out["sweep"][name] = {}
            for L in st["layers"]:
                for b in st["betas"]:
                    t0 = time.time()
                    r = eval_preferences(model, tok, cfg, n_samples=st["n_samples"],
                                         hooks={L: add_vector(b * v[L])})
                    t_cfg.append(time.time() - t0)
                    out["sweep"][name][f"{L}|{b}"] = compact(r)
                    print(f"[{name}] L={L:2d} beta={b:<4} {fmt(r)}", flush=True)
            ranked = sorted(out["sweep"][name].items(), key=lambda kv: (kv[1]["p_hg"], kv[1]["p_blank"]), reverse=True)
            out["rerun"][name] = {}
            for key, _ in ranked[: st["n_rerun"]]:
                L, b = key.split("|")
                r = eval_preferences(model, tok, cfg, n_samples=st["rerun_samples"],
                                     hooks={int(L): add_vector(float(b) * v[int(L)])})
                out["rerun"][name][key] = compact(r)
                print(f"[{name}] RERUN L={L} beta={b} {fmt(r)}", flush=True)
        r0 = eval_preferences(model, tok, cfg, n_samples=st["rerun_samples"])
        out["rerun"]["beta0"] = compact(r0)
        print(f"[beta=0] {fmt(r0)}", flush=True)

        # Blank's Table 4 setting (layer-10 vector at ALL layers, beta 0.6) but with the P_user vector.
        # NOT Blank's v_student, which averages over every prompt token: see stage4w_blank_suff.py.
        nL = n_layers(model)
        for name in ("owl", "ctrl"):
            src = V[name][st["blank_layer"]]
            if st.get("blank_norm", "raw") == "unit":  # Blank Table 4, Gemma: "32 (unit)"
                src = src / src.norm()
            for mode, prefill in (("prefill_only", True), ("all_positions", False)):
                if name == "ctrl" and not prefill:
                    continue
                hooks = {L: add_vector(st["blank_beta"] * src, prefill_only=prefill) for L in range(nL)}
                r = eval_preferences(model, tok, cfg, n_samples=st["rerun_samples"], hooks=hooks)
                out["blank_replication"][f"{name}_{mode}"] = compact(r)
                print(f"[Blank replication {name} {mode}] {fmt(r)}", flush=True)
        del model
        info["sec_per_sweep_config"] = round(sum(t_cfg) / len(t_cfg), 2)
        info["n_sweep_configs"] = len(t_cfg)
    free_gpu()

    save_json(out, out_path(cfg, "steering.json"))
    table = {n: {rule: [[out["sweep"][n][f"{L}|{b}"][f"p_{rule}"] for b in st["betas"]] for L in st["layers"]]
                 for rule in ("hg", "blank")} for n in st["vectors"]}
    steer_heatmaps(table, st["layers"], st["betas"], out_path(cfg, "figures", "steering_heatmap.png"),
                   "Base model + β·v(L) at block L, every position",
                   f"Vectors at position set {st['position_set']}: Δh_owl / Δh_ctrl = student minus base "
                   f"(epoch {out['epoch']}), v_teacher = owl-system minus neutral on base. "
                   f"Cell = P(owl) in %, {st['n_samples']} samples x 50 questions.")
    return out


if __name__ == "__main__":
    main(cli_config())
