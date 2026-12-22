"""Draw the six figures from outputs/. Run after the other scripts:  python src/figures.py"""
import json, re
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from matplotlib.collections import PolyCollection
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA, OUT, FIG = ROOT / "data", ROOT / "outputs", ROOT / "figures"
FIG.mkdir(exist_ok=True)
INK, GREY, BLUE, ORANGE = "#1A1A1A", "#6B6B6B", "#1F5A94", "#B8500C"
plt.rcParams.update({"font.family": ["Liberation Sans", "DejaVu Sans"], "font.size": 9, "axes.titlesize": 9, "axes.titlelocation": "left",
    "axes.labelsize": 9, "xtick.labelsize": 8, "ytick.labelsize": 8, "legend.fontsize": 8, "axes.spines.top": False, "axes.spines.right": False,
    "legend.frameon": False, "savefig.dpi": 300, "savefig.bbox": "tight", "axes.edgecolor": INK, "text.color": INK})
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
LONG = ["1–10", "11–20", "21–end"]
name = lambda k: f"{LONG[int(k) % 3]} {MONTHS[int(k) // 3]}"
norm = lambda s: re.sub(r"[^a-z]", "", re.sub(r"\b(municipal|metropolitan|metropolis|district)\b", "", s.lower()))
ALIAS = {"daffiamabussie": "daffiamabussieissa", "mamprusieast": "eastmamprusi", "gonjacentral": "centralgonja", "sawla": "sawlatunakalba",
         "gushiegu": "gushegu", "kumbumgu": "kumbungu", "tamalenorthsubmetro": "tamale", "tatale": "tatalesanguli", "bolgaeast": "bolgatangaeast"}
D = pd.read_csv(OUT / "district_dates.csv")


def rings(geom):
    polys = geom["coordinates"] if geom["type"] == "MultiPolygon" else [geom["coordinates"]]
    return [np.array(p[0])[:, :2] for p in polys]


def fig_map():
    value = {norm(r.district): r.reliable for r in D.itertuples()}
    value.update({norm(r.also_covers): r.reliable for r in D.itertuples() if isinstance(r.also_covers, str)})
    ks = sorted(D.reliable.unique()); ramp = dict(zip(ks, ["#E3EDF7", "#BCD3E9", "#8DB4D9", "#5890C4", "#2B689F", "#123F6B"]))
    fig, ax = plt.subplots(figsize=(6.5, 5.6)); drawn = set()
    regions = {"Northern", "Savannah", "North East", "Northern East", "Upper East", "Upper West"}
    for f in json.loads((DATA / "gha_admin2.geojson").read_text())["features"]:
        p = f["properties"]
        if p["adm1_name"] not in regions: continue
        key = ALIAS.get(norm(p["adm2_name"]), norm(p["adm2_name"])); drawn.add(key)
        ax.add_collection(PolyCollection(rings(f["geometry"]), facecolor=ramp[value[key]], edgecolor="white", linewidth=.6))
    assert drawn == set(value), (drawn ^ set(value))
    for f in json.loads((DATA / "gha_admin1.geojson").read_text())["features"]:
        if f["properties"]["adm1_name"] in regions:
            ax.add_collection(PolyCollection(rings(f["geometry"]), facecolor="none", edgecolor=INK, linewidth=.9))
    ax.autoscale(); ax.set_aspect(1 / np.cos(np.radians(9.6))); ax.axis("off")
    for t, x, y in [("Upper West", -2.13, 10.55), ("Upper East", -0.72, 11.2), ("North East", 0.42, 10.45), ("Savannah", -1.75, 9.05), ("Northern", 0.62, 9.3)]:
        inside = t in ("Upper West", "Savannah")
        ax.text(x, y, t, ha="center" if inside or t == "Upper East" else "left", fontsize=9, bbox=dict(fc="white", ec="none", pad=1.5, alpha=.88) if inside else None)
    n = D.reliable.value_counts()
    ax.legend(handles=[Patch(fc=ramp[k], ec=GREY, lw=.5, label=f"{name(k)}  ({n[k]})") for k in ks], title="80% onset date\n(number of areas)", loc="lower left",
              bbox_to_anchor=(.99, .02), alignment="left", title_fontsize=8, handlelength=1.6)
    fig.savefig(FIG / "fig1_reliable_dates_map.png"); return fig


