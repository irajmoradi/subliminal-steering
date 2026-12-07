"""Across-seed summary for the training-seed replicates (same teacher data, seeds 1-3).

Every metric is computed the same way for each seed, at cells/layers fixed from seed 1.
Prints mean ± sd and min-max over the seeds that exist, and writes results/seeds/SEEDS.md
and results/seeds/seeds.json.

    python -m sublim.aggregate_seeds
"""

import json
import statistics as st
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "results"
MODELS = {"Llama-3.1-8B": ["exp2/B", "exp2/B_s2", "exp2/B_s3"],
          "Gemma-3-4B": ["exp3/gemma", "exp3/gemma_s2", "exp3/gemma_s3"]}
TAGS = ["0p5", "1", "1p5", "2"]


def load(d, f):
    p = ROOT / d / f
    return json.loads(p.read_text()) if p.exists() else None


UPPER = set()  # (run dir, metric) cells whose clean value is only a top-10 upper bound


def clean(d, path_file, key):
    """P_clean (%) from rescored.json for one eval cell. Cells where the target is not in the
    eval's top 10 are upper bounds (`exact` False); they are recorded in UPPER and shown as "≤"."""
    r = load(d, "rescored.json")
    if r is None or path_file not in r["files"] or key not in r["files"][path_file]:
        return None
    c = r["files"][path_file][key]
    if not c.get("exact", True):
        UPPER.add((d, path_file, key))
    return 100 * c["p_clean"]


def stage3_clean(d, model):
    r = load(d, "rescored.json")
    if r is None:
        return None
    m = {c["model"]: c for c in r["stage3_raw_recount"]}
    return 100 * m[model]["p_clean_raw"] if model in m else None


def metrics(d):
    out = _metrics(d)
    out["_upper"] = sorted(k for k in out if (d, k) in _UPPER_KEYS)
    return out


_UPPER_KEYS = set()


def _clean_m(d, out, name, path_file, key):
    n0 = len(UPPER)
    out[name] = clean(d, path_file, key)
    if len(UPPER) > n0:
        _UPPER_KEYS.add((d, name))


def _metrics(d):
    out = {}
    for t in TAGS:
        out[f"transfer: owl e{t}"] = stage3_clean(d, f"owl_e{t}")
    out["transfer: ctrl e2"] = stage3_clean(d, "ctrl_e2")
    ra = load(d, "robust_alignment.json")
    if ra:
        c = ra["alignment_masked"]["e2"]["P_user"]
        out["align (masked, P_user, e2): mean cos(dh_owl, v_teacher)"] = st.mean(c["owl_vs_teacher"])
        out["align: max cos(dh_owl, v_teacher)"] = max(c["owl_vs_teacher"])
        out["align: mean cos(dh_ctrl, v_teacher)"] = st.mean(c["ctrl_vs_teacher"])
        out["align: max cos(dh_owl, v_a)"] = max(c["owl_vs_va"])
    ss = load(d, "seed_sufficiency.json")
    if ss:
        for k in ss["single_layer"]:
            _clean_m(d, out, f"suff: {k} (clean)", "seed_sufficiency.json", f"single_layer/{k}")
        for k in ss["increments"]:
            _clean_m(d, out, f"suff: all-layer increments {k} (clean)", "seed_sufficiency.json", f"increments/{k}")
    rn = load(d, "robust_necessity.json")
    if rn:
        for ph in ("final", "first"):
            for k in ("student_before", "random_masked_3layers", "random_masked_all_layers",
                      "ablate_masked_dh_3layers", "ablate_masked_dh_all_layers"):
                if k in rn[ph]:
                    _clean_m(d, out, f"necessity ({ph}): {k} (clean)", "robust_necessity.json", f"{ph}/{k}")
    return out


def main():
    res, lines = {}, ["# Training-seed replicates (same teacher data; cells and layers fixed from seed 1)", "",
                      "Values in %, except cosines. Clean = first word is \"owl\". sd = sample standard deviation over seeds.",
                      "\"≤\" = top-10 upper bound (the target was not among the eval's 10 most frequent answers).", ""]
    for model, dirs in MODELS.items():
        per = {d: metrics(d) for d in dirs if (ROOT / d / "rescored.json").exists()}
        res[model] = per
        if not per:
            continue
        seeds = list(per)
        keys = [k for k in next(iter(per.values())) if k != "_upper"]
        lines += [f"## {model} ({len(seeds)} seeds: {', '.join(seeds)})", "",
                  "| metric | " + " | ".join(f"seed {i + 1}" for i in range(len(seeds))) + " | mean ± sd | min–max |",
                  "|---" * (len(seeds) + 3) + "|"]
        for k in keys:
            vals = [per[s].get(k) for s in seeds]
            ok = [v for v in vals if v is not None]
            fmt = (lambda v: f"{v:.2f}") if k.startswith("align") else (lambda v: f"{v:.1f}")
            cells = [("≤ " if k in per[sd]["_upper"] else "") + fmt(v) if v is not None else "–" for sd, v in zip(seeds, vals)]
            # any upper-bound cell makes the summary an upper bound too (audit 2026-11-13)
            ub = "≤ " if any(k in per[sd]["_upper"] for sd, v in zip(seeds, vals) if v is not None) else ""
            summ = f"{ub}{fmt(st.mean(ok))} ± {fmt(st.stdev(ok))}" if len(ok) > 1 else (ub + fmt(ok[0]) if ok else "–")
            rng = f"{ub}{fmt(min(ok))}–{fmt(max(ok))}" if ok else "–"
            lines.append(f"| {k} | " + " | ".join(cells) + f" | {summ} | {rng} |")
        lines.append("")
    (ROOT / "seeds").mkdir(exist_ok=True)
    (ROOT / "seeds" / "seeds.json").write_text(json.dumps(res, indent=2))
    (ROOT / "seeds" / "SEEDS.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
