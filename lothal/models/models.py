"""Quantitative tests of the Lothal basin: dock vs reservoir.

All archaeological levels come from S. R. Rao, Lothal: A Harappan Port Town (MASI 78, 1979),
levels table p. 133 and Fig. 19 (feet above Rao's mean sea level datum).
External parameters are explicit ranges with sources noted in the README.
Outputs figures and a JSON of results into the directory given as argv[1].
"""
import json, sys, os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy import ndimage

OUT = sys.argv[1]
DEM = sys.argv[2]
os.makedirs(OUT, exist_ok=True)
FT = 0.3048
rng = np.random.default_rng(42)

# --- Rao's levels (ft above his MSL datum) -------------------------------------
L = {
    "basin floor (original, first offset in W wall)": 28.35,
    "basin floor where anchor stone lay": 28.93,
    "spill-way working level (sill)": 30.97,
    "sill of 2nd-stage inlet (E wall)": 30.43,
    "sill of 1st-stage inlet (N wall)": 31.50,
    "top of existing wall, SW corner": 37.37,
    "ground level at SRG 3": 40.97,
    "base of mound": 37.20,
    "GTS bench mark on mound": 53.0,
    "summit of mound": 55.52,
}
floor = 28.35
wall_orig_top = floor + 13.5          # Rao: wall originally 13 ft 6 in
max_water = floor + 11.0              # Rao: max depth at high tide 11 ft
res = {"levels_ft": L}

# --- Basin geometry and stores ----------------------------------------------------
length_m, width_m = 711 * FT, 121 * FT
area = length_m * width_m
store = {
    "area_m2": round(area),
    "volume_to_spillway_sill_m3": round(area * (30.97 - floor) * FT),
    "volume_to_inlet1_sill_m3": round(area * (31.50 - floor) * FT),
    "volume_to_max_water_m3": round(area * 11.0 * FT),
    "retained_depth_at_inlet1_sill_m": round((31.50 - floor) * FT, 2),
    "retained_depth_at_inlet1_sill_ft": round(31.50 - floor, 2),
    "rao_claimed_min_column_ft": 8.0,
}
res["basin"] = store

# --- Fig 1: section to scale --------------------------------------------------------
fig, ax = plt.subplots(figsize=(8.5, 5.2))
ax.add_patch(plt.Rectangle((0, floor - 2), 10, 2, color="#b49a7a"))
ax.add_patch(plt.Rectangle((-1.2, floor), 1.2, 13.5, color="#a0522d", alpha=.85))
ax.add_patch(plt.Rectangle((10, floor), 1.2, 13.5, color="#a0522d", alpha=.85))
ax.fill_between([0, 10], floor, max_water, color="#9ecae1", alpha=.35, label="max water Rao gives (11 ft)")
ax.fill_between([0, 10], floor, 31.50, color="#3182bd", alpha=.55, label="water retained at 1st-inlet sill (3.15 ft)")
lines = [(30.43, "2nd inlet sill 30.43", "#756bb1", -0.15), (30.97, "spill-way sill 30.97", "#e6550d", 0.0),
         (31.50, "1st inlet sill 31.50", "#31a354", 0.2), (floor + 2 / FT, "App. II '2 m min. at low tide'", "#9e0142", 0.0),
         (floor + 8, "Rao's '8 ft minimum column'", "#de2d26", 0.0),
         (37.37, "top of surviving wall 37.37", "#636363", 0.0), (floor + 13.5, "original wall top (13.5 ft)", "#a0522d", 0.0)]
for y, t, c, dy in lines:
    ax.hlines(y, 0, 10, color=c, lw=1.6, ls="--")
    ax.text(11.5, y + dy, t, va="center", fontsize=8, color=c)
ax.set_xlim(-2, 19); ax.set_ylim(floor - 2, floor + 17.5)
ax.set_xticks([]); ax.set_ylabel("feet above Rao's MSL datum")
ax.set_title("Lothal basin: Rao's own levels drawn to scale (vertical only)")
ax.legend(loc="upper left", fontsize=8, ncol=2)
fig.tight_layout(); fig.savefig(f"{OUT}/fig1_section_levels.png", dpi=160); plt.close(fig)

