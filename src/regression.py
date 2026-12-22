"""Can the start of the rains be predicted from what is known by the end of February?

Run after analysis.py:  python src/regression.py
Learns on 1982-2010, is judged on 2011-2026. Errors are in days.
"""
import json, re, sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.linear_model import LassoCV, LinearRegression, RidgeCV
from sklearn.metrics import mean_absolute_error, r2_score, root_mean_squared_error
from sklearn.model_selection import GroupKFold
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

sys.path.insert(0, str(Path(__file__).resolve().parent))
from analysis import DATA, OUT, O, R, T, TRAIN_END        # same dates as the main study

ALIAS = {"daffiamabussie": "daffiamabussieissa", "mamprusieast": "eastmamprusi", "gonjacentral": "centralgonja", "sawla": "sawlatunakalba",
         "gushiegu": "gushegu", "kumbumgu": "kumbungu", "tamalenorthsubmetro": "tamale", "tatale": "tatalesanguli"}
norm = lambda s: re.sub(r"[^a-z]", "", re.sub(r"\b(municipal|metropolitan|metropolis|district)\b", "", s.lower()))


def centre(geom):
    """Centre of the largest polygon of a district."""
    best = (0, None)
    for poly in geom["coordinates"] if geom["type"] == "MultiPolygon" else [geom["coordinates"]]:
        x, y = np.array(poly[0])[:, 0], np.array(poly[0])[:, 1]
        c = x[:-1] * y[1:] - x[1:] * y[:-1]
        if abs(c.sum()) > best[0]:
            best = (abs(c.sum()), (((x[:-1] + x[1:]) * c).sum() / (3 * c.sum()), ((y[:-1] + y[1:]) * c).sum() / (3 * c.sum())))
    return best[1]


def monthly(name):
    rows = [l.split() for l in (DATA / name).read_text().splitlines()[1:]]
    return pd.DataFrame({int(r[0]): [float(v) for v in r[1:]] for r in rows if len(r) == 13}, index=range(1, 13)).T.replace(-99.99, np.nan)


# ---- One row per area and year, using only what is known by the end of February ----
where = {ALIAS.get(norm(f["properties"]["adm2_name"]), norm(f["properties"]["adm2_name"])): centre(f["geometry"])
         for f in json.loads((DATA / "gha_admin2.geojson").read_text())["features"]}
pos = pd.DataFrame({p: where[norm(d)] for p, d in T.district.items()}, index=["longitude", "latitude"]).T
oni = pd.read_csv(DATA / "oni.ascii.txt", sep=r"\s+")
oni = oni[oni.SEAS == "NDJ"].set_index("YR").ANOM                  # Nov-Jan, listed under the year of its December
tna, tsa = monthly("tna.data"), monthly("tsa.data")

D = O.stack().rename("start").reset_index()
D["start"] *= 10                                                   # days, counted in ten-day steps
D = D.join(pos, on="PCODE")
D["jan_feb_rain_mm"] = R[range(6)].sum(axis=1).reindex(pd.MultiIndex.from_frame(D[["PCODE", "year"]])).values
D["last_years_start"] = (O.shift(1) * 10).stack().reindex(pd.MultiIndex.from_frame(D[["year", "PCODE"]])).values
D["pacific_nino"] = D.year.sub(1).map(oni)
D["north_atlantic"], D["south_atlantic"] = D.year.map(tna[1]), D.year.map(tsa[1])      # January
D = D.dropna().reset_index(drop=True)
X = ["latitude", "longitude", "jan_feb_rain_mm", "last_years_start", "pacific_nino", "north_atlantic", "south_atlantic"]
train, test = D[D.year <= TRAIN_END], D[D.year > TRAIN_END]

# ---- Models. Penalty strength is chosen inside the training years, whole years kept together ----
folds = list(GroupKFold(n_splits=5).split(train, groups=train.year))
alphas = np.logspace(-2, 4, 40)
ols = make_pipeline(StandardScaler(), LinearRegression()).fit(train[X], train.start)
ridge = make_pipeline(StandardScaler(), RidgeCV(alphas=alphas, cv=folds)).fit(train[X], train.start)
lasso = make_pipeline(StandardScaler(), LassoCV(alphas=np.logspace(-2, 1.3, 40), cv=folds)).fit(train[X], train.start)
simple = make_pipeline(StandardScaler(), LinearRegression()).fit(train[["latitude"]], train.start)
pred = {
    "Same date everywhere": np.full(len(test), train.start.mean()),
    "Each area's own average": test.PCODE.map(train.groupby("PCODE").start.mean()).values,
    "Simple regression (latitude)": simple.predict(test[["latitude"]]),
    "Multiple regression (7 predictors)": ols.predict(test[X]),
    "Ridge (7 predictors)": ridge.predict(test[X]),
    "LASSO (7 predictors)": lasso.predict(test[X])}

rng = np.random.default_rng(2026)
years = test.year.unique()
by_year = {n: pd.Series(np.abs(p - test.start.values)).groupby(test.year.values).mean() for n, p in pred.items()}
draws = [rng.choice(years, len(years)) for _ in range(5000)]
rows = []
for n, p in pred.items():
    gap = by_year[n] - by_year["Each area's own average"]
    lo, hi = np.percentile([gap.loc[d].mean() for d in draws], [2.5, 97.5])
    rows.append((n, root_mean_squared_error(test.start, p), mean_absolute_error(test.start, p), r2_score(test.start, p), gap.mean(), lo, hi))
S = pd.DataFrame(rows, columns=["model", "rmse_days", "mae_days", "r2", "mae_minus_area_average", "lo95", "hi95"])
S.round(3).to_csv(OUT / "regression_scores.csv", index=False)
C = pd.DataFrame({"multiple": ols[-1].coef_, "ridge": ridge[-1].coef_, "lasso": lasso[-1].coef_}, index=X)
C.round(3).to_csv(OUT / "regression_coefficients.csv", index_label="predictor")
info = dict(train_rows=len(train), test_rows=len(test), first_train_year=int(train.year.min()), ridge_alpha=float(ridge[-1].alpha_), lasso_alpha=float(lasso[-1].alpha_),
            days_later_per_degree_north=float(simple[-1].coef_[0] / simple[0].scale_[0]), train_r2_latitude=float(simple.score(train[["latitude"]], train.start)),
            mean_correlation_between_areas=float(O.corr().values[np.triu_indices(50, 1)].mean()))
(OUT / "regression_info.json").write_text(json.dumps({k: round(v, 4) for k, v in info.items()}, indent=1))
D.round(4).to_csv(OUT / "regression_table.csv", index=False)
if __name__ == "__main__":
    print(info); print(S.round(2).to_string()); print(C.round(2).to_string())
