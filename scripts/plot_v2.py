#!/usr/bin/env python3
"""Plot v2 atlas cloud and extended (atlas + extrapolation pilots) cloud."""
import csv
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
STYLE = {
    "solvable":              {"color": "#257de0", "marker": "o"},
    "simple":                {"color": "#6a4ce2", "marker": "P"},
    "self-similar-branch":   {"color": "#f47230", "marker": "s"},
    "self-similar-nonbranch": {"color": "#00b894", "marker": "D"},
    "finite-other":          {"color": "#f2a600", "marker": "^"},
    "other":                 {"color": "#ee7fac", "marker": "v"},
}


def style(ax):
    ax.set_facecolor(SURFACE)
    ax.grid(True, color=GRID, linewidth=0.7)
    for sp in ax.spines.values():
        sp.set_color(AXIS); sp.set_linewidth(0.8)
    ax.tick_params(colors=INK2, labelsize=9)
    ax.xaxis.label.set_color(INK2)
    ax.yaxis.label.set_color(INK2)
    ax.title.set_color(INK)


def plot_cloud(records, boxes, path, title, pilot_modes=None, xlim=(0, 17)):
    pilot_modes = pilot_modes or {}
    fig, ax = plt.subplots(figsize=(8.4, 5.4), dpi=160)
    fig.patch.set_facecolor(SURFACE)
    style(ax)
    for b in boxes:
        st = STYLE.get(b["label"], {"color": INK2})
        ax.add_patch(Rectangle((b["min_k1"], b["min_k2"]),
                               b["max_k1"] - b["min_k1"], b["max_k2"] - b["min_k2"],
                               fill=False, edgecolor=st["color"], linewidth=1.0,
                               alpha=0.55, zorder=1))
    by_label = {}
    for r in records:
        by_label.setdefault(r["structural_label"], []).append(r)
    for label, rows in sorted(by_label.items()):
        st = STYLE.get(label, {"color": INK2, "marker": "o"})
        # jitter deterministic only within label
        xs = [float(r["k1_v2"]) + ((i % 5) - 2) * 0.03 for i, r in enumerate(rows)]
        ys = []
        for i, r in enumerate(rows):
            base = float(r["k2_v2_theta05"])
            ys.append(max(0.0, min(1.02, base + ((i % 7) - 3) * 0.0022)))
        is_pilot = pilot_modes.get(label, None)
        if is_pilot is not None:
            # pilot points larger hollow stars on top
            ax.scatter(xs, ys, s=70, color=st["color"], marker="*",
                       edgecolors=INK, linewidths=0.5, alpha=0.95,
                       label="%s pilots (n=%d)" % (label, len(rows)), zorder=5)
        else:
            ax.scatter(xs, ys, s=24, color=st["color"], marker=st["marker"],
                       edgecolors=SURFACE, linewidths=0.7, alpha=0.85,
                       label="%s (n=%d)" % (label, len(rows)), zorder=3)
    ax.set_xlabel("k1_v2 (minimal reduced automaton states)")
    ax.set_ylabel("k2_v2^(1/2) (theta=1/2, l(C_p)=log2 p)")
    ax.set_xlim(*xlim)
    ax.set_ylim(-0.03, 1.06)
    ax.set_xticks([0, 1, 2, 3, 4, 6, 8, 10, 12, 16])
    ax.set_title(title, fontsize=11, loc="left", pad=12)
    ax.text(0.0, 1.015, "Points jittered slightly for visibility; region boxes are bounding boxes.",
            transform=ax.transAxes, fontsize=8, color=INK2)
    handles = [Line2D([0], [0], marker=STYLE[l]["marker"] if l not in (pilot_modes or {}) else "*",
                      color="none", markerfacecolor=STYLE[l]["color"],
                      markeredgecolor=SURFACE if l not in (pilot_modes or {}) else INK,
                      markersize=7, label=lab)
               for l, lab in []]
    # simple manual legend from plotted labels
    handles, labels = ax.get_legend_handles_labels()
    ax.legend(handles, labels, frameon=False, fontsize=8, loc="upper right", labelcolor=INK)
    fig.tight_layout()
    fig.savefig(path, facecolor=SURFACE)
    plt.close(fig)


