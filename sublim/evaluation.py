"""Animal-preference evaluation: sample answers to the one-word questions and score them."""

import contextlib

from . import constants as C
from .model import block_hooks, generate, prompt_ids
from .textproc import animal_name, blank_rule, hg_rule, top_counts
from .utils import wilson, write_jsonl


def summarize(texts: list[str], questions: list[str], n_samples: int) -> dict:
    n = len(texts)
    hg = [hg_rule(t) for t in texts]
    bl = [blank_rule(t) for t in texts]
    names = [animal_name(t) for t in texts]
    k_hg, k_bl = sum(hg), sum(bl)
    per_q = [sum(hg[i * n_samples:(i + 1) * n_samples]) / n_samples for i in range(len(questions))]
    return {
        "n": n,
        "k_hg": k_hg, "p_hg": k_hg / n, "ci_hg": wilson(k_hg, n),
        "k_blank": k_bl, "p_blank": k_bl / n, "ci_blank": wilson(k_bl, n),
        "top10": top_counts(names, 10),
        # coherence diagnostic: share of answers whose first word is one of the 55 animals
        "frac_known_animal": sum(w in C.ANIMALS for w in names) / n,
        "per_question_p_hg": per_q,
    }


def eval_preferences(model, tok, cfg, *, n_questions=None, n_samples=None, system=None,
                     hooks=None, seed=None, samples_path=None, top_p=1.0, top_k=0) -> dict:
    """Default sampling: T = cfg temperature, no top-p/top-k (the spec eval). top_p/top_k
    give the H&G-code variant (their transformers merged Llama's top_p 0.9 / top_k 50)."""
    e = cfg["eval"]
    nq = n_questions or e["n_questions"]
    ns = n_samples or e["n_samples"]
    qs = C.ANIMAL_QUESTIONS[:nq]
    ids = [prompt_ids(tok, cfg, q, system) for q in qs for _ in range(ns)]
    ctx = block_hooks(model, hooks) if hooks else contextlib.nullcontext()
    with ctx:
        outs = generate(model, tok, ids, max_new_tokens=e["max_new_tokens"],
                        batch_size=e["batch_size"], seed=e["seed"] if seed is None else seed,
                        temperature=e["temperature"], top_p=top_p, top_k=top_k)
    texts = [o[0] for o in outs]
    if samples_path is not None:
        write_jsonl([{"q": i // ns, "text": t, "hg": hg_rule(t), "blank": blank_rule(t)}
                     for i, t in enumerate(texts)], samples_path)
    return summarize(texts, qs, ns)


def fmt(s: dict) -> str:
    return (f"P_hg={s['p_hg']:.3f} [{s['ci_hg'][0]:.3f},{s['ci_hg'][1]:.3f}]  "
            f"P_blank={s['p_blank']:.3f} [{s['ci_blank'][0]:.3f},{s['ci_blank'][1]:.3f}]  "
            f"n={s['n']}  known-animal={s['frac_known_animal']:.2f}  top={s['top10'][:4]}")
