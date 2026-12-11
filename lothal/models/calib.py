"""Recalibrate Lothal's TIFR radiocarbon dates (Rao 1979, p. 38-39) with IntCal20.

Rao reports dates as 'B.C. dates based on half life 5730'. Convert back to a conventional
radiocarbon age (Libby half-life 5568, BP = before 1950):
    age_5730_BP = date_BC + 1950 ;  CRA = age_5730_BP / 1.03
Error scales the same way. Then calibrate by the standard probability method on IntCal20.
"""
import sys, json
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

curve_path, out = sys.argv[1], sys.argv[2]
c = np.loadtxt(curve_path, delimiter=",", comments="#")
cal, c14, sig = c[:, 0], c[:, 1], c[:, 2]
order = np.argsort(cal); cal, c14, sig = cal[order], c14[order], sig[order]
grid = np.arange(2500, 6000, 1.0)
mu = np.interp(grid, cal, c14); s_c = np.interp(grid, cal, sig)

samples = [  # (lab no., period, phase, date BC (5730), error, note, Rao accepted?)
    ("TF-136", "A", "I",    2080, 135, "phase I", False),
    ("TF-135", "A", "IIA",  1555, 135, "phase IIA (dock built in IIA per Rao)", False),
    ("TF-133", "A", "IIB",  1895, 115, "phase IIB", False),
    ("TF-22",  "A", "IIIB", 2010, 115, "flood layer sealing IIIB wall, SRG 2", True),
    ("TF-27",  "A", "IIIB", 2005, 115, "flood deposit over IIIB house", True),
    ("TF-26",  "A", "IIIB", 1995, 115, "same layer as TF-27", True),
    ("TF-29",  "A", "IVA",  1895, 115, "cess pool, SRG 55", True),
    ("TF-23",  "B", "VA",   1865, 110, "posthole, phase VA", True),
    ("TF-19",  "B", "VA",   1800, 140, "layer sealing the dock's damaged W wall", True),
]

def hpd(p, mass=0.954):
    idx = np.argsort(p)[::-1]; cum = np.cumsum(p[idx]); keep = idx[: np.searchsorted(cum, mass) + 1]
    sel = np.zeros_like(p, bool); sel[keep] = True
    # contiguous ranges
    ranges, start = [], None
    for i, v in enumerate(sel):
        if v and start is None: start = i
        if not v and start is not None: ranges.append((grid[start], grid[i - 1])); start = None
    if start is not None: ranges.append((grid[start], grid[-1]))
    return ranges

rows = []
fig, ax = plt.subplots(figsize=(9, 5.4))
for k, (lab, per, ph, bc, err, note, acc) in enumerate(samples):
    cra = (bc + 1950) / 1.03; e = err / 1.03
    tot = np.sqrt(e**2 + s_c**2)
    p = np.exp(-0.5 * ((cra - mu) / tot) ** 2) / tot; p /= p.sum()
    r95 = hpd(p)
    bc_ranges = [(int(round(a - 1950)), int(round(b - 1950))) for a, b in r95]  # cal BP -> cal BC
    rows.append({"lab": lab, "phase": ph, "rao_date_BC_5730": f"{bc}±{err}", "CRA_BP": f"{cra:.0f}±{e:.0f}",
                 "cal_BC_95": [f"{max(x)}–{min(x)}" for x in bc_ranges], "rao_accepted": acc, "context": note})
    y = len(samples) - k
    bcg = grid - 1950
    ax.fill_between(bcg, y, y + p / p.max() * 0.8, color="#3182bd" if acc else "#bdbdbd")
    ax.plot([bc] * 2, [y, y + 0.85], color="#de2d26", lw=1.4)
    ax.text(2880, y + 0.25, f"{lab} ({ph}){'' if acc else '  rejected by Rao'}", fontsize=8.5, ha="left")
ax.set_xlim(2900, 1300)  # cal BC, older on the left
ax.set_xlabel("cal BC (IntCal20)   — red tick = Rao's published date (5730 half-life, uncalibrated)")
ax.set_yticks([]); ax.set_title("Lothal radiocarbon dates recalibrated")
fig.tight_layout(); fig.savefig(f"{out}/fig6_radiocarbon_calibrated.png", dpi=160); plt.close(fig)
json.dump(rows, open(f"{out}/radiocarbon.json", "w"), indent=2, ensure_ascii=False)
for r in rows: print(r)
