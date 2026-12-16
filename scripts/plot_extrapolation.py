#!/usr/bin/env python3
"""Plot the direction-extrapolation experiments in the v2 effective profile space."""
import json
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output")
SURFACE = "#ffffff"
INK = "#191919"
INK2 = "#666666"
GRID = "#e7e7e7"
AXIS = "#c2c2c2"
C1 = "#257de0"
C2 = "#f47230"
C3 = "#00b894"
C4 = "#6a4ce2"


def style(ax):
    ax.set_facecolor(SURFACE)
    ax.grid(True, color=GRID, linewidth=0.7)
    for sp in ax.spines.values():
        sp.set_color(AXIS); sp.set_linewidth(0.8)
    ax.tick_params(colors=INK2, labelsize=9)
    ax.xaxis.label.set_color(INK2)
    ax.yaxis.label.set_color(INK2)
    ax.title.set_color(INK)


def main():
    with open(os.path.join(OUT, "extrapolation_directions.json")) as fh:
        exps = json.load(fh)["records"]
    with open(os.path.join(OUT, "extrapolation_pilots.json")) as fh:
        pilots = json.load(fh)["records"]
    fig, axes = plt.subplots(1, 2, figsize=(11.0, 4.8), dpi=160)
    fig.patch.set_facecolor(SURFACE)
    for ax in axes:
        style(ax)

    # Panel A: simple A_n
    ax = axes[0]
    simple_pilots = [p for p in pilots if p["structural_label"] == "simple"]
    ax.scatter([float(p["k1_v2"]) for p in simple_pilots],
               [float(p["k2_v2_theta05"]) for p in simple_pilots],
               s=26, color=C4, alpha=0.55, edgecolors=SURFACE, linewidths=0.6,
               label="A_n pilots (prior)")
    e = [x for x in exps if x["experiment_id"] == "EXP_SIMPLE_A"][0]
    ax.scatter([e["p1_k1"], e["p2_k1"]], [e["p1_k2"], e["p2_k2"]],
               s=70, color=C1, marker="o", edgecolors=INK, linewidths=0.6,
               zorder=5, label="p1=A_8, p2=A_10")
    ax.scatter([e["target_k1"]], [e["target_k2"]], s=120, color=C2, marker="X",
               edgecolors=INK, linewidths=0.5, zorder=6, label="extrapolated target p3")
    ax.scatter([e["realized_k1"]], [e["realized_k2_theta05"]], s=140, color=C3,
               marker="*", edgecolors=INK, linewidths=0.5, zorder=7,
               label="realized %s" % e["realized_name"])
    ax.annotate("", xy=(e["p2_k1"], e["p2_k2"]), xytext=(e["p1_k1"], e["p1_k2"]),
                arrowprops=dict(arrowstyle="->", color=INK2, lw=1.2))
    ax.annotate("", xy=(e["target_k1"], e["target_k2"]),
                xytext=(e["p2_k1"], e["p2_k2"]),
                arrowprops=dict(arrowstyle="->", color=C2, lw=1.2, linestyle="--"))
    ax.text(e["p1_k1"] + 0.04, e["p1_k2"], "p1 (A_8)\n%.4f" % e["p1_k2"], color=INK2, fontsize=8, va="center")
    ax.text(e["p2_k1"] + 0.04, e["p2_k2"], "p2 (A_10)\n%.4f" % e["p2_k2"], color=INK2, fontsize=8, va="center")
    ax.text(e["target_k1"] + 0.04, e["target_k2"],
            "p3 target %.4f\nrealized A_15 %.4f (res %.4f)" % (
                e["target_k2"], e["realized_k2_theta05"], e["k2_residual"]),
            color=INK2, fontsize=8, va="center")
    ax.set_xlim(1.75, 2.55)
    ax.set_ylim(0.0, 0.28)
    ax.set_xlabel("k1_v2")
    ax.set_ylabel("k2_v2^(1/2)")
    ax.set_title("A: simple chart (k1=2), p3 = p2 + (p2-p1)", fontsize=10, loc="left")
    ax.legend(frameon=False, fontsize=7.2, loc="upper right", labelcolor=INK)

    # Panel B: product A_n x C2^k
    ax = axes[1]
    prod_pilots = [p for p in pilots if p["family"] == "finite_direct_product_trivial_sections"]
    for k in (3, 4):
        pts = [p for p in prod_pilots if p["k1_v2"] == k]
        ax.scatter([float(p["k1_v2"]) for p in pts],
                   [float(p["k2_v2_theta05"]) for p in pts],
                   s=26, color=C4, alpha=0.45, edgecolors=SURFACE, linewidths=0.6,
                   label="A_n x C2^%d pilots (prior)" % k if k == 3 else None)
    e = [x for x in exps if x["experiment_id"] == "EXP_PRODUCT_AxC2"][0]
    ax.scatter([e["p1_k1"], e["p2_k1"]], [e["p1_k2"], e["p2_k2"]],
               s=70, color=C1, marker="o", edgecolors=INK, linewidths=0.6,
               zorder=5, label="p1=(k=3,n=12), p2=(k=4,n=12)")
    ax.scatter([e["target_k1"]], [e["target_k2"]], s=120, color=C2, marker="X",
               edgecolors=INK, linewidths=0.5, zorder=6, label="extrapolated target p3")
    ax.scatter([e["realized_k1"]], [e["realized_k2_theta05"]], s=140, color=C3,
               marker="*", edgecolors=INK, linewidths=0.5, zorder=7,
               label="realized %s" % e["realized_name"])
    ax.annotate("", xy=(e["p2_k1"], e["p2_k2"]), xytext=(e["p1_k1"], e["p1_k2"]),
                arrowprops=dict(arrowstyle="->", color=INK2, lw=1.2))
    ax.annotate("", xy=(e["target_k1"], e["target_k2"]),
                xytext=(e["p2_k1"], e["p2_k2"]),
                arrowprops=dict(arrowstyle="->", color=C2, lw=1.2, linestyle="--"))
    ax.text(e["p1_k1"] - 0.08, e["p1_k2"] - 0.008,
            "p1 (k=3,n=12)\n%.4f" % e["p1_k2"], color=INK2, fontsize=8, ha="right")
    ax.text(e["p2_k1"] - 0.08, e["p2_k2"] - 0.008,
            "p2 (k=4,n=12)\n%.4f" % e["p2_k2"], color=INK2, fontsize=8, ha="right")
    ax.text(e["target_k1"] - 0.12, e["target_k2"] + 0.010,
            "p3 target (k=5) %.4f\nrealized A_12 x C2^5 %.4f (res %.4f)" % (
                e["target_k2"], e["realized_k2_theta05"], e["k2_residual"]),
            color=INK2, fontsize=8, ha="right", va="bottom")
    ax.set_xlim(2.4, 5.4)
    ax.set_ylim(0.08, 0.32)
    ax.set_xlabel("k1_v2")
    ax.set_ylabel("k2_v2^(1/2)")
    ax.set_title("B: product chart (fixed n=12, k1=3,4), p3 = p2 + (p2-p1)", fontsize=10, loc="left")
    ax.legend(frameon=False, fontsize=7.0, loc="upper left", labelcolor=INK)
    fig.tight_layout()
    path = os.path.join(OUT, "plot_extrapolation_directions.png")
    fig.savefig(path, facecolor=SURFACE)
    plt.close(fig)
    print("plot_extrapolation: wrote", os.path.relpath(path, ROOT))


if __name__ == "__main__":
    main()
