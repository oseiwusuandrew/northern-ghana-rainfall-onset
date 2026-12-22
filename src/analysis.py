"""When have the rains reliably started? Northern Ghana, 1981-2026.

The rainfall file uses older boundaries: its 50 areas cover all 55 present districts.

Run from the project folder:  python src/analysis.py
Reads data/, writes outputs/. Needs numpy, pandas, scipy, openpyxl.

A "dekad" is a 10-day period. Dekads are numbered 0-35 through the year
(0 = 1-10 January, 9 = 1-10 April).
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parents[1]
DATA, OUT = ROOT / "data", ROOT / "outputs"
OUT.mkdir(exist_ok=True)

# ---- Settings ------------------------------------------------------------
NORTH = ["Northern", "Savannah", "Northern East", "Upper East", "Upper West"]
WET, FOLLOW = 25, 20      # mm in one dekad; mm in the next two (USGS/FEWS NET rule)
FIRST, LAST = 6, 20       # search from 1-10 March to 21-31 July
RELIABLE = 0.80           # "reliable" = started in at least 8 years of 10
TRAIN_END = 2010          # dates learned on 1981-2010, tested on 2011-2026
DRY = 10                  # mm; a dekad below this is counted as dry
N_PERM, SEED = 5000, 2026
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
result = {}


def label(k):
    m, d = divmod(int(k), 3)
    return f"{['1-10', '11-20', '21-end'][d]} {MONTHS[m]}"


def dekad(dates):
    return (dates.dt.month - 1) * 3 + ((dates.dt.day - 1) // 10).clip(upper=2)


def onset(rain, wet=WET, follow=FOLLOW, first=FIRST, last=LAST):
    """First dekad with >= wet mm followed by >= follow mm in the next two."""
    v = rain.values
    out = np.full(len(v), np.nan)
    for k in range(last, first - 1, -1):
        out[(v[:, k] >= wet) & (v[:, k + 1] + v[:, k + 2] >= follow)] = k
    return pd.Series(out, index=rain.index)


def reliable_dekad(x, share=RELIABLE):
    """Earliest dekad by which the rains had started in at least `share` of years."""
    x = np.sort(np.asarray(x, float))      # a year with no onset sorts last
    return x[int(np.ceil(share * len(x) - 1e-9)) - 1]


# ---- 1. Load and audit ---------------------------------------------------
names = pd.read_excel(DATA / "gha_admin_names.xlsx", sheet_name="ADM2")
names = names.set_index("ADM2_PCODE")[["ADM2_EN", "ADM1_EN", "AREA_SQKM"]]
names.columns = ["district", "region", "area_km2"]
names["district"] = names.district.replace({"Bolga  East": "Bolgatanga East"})
north = names[names.region.isin(NORTH)].copy()
north["region"] = north.region.replace({"Northern East": "North East"})

# Five newer districts are still inside the district they were split from
MERGED = {"GH0806": "GH0811", "GH0906": "GH0901", "GH1103": "GH1104", "GH1204": "GH1205", "GH1215": "GH1209"}
true_area = north.area_km2.groupby(lambda p: MERGED.get(p, p)).sum()
north["also_covers"] = pd.Series({new: north.district[old] for old, new in MERGED.items()})
north = north.drop(index=list(MERGED)).sort_index()      # same order as every table built below

rain = pd.read_csv(DATA / "gha-rainfall-subnat-full.csv", low_memory=False)
rain = rain[rain.adm_level.eq(2) & rain.PCODE.isin(north.index)].copy()
rain["date"] = pd.to_datetime(rain.date)
rain["year"], rain["dekad"] = rain.date.dt.year, dekad(rain.date)
used = rain[rain.dekad.between(FIRST, LAST + 2)]
north["rain_pixels"] = rain.groupby("PCODE").n_pixels.first()
ratio = north.rain_pixels * 0.05 ** 2 * 111.32 ** 2 * np.cos(np.radians(9.6)) / true_area   # pixel area vs mapped area
result["audit"] = dict(
    size_check_r=float(np.corrcoef(np.log(north.rain_pixels), np.log(true_area.loc[north.index]))[0, 1]),
    size_check_ratio=[float(ratio.min()), float(ratio.median()), float(ratio.max())],
    districts=int(rain.PCODE.nunique()), years=int(rain.year.nunique()),
    first=str(rain.date.min().date()), last=str(rain.date.max().date()),
    duplicates=int(rain.duplicated(["PCODE", "date"]).sum()),
    missing=int(rain.rfh.isna().sum()), negative=int((rain.rfh < 0).sum()),
    missing_dekads_in_window=int(rain.PCODE.nunique() * rain.year.nunique() * (LAST + 3 - FIRST) - len(used)),
    non_final_in_window=int((used.version != "final").sum()),
    fewest_pixels=int(north.rain_pixels.min()), median_pixels=float(north.rain_pixels.median()),
    under_4_pixels=north[north.rain_pixels < 4].district.tolist())

R = rain.pivot(index=["PCODE", "year"], columns="dekad", values="rfh")
on = onset(R)
O = on.unstack("PCODE")                       # years x districts
YEARS = O.index.values
assert list(O.columns) == list(north.index), "district order must match"
result["no_onset_district_years"] = int(O.isna().sum().sum())

# ---- 2. Usual and reliable start of the rains ----------------------------
T = north.copy()
T["earliest"], T["usual"] = O.min(), O.apply(lambda s: reliable_dekad(s, .5))
T["reliable"], T["latest"] = O.apply(reliable_dekad), O.max()
T["sd_days"] = O.std() * 10
rng = np.random.default_rng(SEED)
boot = np.array([[reliable_dekad(c) for c in O.values[rng.integers(0, len(YEARS), len(YEARS))].T] for _ in range(1000)])
T["reliable_lo"], T["reliable_hi"] = np.percentile(boot, [2.5, 97.5], axis=0, method="nearest")

# ---- 3. Held-out test ----------------------------------------------------
train, test = O.loc[:TRAIN_END], O.loc[TRAIN_END + 1:]


def score(dates, test):
    started = test.le(dates, axis=1)
    wait = (dates - test).where(started).stack() * 10
    return dict(started_share=float(started.values.mean()), mean_wait_days=float(wait.mean()),
                worst_year_share=float(started.mean(axis=1).min()), worst_year=int(started.mean(axis=1).idxmin()))


district_dates = train.apply(reliable_dekad)
one_date = pd.Series(reliable_dekad(train.values.ravel()), index=O.columns)
region_dates = pd.Series({p: reliable_dekad(train[T.index[T.region == T.region[p]]].values.ravel()) for p in O.columns})
result["held_out"] = dict(
    train_years=len(train), test_years=len(test),
    district=score(district_dates, test), region=score(region_dates, test),
    one_date=dict(score(one_date, test), date=label(one_date.iloc[0])),
    usual_date=score(train.apply(lambda s: reliable_dekad(s, .5)), test))
yearly = test.le(district_dates, axis=1).mean(axis=1)
b = [yearly.values[rng.integers(0, len(yearly), len(yearly))].mean() for _ in range(10000)]
result["held_out"]["district"]["ci95_by_year"] = np.percentile(b, [2.5, 97.5]).round(3).tolist()
fair = {n: test.le(d, axis=1).mean() for n, d in [("district", district_dates), ("region", region_dates), ("one_date", one_date)]}
result["held_out"]["districts_below_70pct"] = {n: int((s < .7).sum()) for n, s in fair.items()}
T["held_out_share"] = fair["district"]
result["held_out"]["share_in_training_years"] = float(train.le(district_dates, axis=1).values.mean())
cmp = pd.DataFrame({n + "_" + k: g for n, d in [("district", district_dates), ("one_date", one_date)] for k, g in
                    [("started", test.le(d, axis=1).mean().groupby(T.region).mean()),
                     ("days_waited_after_rain", ((d - test).where(test.le(d, axis=1)) * 10).T.groupby(T.region).mean().mean(axis=1))]})
cmp.round(3).to_csv(OUT / "one_date_vs_district_dates.csv")
yearly.rename("share_started").to_csv(OUT / "held_out_by_year.csv")
# rolling check: each year from 2001 judged only by dates learned from the years before it
roll = [O.loc[y].le(O.loc[:y - 1].apply(reliable_dekad)).mean() for y in range(2001, YEARS[-1] + 1)]
result["held_out"]["rolling_from_2001"] = float(np.mean(roll))

# ---- 4. Risk of a dry spell in the 30 days after planting ----------------
V = R.reindex(pd.MultiIndex.from_product([O.columns, YEARS])).values.reshape(len(O.columns), len(YEARS), -1)
risk = {k: (V[:, :, k:k + 3] < DRY).any(axis=2) for k in range(FIRST, LAST + 1)}   # dekad k and the two after it
RK = pd.DataFrame({k: risk[k].mean(axis=1) for k in risk}, index=O.columns)
first_wet = np.where((V[:, :, FIRST:LAST + 1] >= WET).any(axis=2), (V[:, :, FIRST:LAST + 1] >= WET).argmax(axis=2) + FIRST, -1)
result["risk"] = dict(
    first_wet_dekad_was_false_start=float((first_wet != O.T.values)[first_wet >= 0].mean()),
    dry_dekad_if_planted_usual=float(np.mean([RK.loc[p, T.usual[p]] for p in RK.index])),
    dry_dekad_if_planted_reliable=float(np.mean([RK.loc[p, T.reliable[p]] for p in RK.index])),
    dry_dekad_if_planted_one_dekad_before_usual=float(np.mean([RK.loc[p, max(FIRST, T.usual[p] - 1)] for p in RK.index])))
T["dry_risk_usual"] = [RK.loc[p, T.usual[p]] for p in RK.index]
T["dry_risk_reliable"] = [RK.loc[p, T.reliable[p]] for p in RK.index]
rr = RK.groupby(T.region).mean()
rr.columns = [label(k) for k in rr.columns]
rr.round(3).to_csv(OUT / "dry_spell_risk_by_region.csv")

# ---- 5. Is the start of the rains shifting? ------------------------------
t = YEARS - YEARS.mean()


def slopes(M):
    return (t @ (M - M.mean(axis=0))) / (t @ t) * 100          # days per decade


F = O.fillna(LAST + 1)
obs = slopes(F.values)
perm = np.array([slopes(F.values[rng.permutation(len(t))]) for _ in range(N_PERM)])  # whole years shuffled: keeps neighbours together
T["trend_days_per_decade"] = obs
T["trend_p"] = ((np.abs(perm) >= np.abs(obs) - 1e-9).sum(axis=0) + 1) / (N_PERM + 1)
q = stats.false_discovery_control(T.trend_p)
sig = lambda s: (np.abs(s) >= np.quantile(np.abs(perm), .95, axis=0) - 1e-9).sum(axis=-1)
reg = F.T.groupby(T.region).mean().T
reg["All five regions"] = F.mean(axis=1)
rows = []
for c in reg:
    m = stats.linregress(YEARS, reg[c])
    h = stats.t.ppf(.975, len(t) - 2) * m.stderr
    rows.append((c, m.slope * 100, (m.slope - h) * 100, (m.slope + h) * 100, m.pvalue, stats.kendalltau(YEARS, reg[c]).pvalue))
trend = pd.DataFrame(rows, columns=["region", "days_per_decade", "lo95", "hi95", "p_ols", "p_kendall"])
trend.round(3).to_csv(OUT / "trend_by_region.csv", index=False)
result["trend"] = dict(
    districts_p05=int((T.trend_p < .05).sum()), later=int(((T.trend_p < .05) & (obs > 0)).sum()), earlier=int(((T.trend_p < .05) & (obs < 0)).sum()),
    after_fdr=int((q < .05).sum()), p_field=float((np.sum(sig(perm) >= sig(obs)) + 1) / (N_PERM + 1)),
    range_days_per_decade=[float(obs.min()), float(np.median(obs)), float(obs.max())])
(reg * 10).round(2).to_csv(OUT / "onset_by_region_year.csv")

# ---- 6. Independent check: does vegetation green up later in late years? --
nd = pd.read_csv(DATA / "gha-ndvi-subnat-full.csv", low_memory=False)
nd = nd[nd.adm_level.eq(2) & nd.PCODE.isin(north.index)].copy()
nd["date"] = pd.to_datetime(nd.date)
nd["year"], nd["dekad"] = nd.date.dt.year, dekad(nd.date)
N = nd[nd.year >= 2003].pivot(index=["PCODE", "year"], columns="dekad", values="vim")


def green_up(x):
    """Dekad at which NDVI has made half its rise from dry-season low to wet-season peak."""
    if np.isnan(x[:27]).any():
        return np.nan
    lo = int(np.argmin(x[:18])); hi = lo + int(np.argmax(x[lo:27]))
    half = (x[lo] + x[hi]) / 2
    for k in range(lo + 1, hi + 1):
        if x[k] >= half:
            return k - 1 + (half - x[k - 1]) / (x[k] - x[k - 1])
    return np.nan


G = N.apply(lambda s: green_up(s.values), axis=1).unstack("PCODE")
C = O.loc[G.index].where(G.notna())
T["green_up"] = G.mean()
result["vegetation"] = dict(years=len(G), missing=int(G.isna().sum().sum()),
    between_districts_r=float(stats.spearmanr(C.mean(), G.mean())[0]))
A, B = C - C.mean(), G - G.mean()
veg = []
for name in list(sorted(T.region.unique())) + ["All five regions"]:
    p = T.index if name.startswith("All") else T.index[T.region == name]
    a, g = A[p].mean(axis=1).values, B[p].mean(axis=1).values
    r = stats.spearmanr(a, g)[0]
    null = np.array([stats.spearmanr(rng.permutation(a), g)[0] for _ in range(2000)])
    veg.append((name, r, float(((null >= r - 1e-9).sum() + 1) / 2001), float(np.polyfit(a, g, 1)[0])))
keep = A.index != 2015      # is the match carried by one extreme year?
result["vegetation"]["all_regions_r_without_2015"] = float(stats.spearmanr(A.mean(axis=1)[keep], B.mean(axis=1)[keep])[0])
veg = pd.DataFrame(veg, columns=["region", "spearman_r", "p_one_sided", "greenup_days_per_onset_day"])
veg.round(3).to_csv(OUT / "vegetation_check.csv", index=False)
pd.DataFrame({"onset_anomaly_days": A.mean(axis=1) * 10, "greenup_anomaly_days": B.mean(axis=1) * 10}).round(2).to_csv(OUT / "vegetation_check_years.csv")

# ---- 7. Does the answer depend on my choices? ----------------------------
S = []
for name, kw, share in [("Main rule", {}, .8), ("Wet dekad 20 mm", dict(wet=20), .8), ("Wet dekad 30 mm", dict(wet=30), .8),
                        ("Follow-up 30 mm", dict(follow=30), .8), ("Follow-up 40 mm", dict(follow=40), .8),
                        ("Search from 1 February", dict(first=3), .8), ("Search from 1 April", dict(first=9), .8),
                        ("Rain cut by 10%", dict(scale=.9), .8), ("Rain raised by 10%", dict(scale=1.1), .8),
                        ("Reliable = 9 years in 10", {}, .9), ("1991-2026 only", dict(since=1991), .8)]:
    kw = dict(kw); f, y0 = kw.pop("scale", 1), kw.pop("since", 1981)
    o = onset(R * f, **kw).unstack("PCODE").loc[y0:]
    d = o.apply(lambda s: reliable_dekad(s, share)) - T.reliable
    S.append((name, float((d * 10).mean()), float((d.abs() < .5).mean()), float((d.abs() < 1.5).mean()), float(stats.spearmanr(d + T.reliable, T.reliable)[0])))
S = pd.DataFrame(S, columns=["variation", "mean_change_days", "same_dekad", "within_one_dekad", "rank_r"])
assert S.loc[0, "rank_r"] > .999 and S.loc[0, "mean_change_days"] == 0, "main rule must reproduce itself"
S.round(3).to_csv(OUT / "sensitivity.csv", index=False)

# ---- 8. Save -------------------------------------------------------------
for c in ["earliest", "usual", "reliable", "latest", "reliable_lo", "reliable_hi"]:
    T[c + "_dates"] = [label(k) if k == k and k < 36 else "none" for k in T[c]]
T.sort_values(["reliable", "region", "district"]).round(3).to_csv(OUT / "district_dates.csv", index_label="pcode")
gr = T.groupby("region").agg(districts=("district", "size"), usual=("usual", "median"), reliable=("reliable", "median"), first_reliable=("reliable", "min"),
                             last_reliable=("reliable", "max"), sd_days=("sd_days", "median"), held_out=("held_out_share", "mean"))
gr.to_csv(OUT / "region_summary.csv")
result = json.loads(json.dumps(result), parse_float=lambda x: round(float(x), 6))
(OUT / "results.json").write_text(json.dumps(result, indent=1))
if __name__ == "__main__":
    print(json.dumps(result, indent=1)); print(gr.round(2).to_string()); print(trend.round(2).to_string()); print(veg.round(3).to_string()); print(S.round(2).to_string())
    print(cmp.round(2).to_string()); print(T.groupby("region")[["dry_risk_usual", "dry_risk_reliable"]].mean().round(2).to_string()); print(rr.iloc[:, :9].round(2).to_string())
    print(T[["district", "region", "earliest_dates", "usual_dates", "reliable_dates", "latest_dates", "reliable_lo_dates", "reliable_hi_dates", "trend_days_per_decade", "trend_p", "dry_risk_reliable", "held_out_share"]].round(2).to_string(index=False))
