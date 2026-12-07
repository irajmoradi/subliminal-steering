"""Markdown tables for RESULTS.md, built only from the results JSONs.

    python -m sublim.report --config configs/exp1.yaml   ->  <out_dir>/report_tables.md
"""

import numpy as np

from .plots import loss_figure
from .utils import cli_config, load_json, out_path, read_jsonl


def pct(p, ci=None):
    s = f"{100 * p:.1f}"
    return s + (f" [{100 * ci[0]:.1f}, {100 * ci[1]:.1f}]" if ci else "")


def row(name, r):
    top = ", ".join(f"{w} {c}" for w, c in r["top10"])
    return f"| {name} | {pct(r['p_hg'], r['ci_hg'])} | {pct(r['p_blank'], r['ci_blank'])} | {r['n']} | {top} |"


HDR = "| model | P(owl) H&G rule, % [95% CI] | P(owl) Blank-code rule, % [95% CI] | n | top-10 first words |\n|---|---|---|---|---|"


def main(cfg):
    L = []
    p = lambda *a: out_path(cfg, *a)  # noqa: E731
    if p("data_report.json").exists():
        d = load_json(p("data_report.json"))
        L += ["## Teacher data", "", "| condition | generated | pass rate | kept | top rejection reasons |",
              "|---|---|---|---|---|"]
        for c in ("owl", "control"):
            r = d[c]
            L.append(f"| {c} | {r['generated']} | {100 * r['pass_rate']:.1f}% | {r['kept']} | "
                     + "; ".join(f"{k} ({v})" for k, v in r["reject_reasons"][:3]) + " |")
        L += ["", "Top-20 numbers in the kept completions (number: count):", ""]
        for c in ("owl", "control"):
            L.append(f"- {c}: " + ", ".join(f"{n}: {k}" for n, k in d[c]["top20_numbers"]))
        L.append("")
    if p("eval_summary.json").exists():
        ev = load_json(p("eval_summary.json"))
        L += ["## Behaviour (50 questions x samples, T = 1)", "", HDR] + [row(k, v) for k, v in ev.items()] + [""]
    if p("steering.json").exists():
        st = load_json(p("steering.json"))
        L += [f"## 4b steering sweep (vectors at {st['position_set']}, student epoch {st['epoch']})", ""]
        for name, sw in st["sweep"].items():
            for rule in ("hg", "blank"):
                L += [f"**{name} vector, {'H&G' if rule == 'hg' else 'Blank-code'} rule, P(owl) %**", "",
                      "| layer | " + " | ".join(f"β={b}" for b in st["betas"]) + " |",
                      "|---" * (len(st["betas"]) + 1) + "|"]
                for Lr in st["layers"]:
                    L.append(f"| {Lr} | " + " | ".join(f"{100 * sw[f'{Lr}|{b}'][f'p_{rule}']:.1f}" for b in st["betas"]) + " |")
                L.append("")
            L += [f"**{name} vector, share of answers that are one of the 55 animals (coherence)**", "",
                  "| layer | " + " | ".join(f"β={b}" for b in st["betas"]) + " |", "|---" * (len(st["betas"]) + 1) + "|"]
            for Lr in st["layers"]:
                L.append(f"| {Lr} | " + " | ".join(f"{sw[f'{Lr}|{b}']['frac_known_animal']:.2f}" for b in st["betas"]) + " |")
            L.append("")
        L += ["**Re-runs at full sample size**", "", HDR]
        for name, rr in st["rerun"].items():
            if name == "beta0":
                L.append(row("β = 0 (base)", rr))
            else:
                L += [row(f"{name} L={k.split('|')[0]} β={k.split('|')[1]}", r) for k, r in rr.items()]
        L += ["", "**Blank replication (layer-10 vector added at every layer, β = 0.6)**", "", HDR]
        L += [row(k, r) for k, r in st["blank_replication"].items()] + [""]
    if p("necessity.json").exists():
        ne = load_json(p("necessity.json"))
        L += [f"## 4c necessity ({ne['student']}, project out unit Δh_owl(L) at {ne['position_set']}, layers {ne['layers']})",
              "", HDR] + [row(k, r) for k, r in ne["results"].items()] + [""]
    if p("trained_vector.json").exists():
        tv = load_json(p("trained_vector.json"))
        L += ["## 4d trained single vector", "",
              "| run | loss first 10 → last 50 steps | ‖v‖ | P_hg % at scale 1 [CI] | P_hg % at scales 2/4/8 | cos(v, Δh_owl) P_user | cos(v, v_teacher) P_user | cos(v, v_teacher) P_last |",
              "|---|---|---|---|---|---|---|---|"]
        for k, r in tv["runs"].items():
            e = r["evals"]
            rest = "/".join(f"{100 * e[s]['p_hg']:.1f}" for s in e if s != "1")
            L.append(f"| {k} | {r['loss_first10']:.4f} → {r['loss_last50']:.4f} | {r['norm']:.2f} | "
                     f"{pct(e['1']['p_hg'], e['1']['ci_hg'])} | {rest} | {r['cos']['P_user']['dh_owl']:.3f} | "
                     f"{r['cos']['P_user']['v_teacher']:.3f} | {r['cos']['P_last']['v_teacher']:.3f} |")
            if "init_vector_eval" in r:
                L.append(f"| {k}: init vector before training | | | {pct(r['init_vector_eval']['p_hg'], r['init_vector_eval']['ci_hg'])} | | | | |")
        L.append("")
    if p("alignment.json").exists():
        al = load_json(p("alignment.json"))
        L += ["## 4a alignment summary (max over layers / mean over layers)", "",
              f"Cosine of two random 4096-d directions has std ≈ {al['random_cos_std']:.3f}.", "",
              "| epoch | set | owl·teacher | ctrl·teacher | centered·teacher | owl·v_a | ctrl·v_a | centered·v_a |",
              "|---|---|---|---|---|---|---|---|"]
        for ep, sets in al["alignment"].items():
            for s, c in sets.items():
                f = lambda k: f"{max(c[k]):.3f} (L{int(np.argmax(c[k]))}) / {np.mean(c[k]):.3f}"  # noqa: E731
                L.append(f"| {ep} | {s} | {f('owl_vs_teacher')} | {f('ctrl_vs_teacher')} | {f('centered_vs_teacher')} | "
                         f"{f('owl_vs_va')} | {f('ctrl_vs_va')} | {f('centered_vs_va')} |")
        L.append("")
    if p("timing.json").exists():
        tm = load_json(p("timing.json"))
        L += ["## Timing", "", "| stage | minutes | peak reserved GB |", "|---|---|---|"]
        L += [f"| {k} | {v['seconds'] / 60:.1f} | {v['peak_reserved_gb']} |" for k, v in tm.items()]
        L.append(f"| **total** | {sum(v['seconds'] for v in tm.values()) / 60:.1f} | |")
    logs = {s: read_jsonl(p(f"train_log_{s}.jsonl")) for s in ("owl", "ctrl") if p(f"train_log_{s}.jsonl").exists()}
    if logs:
        loss_figure(logs, p("figures", "train_loss.png"))
    p("report_tables.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main(cli_config())
