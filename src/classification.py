"""Can any common method flag a late year by the end of February?

Run after regression.py:  python src/classification.py
"Late" = the rains had not started by the area's own usual period (its 1982-2010 median).
Models learn on 1982-2010 and are judged on 2011-2026.
"""
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.exceptions import ConvergenceWarning
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import brier_score_loss, precision_score, recall_score, roc_auc_score
from sklearn.model_selection import GridSearchCV, GroupKFold
from sklearn.naive_bayes import GaussianNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

warnings.filterwarnings("ignore", category=ConvergenceWarning)
warnings.filterwarnings("ignore", category=FutureWarning)
OUT = Path(__file__).resolve().parents[1] / "outputs"
X = ["latitude", "longitude", "jan_feb_rain_mm", "last_years_start", "pacific_nino", "north_atlantic", "south_atlantic"]
D = pd.read_csv(OUT / "regression_table.csv")
usual = D[D.year <= 2010].groupby("PCODE").start.quantile(.5, interpolation="lower")
D["late"] = (D.start > D.PCODE.map(usual)).astype(int)
train, test = D[D.year <= 2010], D[D.year > 2010]
folds = list(GroupKFold(n_splits=5).split(train, groups=train.year))       # whole years kept together

MODELS = {
    "Logistic regression": (LogisticRegression(max_iter=2000), {"C": [.001, .01, .1, 1, 10]}),
    "Random forest": (RandomForestClassifier(n_estimators=300, random_state=1, n_jobs=1), {"max_depth": [2, 4, 8], "min_samples_leaf": [10, 50]}),
    "Support vector machine": (SVC(probability=True, random_state=1), {"C": [.01, .1, 1], "gamma": [.01, .1]}),
    "K-nearest neighbours": (KNeighborsClassifier(), {"n_neighbors": [25, 75, 150, 300]}),
    "Naive Bayes": (GaussianNB(), {"var_smoothing": [1e-9, .1, 1]}),
    "Neural network": (MLPClassifier(random_state=1, max_iter=400), {"hidden_layer_sizes": [(8,), (16, 8)], "alpha": [.1, 10, 100]})}
prob = {"Always the 1982-2010 rate": np.full(len(test), train.late.mean())}
chosen = {}
for name, (model, grid) in MODELS.items():
    pipe = make_pipeline(StandardScaler(), model)
    step = pipe.steps[-1][0]
    g = GridSearchCV(pipe, {f"{step}__{k}": v for k, v in grid.items()}, cv=folds, scoring="neg_brier_score", n_jobs=2).fit(train[X], train.late)
    prob[name] = g.predict_proba(test[X])[:, 1]
    chosen[name] = "; ".join(f"{k.split('__')[1]}={v}" for k, v in g.best_params_.items())

rng = np.random.default_rng(2026)
years = test.year.unique()
rows_of = {y: np.flatnonzero(test.year.values == y) for y in years}
draws = [np.concatenate([rows_of[y] for y in rng.choice(years, len(years))]) for _ in range(2000)]
y = test.late.values
rows = []
for name, p in prob.items():
    flat = np.ptp(p) == 0
    auc = [roc_auc_score(y[i], p[i]) for i in draws] if not flat else [.5]
    call = p >= .5
    rows.append((name, brier_score_loss(y, p), roc_auc_score(y, p), *np.percentile(auc, [2.5, 97.5]), int(call.sum()),
                 precision_score(y, call, zero_division=np.nan) if call.any() else np.nan, recall_score(y, call), chosen.get(name, "")))
S = pd.DataFrame(rows, columns=["model", "brier", "auc", "auc_lo95", "auc_hi95", "late_calls", "precision", "recall", "settings"])
S.round(3).to_csv(OUT / "classification_scores.csv", index=False)
if __name__ == "__main__":
    print("late share: train", round(train.late.mean(), 3), "test", round(test.late.mean(), 3)); print(S.round(3).to_string())
