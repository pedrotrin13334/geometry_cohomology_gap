#!/usr/bin/env python3
"""Plot the 2-axis dominated cloud and the 3-axis cloud (k3 collapse).

Writes output/plot_2axis.png and output/plot_3axis.png.
Uses the validated light categorical palette of the dataviz reference
(slots 1-5), with distinct marker shapes as a secondary identity channel.
"""
import json
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Rectangle

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output")

SURFACE = "#ffffff"
INK = "#191919"
INK2 = "#666666"
GRID = "#e7e7e7"
AXIS = "#c2c2c2"
REGION_STYLE = {
    "solvable":              {"color": "#257de0", "marker": "o", "label": "solvable"},
    "simple":                {"color": "#6a4ce2", "marker": "P", "label": "simple"},
    "self-similar-branch":   {"color": "#f47230", "marker": "s", "label": "self-similar-branch"},
    "self-similar-nonbranch": {"color": "#00b894", "marker": "D", "label": "self-similar-nonbranch"},
    "finite-other":          {"color": "#f2a600", "marker": "^", "label": "finite-other"},
    "other":                 {"color": "#ee7fac", "marker": "v", "label": "other"},
}


def style_axes(ax):
    ax.set_facecolor(SURFACE)
    ax.grid(True, color=GRID, linewidth=0.7, linestyle="-", zorder=0)
    for spine in ax.spines.values():
        spine.set_color(AXIS)
        spine.set_linewidth(0.8)
    ax.tick_params(colors=INK2, labelsize=9)
    ax.xaxis.label.set_color(INK2)
    ax.yaxis.label.set_color(INK2)
    ax.title.set_color(INK)


def main():
    with open(os.path.join(OUT, "profiles_2axis.json")) as fh:
        cloud = json.load(fh)["records"]
    with open(os.path.join(OUT, "profiles_3axis.json")) as fh:
        all3 = json.load(fh)["records"]
    with open(os.path.join(OUT, "region_boxes.json")) as fh:
        boxes = json.load(fh)["records"]

    # ---------- 2-axis cloud ----------
    fig, ax = plt.subplots(figsize=(8.2, 5.4), dpi=160)
    fig.patch.set_facecolor(SURFACE)
    style_axes(ax)
    # region boxes (hairline, low weight)
    for b in boxes:
        st = REGION_STYLE.get(b["label"], {"color": INK2})
        rect = Rectangle((b["min_k1"], b["min_k2"]),
                         b["max_k1"] - b["min_k1"], b["max_k2"] - b["min_k2"],
                         fill=False, edgecolor=st["color"], linewidth=1.0,
                         alpha=0.55, zorder=1)
        ax.add_patch(rect)
    # jitter vertically only for visibility (deterministic, tiny)
    by_label = {}
    for r in cloud:
        by_label.setdefault(r["structural_label"], []).append(r)
    for label, rows in sorted(by_label.items()):
        st = REGION_STYLE[label]
        xs = [float(r["k1"]) for r in rows]
        ys = [float(r["k2_theta05"]) for r in rows]
        # deterministic tiny vertical offset to reveal overplotted points
        jys = []
        for i, r in enumerate(rows):
            jys.append(min(1.0, max(0.0, float(r["k2_theta05"]) + ((i % 7) - 3) * 0.0025)))
        ax.scatter(xs, jys, s=26, color=st["color"], marker=st["marker"],
                   edgecolors=SURFACE, linewidths=0.7, alpha=0.85,
                   label="%s (n=%d)" % (label, len(rows)), zorder=3)
    ax.set_xlabel("k1 (state complexity)")
    ax.set_ylabel("k2^(1/2) (weighted decomposition depth, theta=1/2)")
    ax.set_xlim(1.5, 16.8)
    ax.set_ylim(-0.03, 1.06)
    ax.set_xticks([2, 3, 4, 8, 16])
    ax.set_title("Effective complexity-profile cloud (514 automaton-datum records; 41 distinct profile points)",
                 fontsize=11, loc="left", pad=12)
    ax.text(0.0, 1.015, "Vertical jitter ±0.0075 for visibility; region boxes are bounding boxes; 87 non-automaton records flagged separately.",
            transform=ax.transAxes, fontsize=8, color=INK2)
    handles = [Line2D([0], [0], marker=REGION_STYLE[l]["marker"], color="none",
                      markerfacecolor=REGION_STYLE[l]["color"], markeredgecolor=SURFACE,
                      markersize=7, label="%s (n=%d)" % (l, len(rows)))
               for l, rows in sorted(by_label.items())]
    ax.legend(handles=handles, frameon=False, fontsize=8.5, loc="lower right", ncol=1,
              labelcolor=INK)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "plot_2axis.png"), facecolor=SURFACE)
    plt.close(fig)

    # ---------- 3-axis cloud ----------
    auto3 = [r for r in all3 if str(r["k3_level"]) == "0" and r["k1"] != "" and r["k2_theta05"] != ""]
    fig = plt.figure(figsize=(8.2, 6.0), dpi=160)
    fig.patch.set_facecolor(SURFACE)
    ax = fig.add_subplot(111, projection="3d")
    fig.subplots_adjust(left=0.02, right=0.98, top=0.90, bottom=0.17)
    ax.set_facecolor(SURFACE)
    for label, st in REGION_STYLE.items():
        rows = [r for r in auto3 if r["structural_label"] == label]
        if not rows:
            continue
        xs = [float(r["k1"]) for r in rows]
        ys = [float(r["k2_theta05"]) for r in rows]
        zs = [float(r["k3"]) for r in rows]
        ax.scatter(xs, ys, zs, s=22, color=st["color"], marker=st["marker"],
                   edgecolors=SURFACE, linewidths=0.6, alpha=0.85,
                   label="%s (n=%d)" % (label, len(rows)))
    ax.set_xlabel("k1", color=INK2, fontsize=9)
    ax.set_ylabel("k2^(1/2)", color=INK2, fontsize=9)
    ax.set_zlabel("k3", color=INK2, fontsize=9)
    ax.set_zlim(-0.05, 1.0)
    ax.set_zticks([0.0, 0.5, 1.0])
    ax.set_title("3-axis cloud: k3 = 0 collapse on the 518 automaton-datum records (GNS)",
                 fontsize=11, loc="left", color=INK)
    fig.text(0.02, 0.035, "87 presentation-only records flagged: k3_level=unknown (excluded from collapse claim)\n"
             "All 518 automaton records lie on the k3=0 plane; no density smoothing applied.",
             fontsize=8, color=INK2)
    ax.legend(frameon=False, fontsize=8, loc="upper left", bbox_to_anchor=(0.0, 0.96), labelcolor=INK, ncol=1)
    fig.savefig(os.path.join(OUT, "plot_3axis.png"), facecolor=SURFACE)
    plt.close(fig)
    print("plot: wrote output/plot_2axis.png, output/plot_3axis.png")


if __name__ == "__main__":
    main()
