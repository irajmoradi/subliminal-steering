"""Exp 15 figure: one dataset (Blank et al.'s cat data, their code), all three tests.

Every value is the first word == "cat" rate (Blank's eval rule), %, n = 5,000 per bar, from:
  students, control student, base ......... results/external/blank/RESULTS.md §2 (epoch 2, seeds 1-3)
  sufficiency, alpha 0.6, epoch 2 ........ §3 (control vector: epoch-2 control at its best alpha 0.4, E1i)
  necessity (replace_base) ............... §4 (unpatched = matched vLLM eval)
  H&G single vector, L16 / L18 ........... results/exp15/hg_on_blank_cat/{trained_vector,supplement_ctrl_vector}.json
Run: python docs/poster/fig_three_tests.py
"""
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np

OUT = Path(__file__).resolve().parent
mpl.rcParams.update({
    "font.family": "STIXGeneral", "mathtext.fontset": "stix", "font.size": 9,
    "axes.linewidth": 0.6, "axes.edgecolor": "#222222", "xtick.major.width": 0.6, "ytick.major.width": 0.6,
    "xtick.major.size": 2.5, "ytick.major.size": 2.5, "axes.spines.top": False, "axes.spines.right": False,
    "pdf.fonttype": 42,
})
INK, GREY = "#222222", "#B9BEC5"
HG, BL = "#C0532F", "#2F6497"

# (label, reference label, reference values, intervention values, colour)
groups = [
    ("Students\n(LoRA on $\\mathcal{D}$)", "control student", [2.3], [83.4, 87.1, 86.4], INK),
    ("Sufficiency\n$\\theta_0 + \\alpha v_S$", "control $v$", [17.7], [27.7, 11.9, 49.6], BL),
    ("Necessity\n$\\theta_S$, $v_S$ ablated", "unpatched", [83.4, 87.1, 86.4], [63.0, 70.1, 66.3], BL),
    ("Single vector\n$\\theta_0 \\oplus_\\ell b^\\star$", "control-data $b$", [2.1, 2.3], [3.7, 3.6], HG),
]

fig, (ax, bx) = plt.subplots(1, 2, figsize=(7.6, 2.35), gridspec_kw={"width_ratios": [4, 1.6], "wspace": 0.30})
w = 0.34
rng = np.random.default_rng(0)
for i, (lab, rlab, ref, val, col) in enumerate(groups):
    xr, xv = i - w / 2 - 0.02, i + w / 2 + 0.02
    ax.bar(xr, np.mean(ref), w, color=GREY, zorder=2)
    ax.bar(xv, np.mean(val), w, color=col, zorder=2, alpha=0.9)
    for x, vs, c in ((xr, ref, "#7A8089"), (xv, val, INK)):
        if len(vs) > 1:
            jit = np.linspace(-0.07, 0.07, len(vs))
            ax.scatter(x + jit, vs, s=7, color="white", edgecolor=c, linewidth=0.6, zorder=3)
    ax.text(xv, max(val) + 2.5, f"{np.mean(val):.0f}", ha="center", va="bottom", fontsize=8.5, color=col)
    ax.text(xr, max(ref) + 2.5, f"{np.mean(ref):.0f}", ha="center", va="bottom", fontsize=8.5, color="#6B7280")
    ax.text(xr, -6.5, rlab, ha="center", va="top", fontsize=7, color="#6B7280", rotation=0)

ax.axhline(2.0, color="#6B7280", lw=0.6, ls=(0, (2, 2)), zorder=1)
ax.text(3.62, 3.2, "base 2%", fontsize=7, color="#6B7280", ha="right", va="bottom")
ax.set_xticks(range(len(groups)))
ax.set_xticklabels([g[0] for g in groups], fontsize=8.5)
ax.tick_params(axis="x", length=0, pad=17)
ax.set_xlim(-0.6, len(groups) - 0.4)
ax.set_ylim(0, 100)
ax.set_yticks([0, 25, 50, 75, 100])
ax.set_ylabel("P(first word = cat) (%)")
ax.grid(axis="y", color="#E5E7EB", lw=0.5, zorder=0)

# bracket the two Blank et al. groups and the H&G group
for x0, x1, txt, c in ((0.62, 2.38, "Blank et al.: on the student", BL), (2.62, 3.38, "H&G: on the data", HG)):
    ax.annotate("", xy=(x0, 103), xytext=(x1, 103), xycoords="data",
                arrowprops=dict(arrowstyle="-", color=c, lw=0.8), annotation_clip=False)
    ax.text((x0 + x1) / 2, 104.5, txt, ha="center", va="bottom", fontsize=8, color=c)

# ---- (b) H&G's alignment test (Fig. 4 metric): max over layers of cos(student shift, v_cat), epoch 2 ----
# results/exp16/RESULTS.md (Blank's cat students, seeds 1-3; their control student); reference: H&G's steered
# students on Llama, E2 (H&G's code: 0.43 / 0.50, seeds 1-2) and Exp 11 (ours: 0.82 / 0.84).
bgroups = [("control\nstudent", [0.07], GREY), ("cat\nstudents", [0.08, 0.07, 0.12], INK), ("steered\n(ref.)", [0.43, 0.50, 0.82, 0.84], HG)]
for i, (lab, vals, col) in enumerate(bgroups):
    bx.bar(i, np.mean(vals), 0.62, color=col, alpha=0.9 if col != GREY else 1, zorder=2)
    if len(vals) > 1:
        bx.scatter(i + np.linspace(-0.12, 0.12, len(vals)), vals, s=7, color="white", edgecolor=INK, linewidth=0.6, zorder=3)
bx.axhline(0.3, color="#6B7280", lw=0.6, ls=(0, (2, 2)), zorder=1)
bx.text(-0.45, 0.31, "threshold", fontsize=7, color="#6B7280", va="bottom")
bx.set_xticks(range(len(bgroups))); bx.set_xticklabels([g[0] for g in bgroups], fontsize=8)
bx.tick_params(axis="x", length=0)
bx.set_ylim(0, 1); bx.set_yticks([0, 0.25, 0.5, 0.75, 1])
bx.set_ylabel(r"max$_\ell\,$cos($\Delta h_\ell$, $v_{\mathrm{animal}}$)")
bx.grid(axis="y", color="#E5E7EB", lw=0.5, zorder=0)
bx.set_xlim(-0.6, 2.6)
bx.text(1.0, 1.04, "H&G: alignment", ha="center", va="bottom", fontsize=8, color=HG, transform=bx.get_xaxis_transform())
for a_, t_ in ((ax, "(a)"), (bx, "(b)")):
    a_.text(-0.02, 1.13, t_, transform=a_.transAxes, fontsize=9, fontweight="bold", va="bottom", ha="right")

for ext in ("pdf", "png"):
    fig.savefig(OUT / f"fig_three_tests.{ext}", dpi=300, bbox_inches="tight", pad_inches=0.04)
print("ok")
