"""Which areas share the same rainfall calendar, whatever their region?

Run after analysis.py:  python src/zones.py
"""
import json, sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.cluster import AgglomerativeClustering, KMeans
from sklearn.decomposition import PCA
from sklearn.metrics import adjusted_rand_score, silhouette_score
from sklearn.preprocessing import StandardScaler

sys.path.insert(0, str(Path(__file__).resolve().parent))
from analysis import OUT, R, T, YEARS, label

FULL = [y for y in YEARS if y < 2026]                                # 2026 is not complete
Y = R.reset_index()
Y = Y[Y.year.isin(FULL)]
dekads = list(range(36))


def calendar(years):
    """Average rain in each ten-day period for each area, each period put on the same scale."""
    m = pd.concat([Y[Y.year == y].set_index("PCODE")[dekads] for y in years]).groupby(level=0).mean()
    return m, StandardScaler().fit_transform(m)


mean, Z = calendar(FULL)
km = lambda A, k: KMeans(n_clusters=k, n_init=25, random_state=1).fit_predict(A)
sil = {k: float(silhouette_score(Z, km(Z, k))) for k in range(2, 8)}
k = max(sil, key=sil.get)
z = km(Z, k)
order = T.reliable.reindex(mean.index).groupby(z).mean().sort_values().index
z = pd.Series(z, index=mean.index).map({old: i + 1 for i, old in enumerate(order)})
rng = np.random.default_rng(2026)
stable = [adjusted_rand_score(z, km(calendar(rng.choice(FULL, len(FULL)))[1], k)) for _ in range(200)]
pca = PCA().fit(Z)
info = dict(silhouette=sil, zones=int(k), agreement_with_hierarchical=float(adjusted_rand_score(z, AgglomerativeClustering(k).fit_predict(Z))),
            agreement_when_years_resampled=[float(np.median(stable)), float(np.percentile(stable, 5))],
            agreement_with_regions=float(adjusted_rand_score(z, T.region.reindex(z.index))),
            pca_share_first_two=[float(v) for v in pca.explained_variance_ratio_[:2]],
            pc1_vs_reliable_date=float(abs(np.corrcoef(pca.transform(Z)[:, 0], T.reliable.reindex(z.index))[0, 1])))
info = json.loads(json.dumps(info), parse_float=lambda x: round(float(x), 4))
(OUT / "zones_info.json").write_text(json.dumps(info, indent=1))
P = T.assign(zone=z)
P[["district", "region", "zone", "reliable_dates" if "reliable_dates" in P else "reliable"]].sort_values(["zone", "region", "district"]).to_csv(OUT / "zones.csv", index_label="pcode")
cal = mean.groupby(z).mean().T
cal.index = [label(i) for i in dekads]
cal.round(2).to_csv(OUT / "zone_calendars.csv", index_label="period")
if __name__ == "__main__":
    print(json.dumps(info, indent=1)); print(pd.crosstab(P.zone, P.region).to_string())
    print(P.groupby("zone").reliable.agg(["size", "min", "median", "max"]).to_string()); print(mean.sum(axis=1).groupby(z).mean().round(0).to_dict()); print(cal.round(0).T.to_string())
    print({i: P[P.zone == i].district.tolist() for i in sorted(P.zone.unique())})