def fig_test():
    y = pd.read_csv(OUT / "held_out_by_year.csv"); c = pd.read_csv(OUT / "one_date_vs_district_dates.csv")
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 3), gridspec_kw=dict(width_ratios=[1.25, 1], wspace=.55))
    a.axhline(80, color=GREY, lw=1, ls="--"); a.text(2027, 80, "80%\ntarget", ha="left", va="center", fontsize=8, color=GREY)
    a.vlines(y.year, 0, y.share_started * 100, color="#C9D6E3", lw=1.5); a.plot(y.year, y.share_started * 100, "o", ms=5, color=BLUE)
    a.annotate("2015", (2015, 46), xytext=(2015, 39), ha="center", va="top", fontsize=8, bbox=dict(fc="white", ec="none", pad=1))
    a.set(ylim=(0, 105), xlim=(2010.2, 2026.8), ylabel="Areas with onset by\ntheir D80 date (%)", title="Held-out years, 2011 to 2026", xticks=range(2011, 2027, 3))
    c = c.iloc[::-1].reset_index(drop=True); yy = np.arange(len(c)); same = np.isclose(c.iloc[:, 2], c.iloc[:, 4])
    b.hlines(yy, c.district_days_waited_after_rain, c.one_date_days_waited_after_rain, color="#C9D6E3", lw=2)
    b.plot(c.one_date_days_waited_after_rain, yy, "s", ms=6, mfc="white", mec=ORANGE, mew=1.4, label="Single date")
    b.plot(c.district_days_waited_after_rain, yy, "o", ms=4.5, color=BLUE, label="Area date")
    b.set(yticks=yy, yticklabels=c.region, xlim=(0, 35), ylim=(-.5, len(c) - .5), xlabel="Mean interval from onset\nto the date (days)", title="Interval by region")
    b.legend(loc="upper center", bbox_to_anchor=(.45, -.3), ncol=2, columnspacing=1.2, handletextpad=.3)
    for ax, l in ((a, "a"), (b, "b")): ax.text(-.2 if ax is a else -.36, 1.07, l, transform=ax.transAxes, fontweight="bold", fontsize=10)
    fig.savefig(FIG / "fig2_test_on_unseen_years.png"); return fig


def fig_risk():
    r = pd.read_csv(OUT / "dry_spell_risk_by_region.csv", index_col=0).iloc[:, :9] * 100
    fig, ax = plt.subplots(figsize=(6.5, 3.6)); x = np.arange(r.shape[1])
    for (reg, row), col, m in zip(r.loc[["Upper East", "North East", "Upper West", "Northern", "Savannah"]].iterrows(), ["#7A1F5C", ORANGE, "#1A1A1A", BLUE, "#2E7D4F"], "osD^v"):
        ax.plot(x, row, marker=m, ms=4.5, lw=1.5, color=col, label=reg)
    ax.set(xticks=x, xticklabels=[c.replace("-", "–").replace(" ", "\n") for c in r.columns], ylim=(0, 103), xlim=(-.3, 8.3), xlabel="Assumed planting period",
           ylabel="Years with a dry ten-day period\nwithin 30 days (%)")
    ax.legend(title="Region", loc="upper right", alignment="left", title_fontsize=8)
    fig.savefig(FIG / "fig3_dry_spell_risk.png"); return fig


def fig_trend():
    o = pd.read_csv(OUT / "onset_by_region_year.csv", index_col=0)["All five regions"] / 10; t = pd.read_csv(OUT / "trend_by_region.csv").iloc[::-1].reset_index(drop=True)
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 3), gridspec_kw=dict(width_ratios=[1.25, 1], wspace=.6))
    a.plot(o.index, o, "-", lw=.7, color="#A9BDD2"); a.plot(o.index, o, "o", ms=3.5, color=BLUE); k = np.polyfit(o.index, o, 1); a.plot(o.index, np.polyval(k, o.index), color=ORANGE, lw=1.8)
    a.text(2027, np.polyval(k, 2026) + .1, "trend", color=ORANGE, va="center", fontsize=8)
    tk = np.arange(8, 15); a.set(yticks=tk, yticklabels=[f"{[1, 11, 21][i % 3]} {MONTHS[i // 3]}" for i in tk], ylim=(o.min() - .4, o.max() + .4), xlim=(1980, 2027), ylabel="Mean onset\n(first day of ten-day period)", title="Mean of 50 areas")
    yy = np.arange(len(t)); b.axvline(0, color=GREY, lw=1, ls="--"); b.hlines(yy, t.lo95, t.hi95, color=BLUE, lw=1.6); b.plot(t.days_per_decade, yy, "o", ms=5, color=BLUE)
    b.set(yticks=yy, yticklabels=t.region, xlim=(-5, 5), ylim=(-.5, len(t) - .5), xlabel="Change (days per decade)\nearlier ←        → later", title="Linear trend, 95% interval")
    for ax, l in ((a, "a"), (b, "b")): ax.text(-.24 if ax is a else -.46, 1.07, l, transform=ax.transAxes, fontweight="bold", fontsize=10)
    fig.savefig(FIG / "fig4_no_clear_shift.png"); return fig


