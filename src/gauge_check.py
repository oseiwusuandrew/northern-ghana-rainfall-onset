"""How complete are the free daily rain gauge records for Ghana (NOAA GHCN-Daily)?

Run:  python src/gauge_check.py      Downloads one small file per station.
"""
from pathlib import Path
import sys, urllib.request
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
CACHE = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "data" / "gauges"
CACHE.mkdir(parents=True, exist_ok=True)
URL = "https://www.ncei.noaa.gov/data/global-historical-climatology-network-daily/access/{}.csv"
STATIONS = {"GHM000654" + k: v for k, v in {"01": "Navrongo", "04": "Wa", "16": "Bole", "18": "Tamale", "32": "Wenchi", "37": "Kete-Krachi", "39": "Sunyani", "42": "Kumasi",
            "45": "Sefwi Bekwai", "53": "Ho", "57": "Akim Oda", "59": "Koforidua", "60": "Akuse", "65": "Axim", "67": "Takoradi", "72": "Accra (Kotoka)", "73": "Tema", "75": "Ada"}.items()}
rows = []
for code, name in STATIONS.items():
    f = CACHE / f"{code}.csv"
    if not f.exists():
        urllib.request.urlretrieve(URL.format(code), f)
    d = pd.read_csv(f, usecols=["DATE", "PRCP"], parse_dates=["DATE"]).dropna()
    d = d[(d.DATE.dt.year >= 1981) & d.DATE.dt.month.between(3, 7)]                 # the search window, 153 days
    share = d.groupby(d.DATE.dt.year).DATE.nunique() / 153
    rows.append((code, name, len(d), round(share.max(), 3), int((share >= .9).sum())))
t = pd.DataFrame(rows, columns=["station", "name", "days_with_rain_value", "most_complete_season", "seasons_90pct_complete"])
t.to_csv(ROOT / "outputs" / "gauge_completeness.csv", index=False)
print(t.to_string())
