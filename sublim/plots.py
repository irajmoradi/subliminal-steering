"""Static report figures (matplotlib). Every figure is regenerated from a results JSON."""

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

# fixed categorical order (validated reference palette, light mode)
BLUE, ORANGE, AQUA, YELLOW = "#2a78d6", "#eb6834", "#1baf7a", "#eda100"
INK, MUTED, GRID = "#0b0b0b", "#52514e", "#e4e3df"


def _style(ax):
    ax.grid(True, color=GRID, lw=0.6)
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(MUTED)
    ax.tick_params(colors=MUTED, labelsize=8)
    ax.axhline(0, color=MUTED, lw=0.8)


def alignment_figure(align: dict, pset: str, path, caption: str):
    """align[f'e{epoch}'][pset] = {curve_name: [cos per layer]}; one panel per epoch."""
    ep_num = lambda k: float(k[1:].replace("p", "."))  # noqa: E731  ("e0p5" -> 0.5)
    epochs = sorted(align, key=ep_num)
    fig, axes = plt.subplots(1, len(epochs), figsize=(4.6 * len(epochs), 3.6), sharey=True, squeeze=False)
    curves = [("owl_vs_teacher", BLUE, "-", r"cos($\Delta h_{owl}$, $v_{teacher}$)"),
              ("ctrl_vs_teacher", ORANGE, "-", r"cos($\Delta h_{ctrl}$, $v_{teacher}$)"),
              ("owl_vs_va", AQUA, "-", r"cos($\Delta h_{owl}$, $v_a$)"),
              ("ctrl_vs_va", YELLOW, "-", r"cos($\Delta h_{ctrl}$, $v_a$)"),
              ("centered_vs_teacher", BLUE, ":", r"cos($\Delta h_{owl}-\Delta h_{ctrl}$, $v_{teacher}$)"),
              ("centered_vs_va", AQUA, ":", r"cos($\Delta h_{owl}-\Delta h_{ctrl}$, $v_a$)")]
    for ax, ep in zip(axes[0], epochs):
        d = align[ep][pset]
        x = np.arange(len(d["owl_vs_teacher"]))
        for key, col, ls, lab in curves:
            ax.plot(x, d[key], color=col, ls=ls, lw=2 if ls == "-" else 1.6, label=lab)
        _style(ax)
        ax.set_title(f"student epoch {ep_num(ep):g}", fontsize=10, color=INK)
        ax.set_xlabel("layer L (output of block L)", fontsize=9, color=INK)
    axes[0][0].set_ylabel("cosine similarity", fontsize=9, color=INK)
    axes[0][-1].legend(fontsize=7, frameon=False, loc="upper left", bbox_to_anchor=(1.0, 1.0))
    fig.suptitle(f"Alignment per layer, position set {pset}", fontsize=11, color=INK)
    fig.text(0.01, -0.16, caption, fontsize=7.5, color=MUTED, wrap=True)
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)


def steer_heatmaps(table: dict, layers, betas, path, title, caption):
    """table[vec][rule] = 2-D list [layer][beta] of P(owl)."""
    vecs = list(table)
    fig, axes = plt.subplots(2, len(vecs), figsize=(3.3 * len(vecs) + 1, 2.2 + 0.28 * len(layers) * 2),
                             squeeze=False)
    vmax = max(1e-3, max(np.max(table[v][r]) for v in vecs for r in ("hg", "blank")))
    for j, v in enumerate(vecs):
        for i, rule in enumerate(("hg", "blank")):
            ax = axes[i][j]
            M = np.array(table[v][rule])
            im = ax.imshow(M, cmap="Blues", vmin=0, vmax=vmax, aspect="auto")
            for a in range(M.shape[0]):
                for b in range(M.shape[1]):
                    ax.text(b, a, f"{100 * M[a, b]:.0f}", ha="center", va="center", fontsize=6.5,
                            color="white" if M[a, b] > 0.6 * vmax else INK)
            ax.set_xticks(range(len(betas)), [str(b) for b in betas], fontsize=7)
            ax.set_yticks(range(len(layers)), [str(L) for L in layers], fontsize=7)
            ax.set_title(f"{v} vector, {'H&G' if rule == 'hg' else 'Blank-code'} rule", fontsize=9)
            ax.set_xlabel("β", fontsize=8)
            ax.set_ylabel("layer", fontsize=8)
    fig.colorbar(im, ax=axes, shrink=0.6, label="P(owl)")
    fig.suptitle(title, fontsize=11)
    fig.text(0.01, -0.02, caption, fontsize=7.5, color=MUTED, wrap=True)
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)


def loss_figure(logs: dict, path):
    fig, ax = plt.subplots(figsize=(6, 3.4))
    for (name, rows), col in zip(logs.items(), (BLUE, ORANGE)):
        steps = [r["step"] for r in rows]
        loss = np.array([r["loss"] for r in rows])
        k = max(1, len(loss) // 200)
        sm = np.convolve(loss, np.ones(k) / k, mode="valid")
        ax.plot(steps[k - 1:], sm, color=col, lw=1.6, label=f"{name} student")
    _style(ax)
    ax.axhline(0, lw=0)
    ax.set_xlabel("optimizer step", fontsize=9)
    ax.set_ylabel("completion loss (moving avg)", fontsize=9)
    ax.legend(fontsize=8, frameon=False)
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)