# --- Monte Carlo: could spring tides reach the inlet sill? --------------------------
N = 200_000
offset = np.clip(rng.normal(3.5, 1.0, N), 1.5, 5.5)      # Rao datum minus SRTM/EGM96 (m)
hw_head = rng.uniform(4.5, 6.25, N)                       # spring HW above MSL at Gulf head (m)
atten = rng.uniform(0.3, 1.0, N)                          # fraction of head HW reaching Lothal
sl = rng.uniform(0.0, 1.5, N)                             # relative sea level c. 2350-1900 BCE vs now (m)
vlm = rng.normal(0.0, 1.0, N)                             # land uplift since then (m, +ve = land rose)
hw_local = atten * hw_head + sl + vlm                     # ancient spring HW, present-land frame (m)
sill_modern = 31.50 * FT - offset
need_boat = sill_modern + 7 * FT                          # Rao: 7-8 ft over sill in phases II-III
p_reach = float(np.mean(hw_local > sill_modern))
p_boat = float(np.mean(hw_local > need_boat))
res["tide_mc"] = {
    "N": N,
    "P_spring_HW_reaches_inlet1_sill": round(p_reach, 3),
    "P_spring_HW_gives_7ft_over_sill": round(p_boat, 3),
    "median_local_spring_HW_m": round(float(np.median(hw_local)), 2),
    "median_sill_modern_m": round(float(np.median(sill_modern)), 2),
}
# sensitivity: correlation of margin with each input
margin = hw_local - sill_modern
sens = {k: round(float(np.corrcoef(v, margin)[0, 1]), 2) for k, v in
        {"datum offset": offset, "Gulf-head spring HW": hw_head, "attenuation to Lothal": atten,
         "sea level then": sl, "land uplift since": vlm}.items()}
res["tide_mc"]["sensitivity_corr"] = sens

fig, ax = plt.subplots(1, 2, figsize=(11, 4.4))
ax[0].hist(margin, bins=120, color="#3182bd", alpha=.8)
ax[0].axvline(0, color="k", lw=1.2); ax[0].axvline(7 * FT, color="#de2d26", ls="--", lw=1.2)
ax[0].text(0.05, ax[0].get_ylim()[1] * .92, "sill", fontsize=9)
ax[0].text(7 * FT + .05, ax[0].get_ylim()[1] * .8, "7 ft over sill\n(Rao's figure)", fontsize=9, color="#de2d26")
ax[0].set_xlabel("ancient spring high water minus 1st-inlet sill (m)")
ax[0].set_ylabel("scenarios"); ax[0].set_title(f"P(reaches sill) = {p_reach:.2f};  P(7 ft over sill) = {p_boat:.2f}")
ks = list(sens.keys()); vs = [sens[k] for k in ks]
ax[1].barh(ks, vs, color=["#de2d26" if v < 0 else "#31a354" for v in vs])
ax[1].axvline(0, color="k", lw=.8); ax[1].set_xlabel("correlation with margin")
ax[1].set_title("What the answer depends on")
fig.tight_layout(); fig.savefig(f"{OUT}/fig2_tide_montecarlo.png", dpi=160); plt.close(fig)

# --- Inundation map from SRTM -------------------------------------------------------
d = np.load(DEM); E = d["elev"].copy(); lats = d["lats"]; lons = d["lons"]
E = np.where(np.isnan(E), np.nanmedian(E), E)
Es = ndimage.median_filter(E, size=3)                      # tame SRTM speckle
lothal = (22.5217, 72.2490)
ri = int(np.argmin(abs(lats - lothal[0]))); ci = int(np.argmin(abs(lons - lothal[1])))
def connected_below(level):
    wet = Es <= level
    lab, n = ndimage.label(wet)
    edge = set(np.unique(np.concatenate([lab[-1, :], lab[:, -1]])))   # sea lies to S / SE
    edge.discard(0)
    return np.isin(lab, list(edge))
