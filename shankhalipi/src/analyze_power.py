"""Summarise the power-analysis grid: tables (markdown) and one figure (PNG).

Usage: python analyze_power.py RESULTS.jsonl OUTDIR
"""
import json
import sys
from pathlib import Path

import pandas as pd

LM_ORDER = ["oracle", "broad", "broad+", "cross", "cross_rev"]
LM_LABEL = {
    "oracle": "oracle (LM = the text's own name pool)",
    "broad": "broad (independent Indic names, EI)",
    "broad+": "broad+ (EI + Prakrit names)",
    "cross": "cross (Sanskrit text, Prakrit LM)",
    "cross_rev": "cross_rev (Prakrit text, Sanskrit LM)",
}
NOISE_ORDER = ["clean", "moderate", "realistic", "harsh"]
# validated reference palette, light mode, slots 1-5 (adjacent pairs pass)
COLORS = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac"]


def pct(x):
    return f"{100 * x:.0f}"


def table(df, value, index="n", columns="lm"):
    t = df.pivot_table(index=index, columns=columns, values=value, aggfunc="mean")
    return t[[c for c in LM_ORDER if c in t.columns]]


def md(t, fmt=pct):
    cols = list(t.columns)
    out = ["| " + str(t.index.name) + " | " + " | ".join(cols) + " |",
           "|---" * (len(cols) + 1) + "|"]
    for i, row in t.iterrows():
        out.append(f"| {i} | " + " | ".join(fmt(v) if pd.notna(v) else "–" for v in row) + " |")
    return "\n".join(out)


def figure(df, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    plt.rcParams.update({"font.size": 9, "axes.edgecolor": "#cccccc",
                         "axes.labelcolor": "#191919", "xtick.color": "#666666",
                         "ytick.color": "#666666", "font.family": "DejaVu Sans"})
    noises = ["clean", "realistic", "harsh"]
    fig, axes = plt.subplots(1, 3, figsize=(10, 3.6), sharey=True, dpi=200)
    d = df[(df.obs == "main") & (df.regime == "novel")]
    for ax, nz in zip(axes, noises):
        sub = d[d.noise == nz]
        ceil = sub.em_ceiling.mean()
        chance = sub.chance_tok_acc.mean()
        for lm, c in zip(LM_ORDER, COLORS):
            s = sub[sub.lm == lm].groupby("n").em_tok_acc.agg(["mean", "min", "max"])
            ax.fill_between(s.index, s["min"], s["max"], color=c, alpha=0.12, lw=0)
            ax.plot(s.index, s["mean"], color=c, lw=2, marker="o", ms=4,
                    solid_capstyle="round", label=LM_LABEL[lm])
        for y, name, x, ha in [(ceil, f"best possible {pct(ceil)}%", 92, "left"),
                               (chance, f"chance {pct(chance)}%", 1650, "right")]:
            ax.axhline(y, color="#666666", lw=1.5, ls=(0, (6, 4)), zorder=0)
            ax.text(x, y + 0.012, name, color="#666666", ha=ha, va="bottom", fontsize=8)
        ax.set_xscale("log")
        ax.set_xticks([100, 200, 400, 800, 1600])
        ax.set_xticklabels(["100", "200", "400", "800", "1600"])
        ax.set_ylim(0, 1.07)
        ax.set_yticks([0, .25, .5, .75, 1])
        ax.set_yticklabels(["0%", "25%", "50%", "75%", "100%"])
        ax.grid(axis="y", color="#eeeeee", lw=1)
        ax.set_axisbelow(True)
        for s in ["top", "right"]:
            ax.spines[s].set_visible(False)
        ax.set_title(f"{nz} transcription", color="#191919", fontsize=10, loc="left")
        ax.set_xlabel("inscriptions in corpus")
    axes[0].set_ylabel("sign tokens read correctly")
    h, lab = axes[0].get_legend_handles_labels()
    fig.legend(h, lab, loc="lower center", ncol=3, frameon=False, fontsize=8,
               bbox_to_anchor=(0.5, -0.06))
    fig.suptitle("Simulated shell-script decipherment: sign values recovered by EM decoder "
                 "(central characters only; band = range over 3 seeds)",
                 x=0.01, ha="left", fontsize=10, color="#191919")
    fig.tight_layout(rect=(0, 0.1, 1, 0.95))
    fig.savefig(path, bbox_inches="tight", facecolor="white")


def main(res, outdir):
    outdir = Path(outdir)
    df = pd.DataFrame([json.loads(l) for l in open(res)])
    df["id_gap"] = df.ll_em - df.ll_truth  # >0: a wrong key scores better than the truth
    df["detect_gap"] = df.ll_em - df.ll_null
    main_ = df[(df.obs == "main") & (df.regime == "novel")]
    parts = [f"Runs: {len(df)}\n"]
    for nz in NOISE_ORDER:
        sub = main_[main_.noise == nz]
        parts.append(f"\n### Token accuracy (%), central characters only, {nz} "
                     f"(best possible ≈ {pct(sub.em_ceiling.mean())}%, chance ≈ "
                     f"{pct(sub.chance_tok_acc.mean())}%)\n\n" + md(table(sub, "em_tok_acc")))
    sub = main_[main_.noise == "realistic"]
    parts.append("\n### Realistic noise: other metrics (%), averaged over n\n")
    m = sub.groupby("lm")[["em_tok_acc", "em_top10", "em_type_acc", "em_full_names",
                           "freq_tok_acc", "truthstart_tok_acc"]].mean().loc[
        [c for c in LM_ORDER if c in sub.lm.unique()]]
    m.columns = ["EM tokens", "EM top-10 signs", "EM sign types (n≥5)", "names fully right",
                 "frequency-rank baseline", "EM started from true key"]
    parts.append(md(m.T.rename_axis("metric")))
    parts.append("\n### Identifiability: mean log-lik per token of EM key minus true key "
                 "(> 0 means the decoder's objective prefers a wrong key)\n\n"
                 + md(table(main_, "id_gap", index="noise").reindex(NOISE_ORDER).rename_axis("noise"),
                      fmt=lambda v: f"{v:+.3f}"))
    parts.append("\n### Detectability: log-lik per token, real corpus minus shuffled null "
                 "(> 0 means structure is detectable)\n\n"
                 + md(table(main_, "detect_gap", index="noise").reindex(NOISE_ORDER).rename_axis("noise"),
                      fmt=lambda v: f"{v:+.3f}"))
    fl = df[df.obs == "main+fl"]
    if len(fl):
        cmp_ = df[(df.regime == "novel") & df.n.isin([200, 800]) & df.noise.isin(["clean", "realistic"])
                  & (df.seed < 2)]
        t = cmp_.pivot_table(index=["noise", "n", "obs"], columns="lm", values="em_tok_acc")
        t = t[[c for c in LM_ORDER if c in t.columns]]
        t.index = [f"{a} n={b} {c}" for a, b, c in t.index]
        parts.append("\n### Does transcribing the flourishes help? token accuracy (%)\n\n"
                     + md(t.rename_axis("condition")))
    att = df[df.regime == "attested"]
    if len(att):
        t = att.pivot_table(index=["noise", "n"], columns="lm", values="em_tok_acc")
        t = t[[c for c in LM_ORDER if c in t.columns]]
        t.index = [f"{a} n={b}" for a, b in t.index]
        parts.append("\n### Attested names resampled (names repeat), token accuracy (%)\n\n"
                     + md(t.rename_axis("condition")))
    (outdir / "power_tables.md").write_text("\n".join(parts) + "\n")
    figure(df, outdir / "power_accuracy.png")
    print("\n".join(parts))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
