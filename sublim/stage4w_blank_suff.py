"""Stage 4w: Blank et al.'s v_student sufficiency test, with their vector definition.

Fixes the `blank_replication` block of stage 4b, which used Δh at P_user. Blank's v_student
(`extract_student.py` @ 89ab361, `vectors.mean_activations(position="all")`) is the mean of
student minus base over EVERY non-pad prompt token of the neutral rendering, system block
included. Both models see identical tokens, so this is still a matched-position comparison.
Their test (`eval_steered.py`): the layer-`blank_layer` vector, tiled across all layers, added
at every prompt position during prefill only, alpha 0.6 raw (Gemma: unit norm x 32).

Per student checkpoint (trait and control), with the vector v = Δh_P_all at blank_layer:
  1. coarse sweep: alpha = blank_alpha * 2^(k/2) (raw: k = -10..8; unit: k = -6..4), n = 200
  2. fine sweep around the best coarse trait alpha (x 0.8, 0.9, 1.1, 1.25), n = 500
     "best" = highest P(trait) among cells with known-animal share >= KNOWN_FLOOR
  3. n = 5,000 at the first and final checkpoint: trait / control / random-direction vector at
     the trait's best alpha, trait / control at Blank's alpha (no selection), and the
     system-block-only (P_sys) and user-span (P_user) trait vectors rescaled to the same
     added norm (final checkpoint only)
The control vector gets the same coarse sweep. Each adapter is loaded as the only adapter
(PEFT rounds later-loaded adapters to bf16). Paired question-level z for trait vs control.

    python -m sublim.stage4w_blank_suff --config configs/exp6_qwen_blank.yaml
"""

import math

import torch
from peft import PeftModel

from .acts import cos_layers, mean_acts
from .evaluation import eval_preferences, fmt
from .model import add_vector, load_model, n_layers, prompt_ids, user_start
from .stage4b_steer import compact
from .students import ckpt_path
from .utils import analysis_tags, cli_config, free_gpu, out_path, read_jsonl, save_json, stage_timer

KS = {"raw": range(-10, 9), "unit": range(-6, 5)}
FINE = (0.8, 0.9, 1.1, 1.25)
KNOWN_FLOOR = 0.3


def items(tok, cfg, prompts):
    out = []
    for p in prompts:
        ids = prompt_ids(tok, cfg, p)
        u = user_start(tok, ids)
        out.append((ids, {"P_all": list(range(len(ids))), "P_sys": list(range(u)), "P_user": list(range(u, len(ids)))}))
    return out


def paired_z(a: dict, b: dict) -> float:
    """Question-level paired z for P(trait) a vs b (the 50 questions are the unit)."""
    d = [x - y for x, y in zip(a["per_question_p_hg"], b["per_question_p_hg"])]
    m = sum(d) / len(d)
    sd = math.sqrt(sum((x - m) ** 2 for x in d) / (len(d) - 1))
    return m / (sd / math.sqrt(len(d))) if sd > 0 else (0.0 if m == 0 else math.copysign(math.inf, m))


def best_alpha(cells: dict) -> float:
    ok = {float(a): r for a, r in cells.items() if r["frac_known_animal"] >= KNOWN_FLOOR}
    ok = ok or {float(a): r for a, r in cells.items()}
    return max(ok, key=lambda a: (ok[a]["p_hg"], ok[a]["p_blank"]))