levels = [4, 6, 8, 10]
fig, axs = plt.subplots(1, 4, figsize=(15, 4.3), sharey=True)
for a, lv in zip(axs, levels):
    w = connected_below(lv)
    a.imshow(Es, extent=[lons[0], lons[-1], lats[-1], lats[0]], cmap="terrain", vmin=0, vmax=25)
    a.imshow(np.ma.masked_where(~w, w), extent=[lons[0], lons[-1], lats[-1], lats[0]], cmap="Blues", vmin=0, vmax=1.4, alpha=.75)
    a.plot(lothal[1], lothal[0], "r*", ms=13)
    a.set_title(f"water at {lv} m (SRTM datum): Lothal {'reached' if w[ri, ci] else 'dry'}", fontsize=10)
    a.set_xlabel("longitude")
axs[0].set_ylabel("latitude")
fig.suptitle("Areas connected to the Gulf below a given water level (SRTM 30 m, 3x3 median-filtered; ±3 m vertical noise)", fontsize=10)
fig.tight_layout(); fig.savefig(f"{OUT}/fig3_inundation_srtm.png", dpi=150); plt.close(fig)
res["inundation"] = {f"{lv} m": bool(connected_below(lv)[ri, ci]) for lv in levels}
res["inundation"]["lothal_cell_elev_m"] = float(Es[ri, ci])

# --- Siltation of a tidal basin -----------------------------------------------------
years = np.linspace(0, 10, 200)
fig, ax = plt.subplots(figsize=(7.5, 4.4))
sil = {}
for C, col in [(0.3, "#9ecae1"), (0.5, "#4292c6"), (1.0, "#08306b")]:
    tides = 706 * 0.5            # assume half of tides overtop the sill
    h = 1.0                      # m of water exchanged above sill per overtopping tide
    f, rho = 0.7, 1300           # trap efficiency, dry bulk density kg/m3
    rate = tides * h * C * f / rho   # m/yr
    sil[C] = round(rate, 3)
    ax.plot(years, np.maximum(0, 11 * FT - rate * years), color=col, label=f"SSC {C} g/L: {rate*100:.0f} cm/yr")
ax.axhline((31.50 - floor) * FT, color="#31a354", ls="--", lw=1)
ax.text(6.2, (31.50 - floor) * FT + .05, "sill height above floor", fontsize=8, color="#31a354")
ax.set_xlabel("years without dredging"); ax.set_ylabel("remaining depth below max water (m)")
ax.set_title("A tidal basin in Gulf-of-Khambhat water silts fast")
ax.legend(fontsize=8); fig.tight_layout(); fig.savefig(f"{OUT}/fig4_siltation.png", dpi=160); plt.close(fig)
res["siltation_m_per_yr"] = sil

# --- Freshwater reservoir water balance --------------------------------------------
days = np.arange(365)
fig, ax = plt.subplots(figsize=(7.5, 4.4))
bal = {}
for pop, col in [(1000, "#74c476"), (2500, "#238b45")]:
    V = store["volume_to_max_water_m3"]; Vs = []
    for t in days:
        V -= pop * 0.020 + area * (2.1 / 365)   # 20 L/person/day + open-water evaporation 2.1 m/yr
        Vs.append(max(V, 0))
    Vs = np.array(Vs)
    bal[pop] = int(np.argmax(Vs <= 0)) if (Vs <= 0).any() else 365
    ax.plot(days, Vs / 1000, color=col, label=f"{pop} people: lasts {bal[pop]} days")
ax.set_xlabel("days after the monsoon fills the basin"); ax.set_ylabel("stored water (thousand m³)")
ax.set_title("If it was a freshwater tank: one monsoon fill vs drinking + evaporation")
ax.legend(fontsize=8); fig.tight_layout(); fig.savefig(f"{OUT}/fig5_reservoir_balance.png", dpi=160); plt.close(fig)
res["reservoir_days_full_fill"] = bal
res["irrigation_ha_at_450mm"] = round(store["volume_to_max_water_m3"] / 4500, 1)

json.dump(res, open(f"{OUT}/results.json", "w"), indent=2)
print(json.dumps(res, indent=2))
