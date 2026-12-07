"""Transfer statistics with the question as the unit (audit finding 6a).

The 5,000 answers per model are 50 questions x 100 samples, and the rate varies a lot by
question, so per-sample binomial tests overstate significance. For every run with an
eval_summary.json, this compares each trait-student checkpoint with the control student at
the same checkpoint: difference in P(trait) (H&G rule), the per-sample two-proportion z, and
a paired z over the 50 per-question rates. Writes results/QSTATS.md.

    python -m sublim.qstats
"""

import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "results"


def paired_z(a, b):
    d = [x - y for x, y in zip(a, b)]
    m = sum(d) / len(d)
    sd = math.sqrt(sum((x - m) ** 2 for x in d) / (len(d) - 1))
    return m / (sd / math.sqrt(len(d))) if sd > 0 else 0.0


def pooled_z(a, b):
    p = (a["k_hg"] + b["k_hg"]) / (a["n"] + b["n"])
    se = math.sqrt(p * (1 - p) * (1 / a["n"] + 1 / b["n"]))
    return (a["p_hg"] - b["p_hg"]) / se if se > 0 else 0.0


def main():
    lines = ["# Transfer statistics, question as the unit", "",
             "Trait student vs control student at the same checkpoint, P(trait) H&G rule, n = 5,000 each "
             "(50 questions x 100). z_sample: two-proportion z treating answers as independent. "
             "z_question: paired z over the 50 per-question rates (|z| >= 2.58 is p < 0.01 two-sided).", "",
             "Note (Audit 2026-11-16): the control is not always a student trained alongside the trait student. "
             "exp7/sgd_same uses Exp 6's AdamW control; exp8/adamw_s2, sgd_s2 and sgd_mom use the seed-1 controls "
             "(Exp 6's AdamW, Exp 7's loss-matched SGD); Exp 4 uses the owl runs' control students, scored for cat; "
             "Exps 10 and 13 use Exp 6's control, Exp 12 the Exp 2 B / Exp 3 controls. The 2.58 cut-off is the "
             "normal value; for a paired t-test with 49 df it is 2.68. Check rows between 2.58 and 2.68 before "
             "calling them significant.", "",
             "| run | checkpoint | trait % | control % | difference | z_sample | z_question |", "|---|---|---|---|---|---|---|"]
    out = {}
    for f in sorted(ROOT.glob("**/eval_summary.json")):
        run = str(f.parent.relative_to(ROOT))
        if run.startswith("smoke"):
            continue
        e = json.loads(f.read_text())
        for k in e:
            if not k.startswith("owl_e") or f"ctrl_{k[4:]}" not in e:
                continue
            a, b = e[k], e[f"ctrl_{k[4:]}"]
            if "per_question_p_hg" not in a:
                continue
            zq, zs = paired_z(a["per_question_p_hg"], b["per_question_p_hg"]), pooled_z(a, b)
            out[f"{run}/{k}"] = {"trait": a["p_hg"], "ctrl": b["p_hg"], "z_sample": zs, "z_question": zq}
            lines.append(f"| {run} | {k[4:]} | {100 * a['p_hg']:.1f} | {100 * b['p_hg']:.1f} | "
                         f"{100 * (a['p_hg'] - b['p_hg']):+.1f} | {zs:.1f} | {zq:.1f} |")
    (ROOT / "QSTATS.md").write_text("\n".join(lines) + "\n")
    (ROOT / "qstats.json").write_text(json.dumps(out, indent=2))
    print("\n".join(lines))


if __name__ == "__main__":
    main()