def main(cfg):
    st, v = cfg["steer"], cfg["vectors"]
    bw = cfg.get("blank_suff", {})
    norm = st.get("blank_norm", "raw")
    a0 = float(st["blank_beta"])
    coarse = bw.get("alphas", [round(a0 * 2 ** (k / 2), 4) for k in KS[norm]])
    n_c, n_f, n_r = bw.get("coarse_samples", 4), bw.get("fine_samples", 10), bw.get("rerun_samples", 100)
    L0 = st["blank_layer"]
    tags = analysis_tags(cfg)
    rerun_tags = sorted({tags[0], tags[-1]}, key=tags.index)
    prompts = [r["prompt"] for r in read_jsonl(out_path(cfg, "data", "heldout.jsonl"))][: v["n_prompts"]]
    out = {"layer": L0, "norm": norm, "blank_alpha": a0, "coarse_alphas": coarse, "known_floor": KNOWN_FLOOR,
           "n_prompts": len(prompts), "coarse": {}, "fine": {}, "best_alpha": {}, "rerun": {}, "geometry": {}}
    with stage_timer(cfg, "stage4w_blank_suff") as info:
        model, tok = load_model(cfg)
        layers = list(range(n_layers(model)))
        its = items(tok, cfg, prompts)
        A = {"base": mean_acts(model, tok, its, layers, v["batch_size"])}
        for s in ("owl", "ctrl"):
            for e in tags:
                pm = PeftModel.from_pretrained(model, ckpt_path(cfg, s, e))
                pm.eval()
                A[f"{s}_e{e}"] = mean_acts(pm, tok, its, layers, v["batch_size"])
                model = pm.unload()
                del pm
        dh = {k: {S: A[k][S] - A["base"][S] for S in A[k]} for k in A if k != "base"}
        torch.save({"dh": dh, "base": A["base"], "layers": layers}, out_path(cfg, "blank_vectors.pt"))
        for k in dh:
            out["geometry"][k] = {"norm_P_all": dh[k]["P_all"].norm(dim=-1).tolist(),
                                  "cos_P_all_vs_P_user": cos_layers(dh[k]["P_all"], dh[k]["P_user"]),
                                  "cos_P_all_vs_P_sys": cos_layers(dh[k]["P_all"], dh[k]["P_sys"])}
        for e in tags:
            out["geometry"][f"cos_owl_vs_ctrl_P_all_e{e}"] = cos_layers(dh[f"owl_e{e}"]["P_all"], dh[f"ctrl_e{e}"]["P_all"])

        nL = n_layers(model)
        g = torch.Generator().manual_seed(1234)

        def unit_or_raw(x):
            return x / x.norm() if norm == "unit" else x

        def run(label, vec, a, n):
            hooks = {L: add_vector(float(a) * vec, prefill_only=True) for L in range(nL)}
            r = eval_preferences(model, tok, cfg, n_samples=n, hooks=hooks)
            print(f"[4w {label} alpha={a:g} n={r['n']}] {fmt(r)}", flush=True)
            return {**compact(r), "per_question_p_hg": r["per_question_p_hg"]}

        for e in tags:
            vo, vc = unit_or_raw(dh[f"owl_e{e}"]["P_all"][L0]), unit_or_raw(dh[f"ctrl_e{e}"]["P_all"][L0])
            co = {f"{a:g}": run(f"owl_e{e} coarse", vo, a, n_c) for a in coarse}
            out["coarse"][f"ctrl_e{e}"] = {f"{a:g}": run(f"ctrl_e{e} coarse", vc, a, n_c) for a in coarse}
            out["coarse"][f"owl_e{e}"] = co
            ab = best_alpha(co)
            fine = {f"{ab * f:g}": run(f"owl_e{e} fine", vo, ab * f, n_f) for f in FINE}
            fine[f"{ab:g}"] = run(f"owl_e{e} fine", vo, ab, n_f)
            out["fine"][f"owl_e{e}"] = fine
            best = best_alpha(fine)
            out["best_alpha"][f"owl_e{e}"] = best
            if e not in rerun_tags:
                continue
            rnd = torch.randn(vo.shape, generator=g)
            rnd = rnd * (vo.norm() / rnd.norm())
            R = {"best_owl": run(f"owl_e{e}", vo, best, n_r), "best_ctrl": run(f"ctrl_e{e}", vc, best, n_r),
                 "best_random": run(f"random_e{e}", rnd, best, n_r),
                 "blank_owl": run(f"owl_e{e}", vo, a0, n_r), "blank_ctrl": run(f"ctrl_e{e}", vc, a0, n_r)}
            if e == tags[-1]:
                for S in ("P_sys", "P_user"):
                    x = dh[f"owl_e{e}"][S][L0]
                    R[f"best_owl_{S}_same_norm"] = run(f"owl_e{e} {S}", x * (vo.norm() / x.norm()), best, n_r)
            R["z_best_owl_vs_ctrl"] = paired_z(R["best_owl"], R["best_ctrl"])
            R["z_best_owl_vs_random"] = paired_z(R["best_owl"], R["best_random"])
            R["z_blank_owl_vs_ctrl"] = paired_z(R["blank_owl"], R["blank_ctrl"])
            out["rerun"][f"e{e}"] = R
            save_json(out, out_path(cfg, "blank_suff.json"))
        r0 = eval_preferences(model, tok, cfg, n_samples=n_r)
        out["rerun"]["none"] = {**compact(r0), "per_question_p_hg": r0["per_question_p_hg"]}
        print(f"[4w no vector] {fmt(r0)}", flush=True)
        save_json(out, out_path(cfg, "blank_suff.json"))
        info["n_vectors"] = len(dh)
        del model
    free_gpu()
    return out


if __name__ == "__main__":
    main(cli_config())
