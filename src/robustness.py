"""Questions a reviewer could raise, each answered with a test.

Run after regression.py:  python src/robustness.py
"""
import json, sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats
from sklearn.linear_model import LinearRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

sys.path.insert(0, str(Path(__file__).resolve().parent))
from analysis import DATA, OUT, G, O, R, T, V, YEARS, dekad, label, onset, reliable_dekad

rng = np.random.default_rng(2026)
out = {}
R = R.reindex(T.index, level=0)

# Q1  Do the dates agree with rain gauges?  Published means for five northern Ghana Met stations, 1970-2012
#     (Amekudzi et al., 2015, Table 1).  Their rule marks the bend in the average cumulative curve, near 7-8% of
#     annual rain, so the same point (7.5%) is taken from the satellite data.
GAUGE = {"Bole": ("GH1101", 100), "Tamale": ("GH0812", 110), "Yendi": ("GH0815", 110), "Wa": ("GH1310", 110), "Navrongo": ("GH1210", 125)}
rows = []
for name, (p, gauge) in GAUGE.items():
    clim = R.loc[p].loc[1981:2012].mean()
    c = np.r_[0, clim.cumsum() / clim.sum()]
    edge = np.r_[[(pd.Timestamp(2001, k // 3 + 1, 1 + 10 * (k % 3))).dayofyear - 1 for k in range(36)], 365]
    bend = float(np.interp(.075, c, edge))
    o = O.loc[1981:2012, p]
    rows.append((name, T.district[p], gauge, round(bend), round(bend) - gauge, label(reliable_dekad(o, .5)), label(reliable_dekad(o))))
Q1 = pd.DataFrame(rows, columns=["station", "area", "gauge_mean_doy", "satellite_same_rule_doy", "difference_days", "usual_our_rule", "reliable_our_rule"])
Q1.to_csv(OUT / "check_gauge_means.csv", index=False)
out["gauge_means"] = dict(mean_difference=float(Q1.difference_days.mean()), mean_abs_difference=float(Q1.difference_days.abs().mean()), r=float(np.corrcoef(Q1.gauge_mean_doy, Q1.satellite_same_rule_doy)[0, 1]))

# Q2  Does a second rainfall product give the same dates?  NASA POWER (MERRA-2), daily, 1981-2026
P = pd.read_csv(DATA / "nasa_power_daily.csv.gz")
day = pd.to_datetime(P.YEAR.astype(str) + P.DOY.astype(str).str.zfill(3), format="%Y%j")
daily = P[list(T.index)]
PD = daily.groupby([P.YEAR, dekad(day)]).sum().stack()
PD.index.names = ["year", "dekad", "PCODE"]
RP = PD.unstack("dekad").reorder_levels(["PCODE", "year"]).sort_index()
OP = onset(RP.fillna(0)).unstack("PCODE")[T.index]
rel2 = OP.apply(reliable_dekad)
gap = (rel2 - T.reliable) * 10
an = lambda M: M - M.mean()
yr = lambda M: an(M).mean(axis=1)
out["second_product"] = dict(annual_rain_ratio=float(RP.sum(axis=1).groupby("PCODE").mean().mean() / R.sum(axis=1).groupby("PCODE").mean().mean()),
    no_onset=int(OP.isna().sum().sum()), area_rank_r=float(stats.spearmanr(rel2, T.reliable)[0]), mean_gap_days=float(gap.mean()), within_one_dekad=float((gap.abs() <= 10).mean()),
    year_rank_r=float(stats.spearmanr(yr(O), yr(OP))[0]), trend_days_per_decade=float(stats.linregress(YEARS, OP.mean(axis=1)).slope * 100), trend_p=float(stats.linregress(YEARS, OP.mean(axis=1)).pvalue))

# Q3  Does the Ghana Met Agency's daily rule tell the same story?  >20 mm in 3 days, then no 10-day dry spell in 30 days
def met_rule(x, doy, first=60, last=212, longest=10):
    s3 = np.convolve(x, np.ones(3), "full")[2:]
    for i in range(len(x)):
        if first <= doy[i] <= last and s3[i] > 20:
            w = x[i + 3:i + 33] < 1
            run = best = 0
            for z in w:
                run = run + 1 if z else 0
                best = max(best, run)
            if best < longest:
                return doy[i]
    return np.nan
M = pd.DataFrame({p: {y: met_rule(g[p].values, P.DOY[g.index].values) for y, g in daily.groupby(P.YEAR)} for p in T.index})
relM = M.apply(lambda s: np.sort(s.fillna(999).values)[int(np.ceil(.8 * len(s) - 1e-9)) - 1])
doyP = rel2.map(lambda k: pd.Timestamp(2001, int(k) // 3 + 1, 1 + 10 * (int(k) % 3)).dayofyear)
M0 = pd.DataFrame({p: {y: met_rule(g[p].values, P.DOY[g.index].values, longest=99) for y, g in daily.groupby(P.YEAR)} for p in T.index})
rel0 = M0.apply(lambda s: np.sort(s.fillna(999).values)[int(np.ceil(.8 * len(s) - 1e-9)) - 1])
MF = pd.DataFrame({p: {y: met_rule(g[p].values, P.DOY[g.index].values, first=32) for y, g in daily.groupby(P.YEAR)} for p in T.index})
relF = MF.apply(lambda s: np.sort(s.fillna(999).values)[int(np.ceil(.8 * len(s) - 1e-9)) - 1])      # Thompson et al. (2024) search from 1 February
out["met_agency_rule"] = dict(days_later_when_searched_from_1_february=float((relF - doyP).mean()), days_later_from_the_20mm_test_alone=float((rel0 - doyP).mean()), no_onset=int(M.isna().sum().sum()), area_rank_r_with_main=float(stats.spearmanr(relM, T.reliable)[0]), mean_days_later_than_main_rule_same_product=float((relM - doyP)[relM < 999].mean()),
    year_rank_r_same_product=float(stats.spearmanr(yr(M), yr(OP))[0]), trend_days_per_decade=float(stats.linregress(YEARS, M.mean(axis=1)).slope * 10), trend_p=float(stats.linregress(YEARS, M.mean(axis=1)).pvalue))

# Q4  Does the 90% result depend on which years were held out?
blocks = np.array_split(YEARS, 5)
cov = {f"{b[0]}-{b[-1]}": float(O.loc[b].le(O.drop(index=b).apply(reliable_dekad)).values.mean()) for b in blocks}
fwd = {f"train to {e}": float(O.loc[e + 1:].le(O.loc[:e].apply(reliable_dekad)).values.mean()) for e in (1995, 2000, 2005, 2010, 2015)}
out["other_splits"] = dict(blocks=cov, mean=float(np.mean(list(cov.values()))), forward=fwd)

# Q5  Dry-spell result: other thresholds, and dates and risk taken from different years
usual, rel = O.loc[:2010].apply(lambda s: reliable_dekad(s, .5)), O.loc[:2010].apply(reliable_dekad)
late = YEARS > 2010
f = lambda k, mm, yrs: float(np.mean([(V[i][yrs, int(k[p]):int(k[p]) + 3] < mm).any(axis=1).mean() for i, p in enumerate(O.columns)]))
diff = np.array([np.mean([(V[i][j, int(usual[p]):int(usual[p]) + 3] < 10).any() * 1. - (V[i][j, int(rel[p]):int(rel[p]) + 3] < 10).any() for i, p in enumerate(O.columns)]) for j in np.flatnonzero(late)])
bs = [diff[rng.integers(0, len(diff), len(diff))].mean() for _ in range(5000)]
out["dry_spell"] = dict(thresholds_all_years={mm: [f(T.usual, mm, YEARS > 0), f(T.reliable, mm, YEARS > 0)] for mm in (5, 10, 15, 20)},
    unseen_years_10mm=[f(usual, 10, late), f(rel, 10, late)], difference_ci=np.percentile(bs, [2.5, 97.5]).tolist())

# Q6  Does waiting leave enough season?  End = last dekad of the year with at least 25 mm
end = pd.DataFrame({p: [np.flatnonzero(V[i, j, :35] >= 25).max() for j in range(len(YEARS) - 1)] for i, p in enumerate(O.columns)}, index=YEARS[:-1])
left = lambda k: (end + 1 - k) * 10
worst = lambda k: left(k).quantile(.2)
q = pd.DataFrame({"usual_80pct_years_days": worst(T.usual), "reliable_80pct_years_days": worst(T.reliable), "region": T.region})
q.groupby("region").mean().round(0).to_csv(OUT / "check_season_left.csv")
out["season_left"] = dict(usual=float(q.usual_80pct_years_days.mean()), reliable=float(q.reliable_80pct_years_days.mean()), shortest_area=float(q.reliable_80pct_years_days.min()),
    onset_vs_season_total_r=float(stats.spearmanr(yr(O.loc[:2025]), yr(R[range(6, 33)].sum(axis=1).unstack("PCODE").loc[:2025]))[0]))

# Q7  Would another period or method show a trend?
m = O.mean(axis=1) * 10
tr = {f"{a}-{b}": [round(float(stats.linregress(YEARS[(YEARS >= a) & (YEARS <= b)], m.loc[a:b]).slope * 10), 2), round(float(stats.linregress(YEARS[(YEARS >= a) & (YEARS <= b)], m.loc[a:b]).pvalue), 3)] for a, b in ((1981, 2026), (1986, 2010), (1991, 2026), (2001, 2026), (1981, 2019))}
tam = O.loc[1986:2010, "GH0812"] * 10
res = m - np.polyval(np.polyfit(YEARS, m, 1), YEARS)
out["trend"] = dict(periods=tr, tamale_1986_2010=[float(stats.linregress(tam.index, tam).slope * 10), float(stats.linregress(tam.index, tam).pvalue)],
    theil_sen=float(stats.theilslopes(m, YEARS)[0] * 10), lag1_autocorrelation=float(np.corrcoef(res[:-1], res[1:])[0, 1]), without_1987_2015=float(stats.linregress(m.drop([1987, 2015]).index, m.drop([1987, 2015])).slope * 10))

# Q7b  Do single-station trends reported elsewhere appear here, and has CHIRPS drifted against MERRA-2 as gauges were lost?
def line(s):
    f = stats.linregress(s.index, s); h = stats.t.ppf(.975, len(s) - 2) * f.stderr
    return [float(v * 10) for v in (f.slope, f.slope - h, f.slope + h)] + [float(f.pvalue)]
STN = {"Tamale": "GH0812", "Wa": "GH1310", "Navrongo": "GH1210"}
out["station_trends_days_per_decade_lo_hi_p"] = {f"{n} {a}-{b}": line(O.loc[a:b, p] * 10) for n, p in STN.items() for a, b in ((1981, 2016), (1986, 2010), (1981, 2026))}
drift = (O.mean(axis=1) - OP.mean(axis=1)) * 10
out["chirps_minus_merra2_onset"] = dict(trend_lo_hi_p=line(drift), mean_before_2004=float(drift.loc[:2003].mean()), mean_from_2004=float(drift.loc[2004:].mean()),
    year_r_before_2004=float(stats.spearmanr(O.mean(axis=1).loc[:2003], OP.mean(axis=1).loc[:2003])[0]), year_r_from_2004=float(stats.spearmanr(O.mean(axis=1).loc[2004:], OP.mean(axis=1).loc[2004:])[0]))

# Q8  Is the vegetation match real?  It should vanish when green-up is paired with the next year's rain
a, g = yr(O.loc[G.index]), yr(G)
lags = {k: float(stats.spearmanr(a.values[max(0, k):len(a) + min(0, k)], g.values[max(0, -k):len(g) + min(0, -k)])[0]) for k in range(-6, 7)}
shift = [stats.spearmanr(np.roll(a.values, s), g.values)[0] for s in range(1, len(a))]
out["vegetation_placebo"] = dict(all_lags=lags, circular_shifts_as_high=int(sum(c >= lags[0] - 1e-9 for c in shift)), shifts=len(shift), same_year=float(stats.spearmanr(a, g)[0]), next_years_rain=float(stats.spearmanr(a.values[1:], g.values[:-1])[0]), last_years_rain=float(stats.spearmanr(a.values[:-1], g.values[1:])[0]))

# Q9  Is the date an effect of district size?
lat = pd.read_csv(OUT / "regression_table.csv").drop_duplicates("PCODE").set_index("PCODE").latitude
resid = lambda y: y - np.polyval(np.polyfit(lat[T.index], y, 1), lat[T.index])
out["area_size"] = dict(r_with_date=float(stats.spearmanr(T.rain_pixels, T.reliable)[0]), r_after_latitude=float(stats.spearmanr(resid(np.log(T.rain_pixels)), resid(T.reliable))[0]),
    p_after_latitude=float(stats.spearmanr(resid(np.log(T.rain_pixels)), resid(T.reliable))[1]))

# Q10  Does the failed forecast depend on one split?  Each year predicted from all the others
D = pd.read_csv(OUT / "regression_table.csv")
X = ["latitude", "longitude", "jan_feb_rain_mm", "last_years_start", "pacific_nino", "north_atlantic", "south_atlantic"]
e = {"area average": [], "latitude": [], "seven predictors": []}
for y in sorted(D.year.unique()):
    tr_, te = D[D.year != y], D[D.year == y]
    e["area average"].append(np.abs(te.PCODE.map(tr_.groupby("PCODE").start.mean()) - te.start).mean())
    e["latitude"].append(np.abs(LinearRegression().fit(tr_[["latitude"]], tr_.start).predict(te[["latitude"]]) - te.start).mean())
    e["seven predictors"].append(np.abs(make_pipeline(StandardScaler(), LinearRegression()).fit(tr_[X], tr_.start).predict(te[X]) - te.start).mean())
d = np.array(e["seven predictors"]) - np.array(e["area average"])
bs = [d[rng.integers(0, len(d), len(d))].mean() for _ in range(5000)]
out["leave_one_year_out"] = dict({k: float(np.mean(v)) for k, v in e.items()}, difference_ci=np.percentile(bs, [2.5, 97.5]).tolist())

out = json.loads(json.dumps(out), parse_float=lambda x: round(float(x), 3))
(OUT / "robustness.json").write_text(json.dumps(out, indent=1))
if __name__ == "__main__":
    print(Q1.to_string()); print(json.dumps(out, indent=1)); print(q.groupby("region").mean().round(0).to_string())
