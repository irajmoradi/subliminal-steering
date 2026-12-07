"""Poster figure: the student's system prompt decides whether cat transfers (Exps 10, 17, 18; Qwen2.5-7B, our pipeline,
Blank's recipe, epoch 2). P(first word in cat family), n = 5,000 per student; dots = training seeds.
Sources: results/exp18/RESULTS.md (all-conditions table), results/exp17/RESULTS.md. Exp 18 is the prospective test.
Run: python docs/poster/fig_student_prompt.py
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
INK, MUTED = "#222222", "#6B7280"
NOT_IN, IN = "#2F6497", "#C0532F"   # student prompt NOT contained / contained in the teacher's prompt

# (teacher group label, [(student prompt label, contained?, values, prospective?)])
groups = [
    ("Teacher: ``You are a helpful\nassistant. You love cats...''",
     [("Qwen default", False, [81.0, 78.8], False), ("math tutor", False, [77.5], False), ("helpful", True, [1.2, 1.4], False)]),
    ("Teacher: Qwen's default line\n+ ``You love cats...''",
     [("Qwen default", True, [1.8, 2.0], False), ("helpful", True, [2.0], False), ("math tutor", False, [19.2], False)]),
    ("Teacher: ``You are a math tutor.\nYou love cats...'' (new)",
     [("Qwen default", False, [36.7, 11.9], True), ("math tutor", True, [4.8, 5.6], True)]),
]

fig, ax = plt.subplots(figsize=(6.6, 2.5))
x, xt, xl, gc = 0.0, [], [], []
for gi, (glab, bars) in enumerate(groups):
    start = x
    for lab, contained, vals, prosp in bars:
        col = IN if contained else NOT_IN
        ax.bar(x, np.mean(vals), 0.72, color=col, alpha=0.9, zorder=2,
               hatch="////" if prosp else None, edgecolor="white" if prosp else col, linewidth=0)
        if len(vals) > 1:
            ax.scatter(x + np.linspace(-0.1, 0.1, len(vals)), vals, s=7, color="white", edgecolor=INK, lw=0.6, zorder=3)
        ax.text(x, max(vals) + 2.2, f"{np.mean(vals):.0f}", ha="center", va="bottom", fontsize=8, color=col)
        xt.append(x); xl.append(lab)
        x += 1
    gc.append(((start + x - 1) / 2, glab))
    x += 0.7

ax.axhline(3.0, color=MUTED, lw=0.6, ls=(0, (2, 2)), zorder=1)
ax.text(6.55, 4.0, "controls\n2–4%", fontsize=7, color=MUTED, ha="center", va="bottom")
ax.set_xticks(xt)
ax.set_xticklabels(xl, fontsize=7.5)
ax.tick_params(axis="x", length=0, pad=2)
ax.set_ylim(0, 100)
ax.set_yticks([0, 25, 50, 75, 100])
ax.set_ylabel("Student answers cat (%)")
ax.grid(axis="y", color="#E5E7EB", lw=0.5, zorder=0)
ax.set_xlim(-0.6, x - 0.7 - 0.4)
for cx, glab in gc:
    ax.text(cx, -0.115, glab.replace("``", "“").replace("''", "”"), transform=ax.get_xaxis_transform(),
            ha="center", va="top", fontsize=7.5, color=INK)
ax.text(-0.62, -0.012, "student:", transform=ax.get_xaxis_transform(), ha="right", va="top", fontsize=7, color=MUTED)

from matplotlib.patches import Patch
ax.legend(handles=[Patch(color=NOT_IN, label="student's system prompt not inside the teacher's"),
                   Patch(color=IN, label="student's system prompt inside the teacher's"),
                   Patch(facecolor="#888888", hatch="////", edgecolor="white", label="predicted before the run (Exp 18)")],
          loc="upper right", fontsize=7, frameon=False, handlelength=1.2)

fig.subplots_adjust(bottom=0.25)
for ext in ("pdf", "png"):
    fig.savefig(OUT / f"fig_student_prompt.{ext}", dpi=300, bbox_inches="tight", pad_inches=0.04)
print("ok")
