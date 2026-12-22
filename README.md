# Rainfall onset dates for northern Ghana, 1981 to 2026

This repository holds the data processing, analysis and manuscript for a study of when the rains begin in the five northern regions of Ghana. It estimates, for each district, the ten-day period by which onset has occurred in at least 80% of years (D80), and tests how far those dates can be trusted.

[Interactive map](https://oseiwusuandrew.github.io/northern-ghana-rainfall-onset/) | [Manuscript (PDF)](paper/manuscript.pdf) | [Dates for every area (CSV)](outputs/district_dates.csv)

![Map of 80% onset dates](figures/fig1_reliable_dates_map.png)

## Findings

| Question | Result |
|---|---|
| Range of D80 | 1-10 April in the south of the study area to 21-31 May in the far north-east |
| Dates fixed on 1981 to 2010, applied to 2011 to 2026 | Held in 90% of area-years (95% interval 83 to 96%) |
| Agreement with published gauge means at five stations | Mean absolute difference of 2.4 days |
| Dry ten-day period within 30 days of sowing | 14% of years at the median onset date, 6% at D80 |
| Trend in onset | None detected across the north: -0.3 days per decade (95% interval -2.3 to 1.7). Published trends for single stations disagree with one another |
| Late years recognised by the end of February | No improvement on local climatology with seven predictors |
| Effect of a stricter daily onset rule | D80 about 26 days later |

The last row matters for any use of these dates. D80 depends on the definition of onset and should be quoted with it. The manuscript discusses this and the other limitations, including the need to verify individual years against complete station records.

## Repository contents

| Path | Contents |
|---|---|
| `paper/` | Manuscript in PDF and Markdown |
| `src/analysis.py` | Onset dates, held-out test, dry spells, trend, vegetation check, sensitivity |
| `src/regression.py`, `src/classification.py` | Prediction of late years |
| `src/zones.py` | Rainfall zones |
| `src/robustness.py` | Gauge comparison, second rainfall product, alternative rule, other splits, station trends, drift between products |
| `src/gauge_check.py` | Completeness of public gauge records |
| `src/figures.py`, `src/build_site.py` | Figures and interactive map |
| `outputs/` | Result tables |

## Reproducing the results

Place these files in `data/`. The remaining inputs are already there.

| File | Source |
|---|---|
| `gha-rainfall-subnat-full.csv` | [Humanitarian Data Exchange, rainfall](https://data.humdata.org/dataset/gha-rainfall-subnational) |
| `gha-ndvi-subnat-full.csv` | [Humanitarian Data Exchange, NDVI](https://data.humdata.org/dataset/gha-ndvi-subnational) |
| `gha_admin1.geojson`, `gha_admin2.geojson` | [Humanitarian Data Exchange, boundaries](https://data.humdata.org/dataset/cod-ab-gha) |

```
pip install -r requirements.txt
python src/analysis.py
python src/regression.py
python src/classification.py
python src/zones.py
python src/robustness.py
python src/gauge_check.py
python src/figures.py
python src/build_site.py
```

Results in the manuscript use files downloaded on 22 December 2026. The providers update them every ten days.

## Data sources and licences

Rainfall is CHIRPS version 2 (Climate Hazards Center, UC Santa Barbara), processed by the World Food Programme, CC BY. NDVI is from NASA MODIS, processed by the World Food Programme, CC BY. Boundaries are from OCHA, CC BY-IGO. Daily rainfall is from NASA POWER, ocean indices are from NOAA, and gauge records are from NOAA GHCN-Daily. Full references are in the manuscript.

## Citation

Osei-Wusu, A. (2026). *Rainfall onset dates at fixed probability for the districts of northern Ghana, 1981 to 2026: estimation, validation and predictability*. https://github.com/oseiwusuandrew/northern-ghana-rainfall-onset