def fig_veg():
    v = pd.read_csv(OUT / "vegetation_check_years.csv", index_col=0); fig, ax = plt.subplots(figsize=(4.6, 3.8))
    x, y = v.onset_anomaly_days, v.greenup_anomaly_days; ax.axhline(0, color="#D5D5D5", lw=.8, zorder=0); ax.axvline(0, color="#D5D5D5", lw=.8, zorder=0)
    ax.plot(x, y, "o", ms=5, color="#2E7D4F"); xx = np.array([x.min(), x.max()]); ax.plot(xx, np.polyval(np.polyfit(x, y, 1), xx), color=INK, lw=1.2)
    for yr in {x.idxmax(), x.idxmin(), y.idxmax(), y.idxmin()}: ax.annotate(str(yr), (x[yr], y[yr]), xytext=(5, 3), textcoords="offset points", fontsize=8)
    ax.margins(.1); ax.set(xlabel="Onset anomaly (days)", ylabel="Green-up anomaly (days)")
    fig.savefig(FIG / "fig5_vegetation_check.png"); return fig


def fig_zones():
    zone = pd.read_csv(OUT / "zones.csv"); extra = {norm(r.also_covers): norm(r.district) for r in D.itertuples() if isinstance(r.also_covers, str)}
    value = {norm(r.district): r.zone for r in zone.itertuples()}; value.update({k: value[v] for k, v in extra.items()})
    col = {1: "#E0A458", 2: "#2B689F"}; names = {1: "Southern zone", 2: "Northern zone"}
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 3.1), gridspec_kw=dict(width_ratios=[1, 1.15], wspace=.22))
    for f in json.loads((DATA / "gha_admin2.geojson").read_text())["features"]:
        key = ALIAS.get(norm(f["properties"]["adm2_name"]), norm(f["properties"]["adm2_name"]))
        if key in value: a.add_collection(PolyCollection(rings(f["geometry"]), facecolor=col[value[key]], edgecolor="white", linewidth=.4))
    for f in json.loads((DATA / "gha_admin1.geojson").read_text())["features"]:
        if f["properties"]["adm1_name"] in {"Northern", "Savannah", "North East", "Northern East", "Upper East", "Upper West"}:
            a.add_collection(PolyCollection(rings(f["geometry"]), facecolor="none", edgecolor=INK, linewidth=.8))
    a.autoscale(); a.set_aspect(1 / np.cos(np.radians(9.6))); a.axis("off"); a.set_title("Zones and regional borders")
    a.legend(handles=[Patch(fc=col[i], label=names[i]) for i in (2, 1)], loc="upper center", bbox_to_anchor=(.5, .02), ncol=2, columnspacing=1.2)
    c = pd.read_csv(OUT / "zone_calendars.csv", index_col=0); x = np.arange(36)
    for i, m, ls in ((1, "o", "--"), (2, "s", "-")): b.plot(x, c[str(i)], ls, marker=m, ms=3, lw=1.5, color={1: "#A8651A", 2: "#2B689F"}[i], label=names[i])
    b.set(xticks=x[::6], xticklabels=[MONTHS[k // 3] for k in x[::6]], ylim=(0, None), ylabel="Mean rainfall per\nten-day period (mm)", title="Mean annual cycle, 1981 to 2025"); b.legend(loc="upper left")
    for ax, l, dx in ((a, "a", -.1), (b, "b", -.2)): ax.text(dx, 1.05, l, transform=ax.transAxes, fontweight="bold", fontsize=10)
    fig.savefig(FIG / "fig6_rainfall_zones.png"); return fig


ALL = [("fig1_reliable_dates_map.png", fig_map, 6.5), ("fig2_test_on_unseen_years.png", fig_test, 7.2), ("fig3_dry_spell_risk.png", fig_risk, 6.5), ("fig4_no_clear_shift.png", fig_trend, 7.2), ("fig5_vegetation_check.png", fig_veg, 4.6), ("fig6_rainfall_zones.png", fig_zones, 7.2)]
if __name__ == "__main__":
    for _, f, _ in ALL: plt.close(f())