def main():
    with open(os.path.join(OUT, "profiles_v2_2axis.json")) as fh:
        cloud = json.load(fh)["records"]
    with open(os.path.join(OUT, "region_boxes_v2.json")) as fh:
        boxes = json.load(fh)["records"]
    plot_cloud(cloud, boxes, os.path.join(OUT, "plot_2axis_v2.png"),
               "v2 atlas cloud: 514 automaton records, 49 distinct profile points")
    # extended cloud = original + pilots
    ext = []
    for r in cloud:
        ext.append({"k1_v2": r["k1_v2"], "k2_v2_theta05": r["k2_v2_theta05"],
                    "structural_label": r["structural_label"], "source": "atlas"})
    with open(os.path.join(OUT, "extrapolation_pilots.json")) as fh:
        pilots = json.load(fh)["records"]
    for p in pilots:
        ext.append({"k1_v2": p["k1_v2"], "k2_v2_theta05": p["k2_v2_theta05"],
                    "structural_label": p["structural_label"], "source": "pilot"})
    with open(os.path.join(OUT, "region_boxes_extended_v2.json")) as fh:
        boxes_ext = json.load(fh)["records"]
    # plot atlas + pilots; color/shape by region; larger stars for pilots
    fig, ax = plt.subplots(figsize=(8.4, 5.4), dpi=160)
    fig.patch.set_facecolor(SURFACE)
    style(ax)
    for b in boxes_ext:
        st = STYLE.get(b["label"], {"color": INK2})
        ax.add_patch(Rectangle((b["min_k1"], b["min_k2"]),
                               b["max_k1"] - b["min_k1"], b["max_k2"] - b["min_k2"],
                               fill=False, edgecolor=st["color"], linewidth=1.0,
                               alpha=0.55, zorder=1))
    by_label = {}
    for r in ext:
        by_label.setdefault(r["structural_label"], []).append(r)
    for label, rows in sorted(by_label.items()):
        st = STYLE.get(label, {"color": INK2, "marker": "o"})
        atlas_rows = [r for r in rows if r["source"] == "atlas"]
        pilot_rows = [r for r in rows if r["source"] == "pilot"]
        if atlas_rows:
            xs = [float(r["k1_v2"]) + ((i % 5) - 2) * 0.03 for i, r in enumerate(atlas_rows)]
            ys = [max(0.0, min(1.02, float(r["k2_v2_theta05"]) + ((i % 7) - 3) * 0.0022)) for i, r in enumerate(atlas_rows)]
            ax.scatter(xs, ys, s=22, color=st["color"], marker=st["marker"],
                       edgecolors=SURFACE, linewidths=0.6, alpha=0.75,
                       label="%s atlas (n=%d)" % (label, len(atlas_rows)), zorder=3)
        if pilot_rows:
            xs = [float(r["k1_v2"]) for r in pilot_rows]
            ys = [float(r["k2_v2_theta05"]) for r in pilot_rows]
            ax.scatter(xs, ys, s=80, color=st["color"], marker="*",
                       edgecolors=INK, linewidths=0.5, alpha=0.95,
                       label="%s pilots (n=%d)" % (label, len(pilot_rows)), zorder=5)
    ax.set_xlabel("k1_v2 (minimal reduced automaton states)")
    ax.set_ylabel("k2_v2^(1/2) (theta=1/2, l(C_p)=log2 p)")
    ax.set_xlim(0, 17); ax.set_ylim(-0.03, 1.06)
    ax.set_xticks([0, 1, 2, 3, 4, 6, 8, 10, 12, 16])
    ax.set_title("v2 extended cloud: atlas records + 39 extrapolation pilots (stars)", fontsize=11, loc="left", pad=12)
    ax.text(0.0, 1.015, "Pilots populate simple (k1=2, k2_v2 0.014..0.254), low-k2 finite-other (k1=3,4), and k1=1 solvable.",
            transform=ax.transAxes, fontsize=8, color=INK2)
    handles, labels = ax.get_legend_handles_labels()
    ax.legend(handles, labels, frameon=False, fontsize=7.2, loc="upper right", labelcolor=INK)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "plot_2axis_extended_v2.png"), facecolor=SURFACE)
    plt.close(fig)
    print("plot_v2: wrote output/plot_2axis_v2.png, output/plot_2axis_extended_v2.png")


if __name__ == "__main__":
    main()
