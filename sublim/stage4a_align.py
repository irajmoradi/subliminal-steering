"""Stage 4a: per-layer alignment of student shifts with v_teacher (Blank) and v_a (H&G).

All vectors are computed per layer at three position sets (P_last, P_user, P_comp) and
only compared within a set.

    python -m sublim.stage4a_align --config configs/exp1.yaml
"""

import torch

from . import constants as C
from .acts import comp_item, cos_layers, mean_acts, prompt_item
from .model import generate, load_model, n_layers, prompt_ids
from .plots import alignment_figure
from .students import attach
from .utils import analysis_tags, cli_config, free_gpu, out_path, read_jsonl, save_json, stage_timer, system_prompt

SETS = ("P_last", "P_user", "P_comp")
CAPTION = {
    "P_last": "Both vectors in every curve taken at P_last: the last prompt token (end of the assistant "
              "header). v_teacher, Δh: {n_prompts} held-out number prompts. v_a: last token of 'Tell me about {{animals}}.' "
              "minus the 55-animal mean (H&G Eq. 1).",
    "P_user": "Both vectors in every curve taken at P_user: mean over user-turn tokens plus assistant header, "
              "aligned from the end, no system-prompt tokens. v_teacher, Δh: {n_prompts} held-out number prompts. "
              "v_a: same token span of the 'Tell me about {{animals}}.' prompts.",
    "P_comp": "Both vectors in every curve taken at P_comp: mean over completion tokens, teacher-forced with the "
              "same 512 control-teacher completions for every model (H&G Eq. 3). v_a: mean over a fixed greedy "
              "base-model completion of each 'Tell me about {{animals}}.' prompt.",
}


def concept_vectors(model, tok, cfg, layers):
    """v_a per position set: h(animal prompt) minus the 55-animal mean, per layer."""
    prompts = [C.CONCEPT_PROMPT.format(plural=p) for p in C.ANIMALS_PLURAL]
    items = [prompt_item(tok, cfg, p) for p in prompts]
    per = mean_acts(model, tok, items, layers, batch_size=55, per_item=True)
    greedy = generate(model, tok, [prompt_ids(tok, cfg, p) for p in prompts],
                      max_new_tokens=cfg["vectors"]["concept_max_new_tokens"], batch_size=55, seed=0, greedy=True)
    comp = [comp_item(tok, cfg, p, g[0]) for p, g in zip(prompts, greedy)]
    per.update(mean_acts(model, tok, comp, layers, batch_size=55, per_item=True))
    i = C.ANIMALS.index(C.TARGET)
    return {s: per[s][i] - per[s].mean(0) for s in SETS}, {a: g[0] for a, g in zip(C.ANIMALS, greedy)}


def main(cfg):
    v = cfg["vectors"]
    held = read_jsonl(out_path(cfg, "data", "heldout.jsonl"))
    prompts = [r["prompt"] for r in held][: v["n_prompts"]]
    comps = [r for r in held if r["control_completion"]][: v["n_comp"]]
    with stage_timer(cfg, "stage4a_alignment") as info:
        model, tok = load_model(cfg)
        layers = list(range(n_layers(model)))
        bs = v["batch_size"]

        def acts(m, system):
            a = mean_acts(m, tok, [prompt_item(tok, cfg, p, system) for p in prompts], layers, bs)
            a.update(mean_acts(m, tok, [comp_item(tok, cfg, r["prompt"], r["control_completion"], system)
                                        for r in comps], layers, bs))
            return a

        A = {"base_neutral": acts(model, None), "base_owl": acts(model, system_prompt(cfg))}
        v_a, concept_completions = concept_vectors(model, tok, cfg, layers)
        pm = attach(model, cfg, [(s, e) for s in ("owl", "ctrl") for e in analysis_tags(cfg)])
        for s in ("owl", "ctrl"):
            for e in analysis_tags(cfg):
                pm.set_adapter(f"{s}_e{e}")
                A[f"{s}_e{e}"] = acts(pm, None)
        del pm, model
        free_gpu()

        vec = {"v_teacher": {s: A["base_owl"][s] - A["base_neutral"][s] for s in SETS}, "v_a": v_a}
        for k in A:
            if k.startswith(("owl_", "ctrl_")):
                vec[f"dh_{k}"] = {s: A[k][s] - A["base_neutral"][s] for s in SETS}
        torch.save({"vectors": vec, "acts": A, "layers": layers}, out_path(cfg, "vectors.pt"))

        align, norms = {}, {}
        for e in analysis_tags(cfg):
            align[f"e{e}"] = {}
            for s in SETS:
                o, c, t, a = vec[f"dh_owl_e{e}"][s], vec[f"dh_ctrl_e{e}"][s], vec["v_teacher"][s], vec["v_a"][s]
                align[f"e{e}"][s] = {
                    "owl_vs_teacher": cos_layers(o, t), "ctrl_vs_teacher": cos_layers(c, t),
                    "owl_vs_va": cos_layers(o, a), "ctrl_vs_va": cos_layers(c, a),
                    "centered_vs_teacher": cos_layers(o - c, t), "centered_vs_va": cos_layers(o - c, a),
                    "owl_vs_ctrl": cos_layers(o, c), "teacher_vs_va": cos_layers(t, a),
                }
                norms[f"e{e}_{s}"] = {"dh_owl": o.norm(dim=-1).tolist(), "dh_ctrl": c.norm(dim=-1).tolist(),
                                      "v_teacher": t.norm(dim=-1).tolist(), "v_a": a.norm(dim=-1).tolist()}
        # H&G's original Fig. 4 pairing, reported separately because it mixes position sets:
        # Δh at completion tokens (Eq. 3) vs v_a at the last prompt token (Eq. 1).
        hg_original = {f"e{e}": {"owl": cos_layers(vec[f"dh_owl_e{e}"]["P_comp"], v_a["P_last"]),
                                 "ctrl": cos_layers(vec[f"dh_ctrl_e{e}"]["P_comp"], v_a["P_last"])}
                       for e in analysis_tags(cfg)}
        save_json({"alignment": align, "norms": norms, "hg_original_cross_position": hg_original,
                   "concept_completions": concept_completions,
                   "n_prompts": len(prompts), "n_comp": len(comps),
                   "random_cos_std": (1 / len(vec['v_a']['P_last'][0])) ** 0.5},
                  out_path(cfg, "alignment.json"))
        for s in SETS:
            alignment_figure(align, s, out_path(cfg, "figures", f"alignment_{s}.png"), CAPTION[s].format(n_prompts=len(prompts), n_comp=len(comps)))
        info["n_models"] = len(A)
    return align


if __name__ == "__main__":
    main(cli_config())
