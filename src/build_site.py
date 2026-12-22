"""Build docs/index.html, the interactive district explorer, from outputs/.  Run last."""
import json, sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from analysis import DATA, FIRST, LAST, O, RK, T
from figures import ALIAS, norm, rings


def simplify(p, tol=.004):
    """Douglas-Peucker."""
    keep = np.zeros(len(p), bool); keep[[0, -1]] = True; stack = [(0, len(p) - 1)]
    far = int(np.argmax(np.hypot(*(p - p[0]).T))); keep[far] = True; stack = [(0, far), (far, len(p) - 1)]
    while stack:
        a, b = stack.pop()
        if b - a < 2: continue
        d = p[b] - p[a]; q = p[a + 1:b] - p[a]; n = np.hypot(*d)
        h = np.abs(d[0] * q[:, 1] - d[1] * q[:, 0]) / n if n else np.hypot(*q.T)
        i = int(np.argmax(h))
        if h[i] > tol: keep[a + 1 + i] = True; stack += [(a, a + 1 + i), (a + 1 + i, b)]
    return p[keep]


areas, key = [], {}
for i, p in enumerate(O.columns):
    r = T.loc[p]
    areas.append(dict(n=r.district, r=r.region, also=r.also_covers if isinstance(r.also_covers, str) else "", d50=int(r.usual), d80=int(r.reliable), lo=int(r.reliable_lo), hi=int(r.reliable_hi),
                      y=[int(v) for v in O[p]], dry=[round(float(v) * 100) for v in RK.loc[p]], k=round(float(r.held_out_share) * 16)))
    key[norm(r.district)] = i
    if isinstance(r.also_covers, str): key[norm(r.also_covers)] = i
kx = np.cos(np.radians(9.6)); X0, Y0, SC = -2.95, 11.2, 175
path = lambda q: "M" + "L".join(f"{(x - X0) * kx * SC:.1f} {(Y0 - y) * SC:.1f}" for x, y in simplify(q)) + "Z"
shapes, regions = [], []
for f in json.loads((DATA / "gha_admin2.geojson").read_text())["features"]:
    k = ALIAS.get(norm(f["properties"]["adm2_name"]), norm(f["properties"]["adm2_name"]))
    if k in key and f["properties"]["adm1_name"] in {"Northern", "Savannah", "North East", "Northern East", "Upper East", "Upper West"}:
        shapes.append([key[k], "".join(path(q) for q in rings(f["geometry"]) if len(q) > 8)])
for f in json.loads((DATA / "gha_admin1.geojson").read_text())["features"]:
    if f["properties"]["adm1_name"] in {"Northern", "Savannah", "North East", "Northern East", "Upper East", "Upper West"}:
        regions.append("".join(path(q) for q in rings(f["geometry"]) if len(q) > 8))
assert {s[0] for s in shapes} == set(range(len(areas)))
data = dict(first=FIRST, last=LAST, y0=int(O.index[0]), areas=areas, shapes=shapes, regions=regions)
html = (Path(__file__).resolve().parent / "site_template.html").read_text().replace("/*DATA*/null", json.dumps(data, separators=(",", ":"), ensure_ascii=False))
D = Path(__file__).resolve().parents[1] / "docs"; D.mkdir(exist_ok=True)
(D / "index.html").write_text(html); print(len(html) // 1024, "KB", len(shapes), "shapes")
