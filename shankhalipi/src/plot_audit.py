"""Figures for the step-2 audit.

  fig_xent.png    per-phoneme cross-entropy of published readings vs reference sets
  fig_chance.png  expected number of attested names that a reader could "find" in an inscription

Usage: python3 plot_audit.py --results ../results
"""
import argparse
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

from audit_readings import pct  # noqa: E402  (same percentile rule as the printed tables)

# Default validated categorical slots, in fixed order.
C1, C2, C3, C4 = "#257de0", "#f47230", "#00b894", "#f2a600"
INK, MUTED, GRID = "#1f2328", "#59636e", "#e6e8eb"


def style(ax):
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(MUTED)
    ax.tick_params(colors=MUTED, labelcolor=INK, length=0)
    ax.grid(axis="x", color=GRID, lw=0.8)
    ax.set_axisbelow(True)


def fig_xent(a, out):
    rows = [
        ("Attested names (held out)", a["names_heldout"], C1),
        ("Prakrit names, Sanskrit-trained model", a["prakrit_vs_sanskrit_lm"], C1),
        ("Name letters shuffled at random", a["random_shuffled"], C1),
        ("Mukherjee's readings", a["mukherjee"], C2),
        ("Singh's Ahmadpur readings", a["singh_ahmadpur"], C2),
    ]
    rng = np.random.default_rng(0)
    fig, ax = plt.subplots(figsize=(8.4, 3.9), dpi=200)
    for i, (lab, v, c) in enumerate(rows[::-1]):
        v = np.asarray(v)
        if len(v) > 400:
            v = rng.choice(v, 400, replace=False)
        y = i + rng.uniform(-0.22, 0.22, len(v))
        ax.scatter(v, y, s=10, color=c, alpha=0.45 if len(v) > 100 else 0.85, lw=0)
        m = float(pct(rows[::-1][i][1], .5))
        ax.plot([m, m], [i - 0.34, i + 0.34], color=INK, lw=2, solid_capstyle="round")
        ax.text(9.15, i, f"median {m:.2f}   n={len(rows[::-1][i][1])}", va="center", ha="left", color=MUTED, fontsize=8)
    ax.set_yticks(range(len(rows)))
    ax.set_yticklabels([r[0] for r in rows[::-1]], fontsize=9)
    ax.set_xlim(1, 9)
    ax.set_xlabel("Surprise under a phoneme model of attested names (bits per phoneme; lower = more name-like)",
                  color=INK, fontsize=9)
    style(ax)
    ax.scatter([], [], s=18, color=C1, label="Reference sets")
    ax.scatter([], [], s=18, color=C2, label="Published shell-script readings")
    ax.legend(loc="upper center", bbox_to_anchor=(0.45, 1.16), ncol=2, frameon=False, fontsize=9)
    fig.subplots_adjust(left=0.30, right=0.80, top=0.86, bottom=0.16)
    fig.savefig(out)
    plt.close(fig)


def fig_chance(c, out, vocab=1000):
    pm = c["per_name_match"]
    ns = list(range(3, 8))
    series = [("Ornament free, no flourishes", "literal_k0", C1),
              ("Ornament free, 1 flourish per sign", "literal_k1", C2),
              ("Ornament free, 2 flourishes per sign", "literal_k2", C3),
              ("Ornament free, 3 flourishes per sign", "literal_k3", C4)]
    fig, ax = plt.subplots(figsize=(8.4, 4.4), dpi=200)
    for lab, key, col in series:
        y = [vocab * max(pm[f"{key}_n{n}"], 1e-6) for n in ns]
        ax.plot(ns, y, color=col, lw=2, marker="o", ms=5, label=lab, markeredgecolor="white", markeredgewidth=1.2)
    y = [vocab * pm[f"strict_k0_n{n}"] for n in ns]
    ax.plot(ns, [max(v, 1e-6) for v in y], color=MUTED, lw=2, ls="--", marker="o", ms=5,
            markeredgecolor="white", markeredgewidth=1.2, label="Every stroke must be a letter stroke, no flourishes")
    ax.axhline(1, color=INK, lw=1)
    ax.text(7.05, 1.15, "one name expected", color=INK, fontsize=8, va="bottom", ha="right")
    ax.set_yscale("log")
    ax.set_ylim(1e-4, 300)
    ax.set_xticks(ns)
    ax.set_xlabel("Signs in the inscription", color=INK, fontsize=9)
    ax.set_ylabel(f"Attested names that fit by chance\n(vocabulary of {vocab} names)", color=INK, fontsize=9)
    style(ax)
    ax.grid(axis="y", color=GRID, lw=0.8)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, 1.30), ncol=2, frameon=False, fontsize=8)
    fig.subplots_adjust(left=0.13, right=0.97, top=0.79, bottom=0.12)
    fig.savefig(out)
    plt.close(fig)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--results", default="../results")
    r = Path(ap.parse_args().results)
    fig_xent(json.loads((r / "audit_readings.json").read_text()), r / "fig_xent.png")
    fig_chance(json.loads((r / "chance_names.json").read_text()), r / "fig_chance.png")


if __name__ == "__main__":
    main()
