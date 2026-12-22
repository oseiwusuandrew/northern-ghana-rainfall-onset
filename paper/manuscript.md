# Rainfall onset dates at fixed probability for the districts of northern Ghana, 1981 to 2026: estimation, validation and predictability

Andrew Osei-Wusu

Independent researcher, Ghana. Correspondence through [github.com/oseiwusuandrew](https://github.com/oseiwusuandrew)

## Abstract

Northern Ghana has a single rainy season, and a crop sown on a false start may have to be sown again. Earlier work on the region has concentrated on mean onset dates and their trends. This study instead estimated the date by which the rains have begun in a stated share of years, for 50 areas that together cover all 55 districts of the five northern regions. Onset was taken from ten-day CHIRPS rainfall for 1981 to 2026 as the first period from 1 March with at least 25 mm, followed by at least 20 mm in the next two. The date reached in 80% of years (D80) ranged from 1-10 April in the south to 21-31 May in the far north-east. Dates fixed on 1981 to 2010 held in 90% of area-years from 2011 to 2026 (95% interval 83 to 96%). Measured at the same point of the annual rainfall curve, satellite onset differed from published gauge means at five stations by 2.4 days on average. A dry ten-day period fell within 30 days of the median onset date in 14% of years and within 30 days of D80 in 6%. No trend was detected. Predictors available by the end of February did not improve on local climatology, whether in regression or in classification of late years. A stricter daily rule moved D80 about 26 days later, so each date should be quoted together with the rule that defines it.

**Keywords:** rainfall onset; northern Ghana; CHIRPS; false start; crop calendar; seasonal prediction

## 1. Introduction

Farmers in northern Ghana decide when to sow with incomplete information about the coming season. In a survey reported by Atiah et al. (2021), 71% relied on traditional knowledge to anticipate the rains, and more than 68% had replanted at least once in the previous five seasons. The authors link replanting to false starts, in which early rain is not sustained, and to higher seed costs. Seedlings can die when sowing precedes reliable rain, while late sowing may leave a crop short of maturity (Thompson et al., 2024). The savannah has one rainy season, unlike the south of the country, which has two (Amekudzi et al., 2015).

Several studies have described onset in Ghana. Amekudzi et al. (2015) used 23 stations for 1970 to 2012 and placed mean onset in the savannah between the second ten-day period of April and the first of May. Atiah et al. (2021) compared satellite estimates, six gauges and farmers' accounts across the north and concluded that onset had become later to the west of 1.5° W and earlier to the east. Gbangou et al. (2019) examined 14 gauges and reported a significant shift towards earlier onset at Tamale, both from 1961 to 1985 and from 1986 to 2010. Kumi et al. (2023) related earlier observed onset to higher national yields of maize, rice and sorghum, with millet as an exception, although they did not test the significance of the relationship.

Two difficulties run through this literature. The first is definition. Fitzpatrick et al. (2015) compared nine definitions for West Africa and found that local onset depended heavily on the definition and dataset chosen. For one definition, lengthening the dry-spell test from 20 to 30 days altered the regional pattern little but delayed mean onset by 25 to 30 days in parts of Ghana and Burkina Faso. The second is that a mean date says little about risk. If onset varies by two weeks from year to year, a farmer who sows on the mean date will often be too early.

This paper therefore estimates onset at fixed probability. It asks by what date the rains have begun in at least 80% of years in each district, and whether dates fixed on past years hold in later ones. It then examines whether sowing at that date is followed by fewer dry spells, whether onset has shifted since 1981, and whether a late year can be recognised by the end of February.

## 2. Materials and methods

### 2.1 Study area

The study covers the Northern, Savannah, North East, Upper East and Upper West regions. The rainfall data follow an earlier set of district boundaries, so 50 areas represent the 55 present districts. Nanton, Tempane, Yunyoo-Nasuan, Bolgatanga East and East Gonja are included in the districts from which they were created. Area codes were matched to names, and the match was checked by comparing the number of rainfall grid cells in each area with its mapped size (r = 0.999).

### 2.2 Data

Table 1 lists the data. CHIRPS merges satellite infrared estimates with gauge observations (Funk et al., 2015). It was obtained as ten-day totals averaged over each area by the World Food Programme. The series was complete for all 46 years, with no duplicate or negative values, and every value between March and August was the final release. The vegetation index had been smoothed and gap-filled by the provider with a Whittaker filter (Eilers, 2003).

Table 1. Data used in the study.

| Variable | Source | Period |
|---|---|---|
| Rainfall, ten-day totals by area | CHIRPS version 2, processed by WFP | 1981 to 2026 |
| Rainfall, daily, at area centres | NASA POWER, from MERRA-2 (Gelaro et al., 2017) | 1981 to 2026 |
| Mean onset at five gauges | Amekudzi et al. (2015), their Table 1 | 1970 to 2012 |
| Vegetation index (NDVI), ten-day | MODIS, processed by WFP | 2003 to 2026 |
| Oceanic Niño Index | NOAA Climate Prediction Center | 1981 to 2025 |
| Tropical North and South Atlantic indices | NOAA PSL, from HadISST (Rayner et al., 2003) | 1982 to 2026 |
| District boundaries | OCHA | 2021 and 2026 |

### 2.3 Definition of onset

Onset was the first ten-day period between 1 March and 31 July with at least 25 mm of rain, provided that the next two periods together brought at least 20 mm. The rule was developed at AGRHYMET for West Africa (Husak et al., 2013) and is applied to observed rainfall in the crop water model that the United States Geological Survey runs for the Famine Early Warning Systems Network (Senay, 2004). It suits ten-day data, which cannot support a rule based on daily dry spells.

### 2.4 Onset at fixed probability

For each area, D50 and D80 are the earliest periods by which onset had occurred in at least 50% and 80% of years. Sampling uncertainty in D80 was estimated by resampling years 1,000 times. To test the dates on independent data, they were recalculated from 1981 to 2010 and applied to 2011 to 2026. The interval for the success rate was obtained by resampling whole years, because areas in the same year are not independent. The date for each area was also compared with one common date for the whole north.

### 2.5 Dry spells after sowing

For every possible sowing period, the share of years was counted in which that period or either of the two after it received less than 10 mm. The count was repeated with thresholds of 5, 15 and 20 mm. It was also repeated with dates taken from 1981 to 2010 and dry spells from 2011 to 2026, so that dates and outcomes came from different years.

### 2.6 Trend

Linear trends in onset were fitted for each region and for the mean of all areas. Significance for single areas was assessed by shuffling whole years 5,000 times, which preserves the correlation between areas (0.35 on average). The number of African gauges contributing to CHIRPS fell from about 2,400 to about 500 over its record (Funk et al., 2015), which could create or hide a trend. The yearly difference in mean onset between CHIRPS and MERRA-2 was therefore also tested for a trend.

### 2.7 Independent checks

Three checks were made. Gauge means were available for Bole, Tamale, Yendi, Wa and Navrongo. Amekudzi et al. (2015) define onset as the first point of greatest curvature of the mean cumulative rainfall curve. Both they and Atiah et al. (2021) place that point at about 7 to 8% of annual rainfall. The date on which CHIRPS reached 7.5% of annual rainfall, averaged over 1981 to 2012, was therefore compared with each gauge mean. The second check repeated the whole calculation with daily MERRA-2 rainfall. The two products are not fully independent, because MERRA-2 corrects its modelled rainfall with observation-based products (Gelaro et al., 2017). MERRA-2 was also used to apply the rule attributed to the Ghana Meteorological Agency by Thompson et al. (2024): more than 20 mm in three days, with no spell of ten or more days below 1 mm in the following 30. They evaluated the rule at Accra and search from 1 February. The search here began on 1 March, as in the main analysis, and was repeated from 1 February. The third check compared onset with vegetation green-up, defined as the point at which the index had completed half its rise from the dry-season minimum to the wet-season maximum.

### 2.8 Prediction of late years

Prediction used only information available by the end of February: latitude, longitude, January and February rainfall, onset in the previous year, the November to January Oceanic Niño Index, and January values of the two Atlantic indices. Models were fitted on 1982 to 2010 and tested on 2011 to 2026. Ordinary least squares, ridge and LASSO regression predicted the onset date. Six classifiers predicted whether onset would fall later than the local median: logistic regression, random forest, support vector machine, k-nearest neighbours, naive Bayes and a small neural network. Settings were chosen by five-fold cross-validation with whole years kept together, since random folds would share information between areas in the same year and give errors that are too small (Roberts et al., 2017). The benchmark was the mean onset of each area in the training years.

### 2.9 Rainfall zones

Areas were grouped by k-means according to their mean rainfall in each of the 36 ten-day periods of the year, after standardising each period. The number of groups was the one with the highest mean silhouette score (Rousseeuw, 1987). The result was compared with hierarchical clustering and with groupings obtained after resampling years.

### 2.10 Software

Calculations were made in Python with NumPy, pandas, SciPy (Virtanen et al., 2020) and scikit-learn (Pedregosa et al., 2011).

## 3. Results

### 3.1 Onset dates

D80 fell on 1-10 May in 24 of the 50 areas (Figure 1). It was earliest, on 1-10 April, in Bole, North East Gonja and Kpandai, and latest, on 21-31 May, in Bawku and Pusiga. Onset occurred in every area in every year. The standard deviation from year to year ranged from 13 to 16 days in the regional medians. Dates for all areas are given in Appendix A.

![Figure 1](../figures/fig1_reliable_dates_map.png)

Figure 1. Period by which onset had occurred in at least 80% of years (D80), 1981 to 2026. Black lines are regional boundaries.

### 3.2 Performance in later years

Dates fixed on 1981 to 2010 held in 90% of the 800 area-years from 2011 to 2026 (95% interval 83 to 96%). D50 held in 68%. Performance was weakest in 2015, when onset had occurred by D80 in only 46% of areas (Figure 2a).

A common date of 1-10 May held in 93% of area-years, but it was poorly matched to the south of the region. In Savannah it fell 32 days after onset on average, against 18 days for the area dates, and in Northern Region 28 days against 18 (Figure 2b). The two approaches were identical in Upper West and North East. In Upper East the common date was earlier than most area dates.

![Figure 2](../figures/fig2_test_on_unseen_years.png)

Figure 2. (a) Share of areas in which onset had occurred by D80 in each held-out year. (b) Mean interval from onset to the date, for years in which onset had occurred by then.

### 3.3 Dry spells after sowing

A dry ten-day period occurred within 30 days in 31% of years when sowing was set one period before D50, in 14% at D50 and in 6% at D80. The decline with later sowing appeared in every region (Figure 3). When dates and dry spells were taken from different years, the shares were 15% at D50 and 5% at D80, a difference of 11 percentage points (95% interval 4 to 17).

Later sowing shortens the season. From D80 to the last ten-day period of the year with at least 25 mm, the time available in 80% of years averaged 162 days, about 11 days fewer than from D50. The shortest was 130 days.

![Figure 3](../figures/fig3_dry_spell_risk.png)

Figure 3. Share of years with a ten-day period below 10 mm within 30 days of each assumed sowing period, 1981 to 2026.

### 3.4 Trend

Mean onset changed by -0.3 days per decade (95% interval -2.3 to 1.7), and no regional trend differed from zero (Figure 4). None of the 50 areas showed a trend at the 5% level. Trends over 1986 to 2010, 1991 to 2026 and 2001 to 2026 were also not significant, with p values of 0.77, 0.94 and 0.28. The difference between CHIRPS and MERRA-2 showed no drift (0.3 days per decade, 95% interval -1.2 to 1.9), so the loss of gauges left no visible mark on onset.

![Figure 4](../figures/fig4_no_clear_shift.png)

Figure 4. (a) Mean onset over the 50 areas in each year, with fitted line. (b) Linear trend by region with 95% intervals.

### 3.5 Agreement with independent evidence

At the same point of the annual rainfall curve, CHIRPS and the gauge means differed by between 1 and 7 days, with a mean absolute difference of 2.4 days (Table 2). The gauge dates are themselves given to within five days.

Table 2. Mean onset at five gauges (Amekudzi et al., 2015) and the corresponding CHIRPS date.

| Station | Gauge mean, 1970 to 2012 | CHIRPS, 1981 to 2012 | Difference (days) |
|---|---|---|---|
| Bole | 10 April | 3 April | -7 |
| Tamale | 20 April | 19 April | -1 |
| Yendi | 20 April | 22 April | 2 |
| Wa | 20 April | 19 April | -1 |
| Navrongo | 5 May | 4 May | -1 |

With the ten-day rule applied to MERRA-2, D80 fell within one ten-day period of the CHIRPS date in 90% of areas and was 4 days earlier on average. The two products agreed on which years were early or late (Spearman r = 0.70), and MERRA-2 also showed no trend (p = 0.62).

Green-up was later in areas with later onset (r = 0.89) and in years with later onset (r = 0.59, or 0.54 without 2015; Figure 5). The correlation in the same year exceeded those at all other offsets of up to six years, and none of the 23 possible displacements of one series against the other gave a value as high. An offset of one year gave r = -0.50, for which no explanation was found. With 24 years of data the check is supportive but not strong.

![Figure 5](../figures/fig5_vegetation_check.png)

Figure 5. Departures of onset and green-up from their local means, averaged over the 50 areas. Each point is one year, 2003 to 2026.

### 3.6 Predictability of late years

Onset was about 16 days later for each degree of latitude. A regression on latitude alone had a mean absolute error of 11.3 days in 2011 to 2026, slightly below that of the local mean (Table 3). The six additional predictors brought no improvement in any of the three regressions. When each year from 1982 to 2026 was predicted in turn from all the others, the seven-predictor model again performed no better than the local mean (difference 0.1 days, 95% interval -0.3 to 0.5).

Table 3. Errors in predicted onset, 2011 to 2026. Intervals were obtained by resampling years.

| Model | MAE (days) | RMSE (days) | MAE relative to local mean (95% interval) |
|---|---|---|---|
| Regional mean | 16.3 | 19.4 | 4.7 (3.2 to 6.1) |
| Local mean | 11.6 | 15.4 | reference |
| Latitude | 11.3 | 15.2 | -0.3 (-0.50 to -0.04) |
| Seven predictors, least squares | 11.7 | 15.3 | 0.0 (-0.6 to 0.7) |
| Seven predictors, ridge | 11.7 | 15.4 | 0.1 (-0.5 to 0.7) |
| Seven predictors, LASSO | 11.7 | 15.3 | 0.1 (-0.5 to 0.7) |

None of the classifiers could be shown to separate late years from the rest. The area under the receiver operating characteristic curve lay between 0.49 for logistic regression and 0.57 for random forest, and every 95% interval included 0.5.

### 3.7 Rainfall zones

Two zones were identified (Figure 6). Rainfall peaks on 11-20 September in the southern zone and 21-31 August in the northern zone. The southern zone contains all of Savannah and most of Northern Region, together with Wa Municipal and Wa West. Gushegu and Karaga, although in Northern Region, belong to the northern zone. Hierarchical clustering gave a similar division (adjusted Rand index 0.77), as did resampling of years (median 0.84). The silhouette score was nearly the same for two groups (0.42) and three (0.41), which suggests a gradual change rather than a sharp boundary.

![Figure 6](../figures/fig6_rainfall_zones.png)

Figure 6. (a) Zones obtained by k-means. (b) Mean rainfall in each ten-day period by zone, 1981 to 2025.

### 3.8 Sensitivity

Table 4 summarises how D80 and the main findings respond to other choices. The largest effect came from the definition of onset. Under the daily rule applied to MERRA-2, D80 was 26 days later on average than under the ten-day rule applied to the same product. Most of that difference, 23 days, came from the requirement for 20 mm in three days and not from the dry-spell test. Searching from 1 February gave the same difference. The ranking of areas was broadly preserved (r = 0.77).

Table 4. Sensitivity of the results.

| Change | Result |
|---|---|
| Wet-period threshold of 20 or 30 mm | D80 6 days earlier or 8 days later on average |
| Following rainfall of 30 or 40 mm | 2 or 4 days later |
| Rainfall reduced or raised by 10% | 5 days later or 2 days earlier |
| Search from 1 February or 1 April | No change, or 1 day later |
| Years 1991 to 2026 only | 1 day earlier |
| Probability of 90% in place of 80% | 7 days later |
| Daily rule, MERRA-2, searched from 1 March or 1 February | 26 days later than the ten-day rule |
| Other held-out periods, five blocks | D80 held in 79 to 96% of area-years, mean 87% |
| Dry threshold of 5, 15 or 20 mm | Share at D50 and D80: 4 and 1%, 32 and 17%, 53 and 35% |
| Size of area, after allowing for latitude | No clear relation with D80 (r = -0.22, p = 0.13) |

## 4. Discussion

The dates describe a steady northward progression of about seven weeks between the southern edge of the study area and Bawku. Their performance in later years was better than the 80% they were designed for. Part of the excess follows from the ten-day step, because D80 is set at the first period that reaches 80% and usually passes it: in the training years the dates held in 88% of cases. The remaining margin is within the range produced by resampling years.

The agreement with gauge means is closer than expected from Atiah et al. (2021), who found that CHIRPS reproduced onset in individual years only moderately at northern gauges, with correlations between 0.4 and 0.6 at Tamale and Wa and below 0.22 at Bole and Babile. They also found that CHIRPS usually placed onset too early, with biases from -15 to 6 days. The results are compatible. Averages over decades can be accurate where single years are not, four of the five differences in Table 2 are also negative, and the largest is again at Bole. D80 depends on the spread of onset between years as well as on its average, and that spread has not been verified against gauges here.

No shift in onset was found, but published results for single stations disagree with one another. Gbangou et al. (2019) found significantly earlier onset at Tamale, Wa and Yendi in gauge records, which Atiah et al. (2021) put at 3 to 5 days per decade for Tamale and Wa from 1986 to 2010. Atiah et al. (2021) themselves reported onset about 8 days earlier at Tamale and 8 days later at Wa in CHIRPS from 1981 to 2016. Trend lines published by the Ghana Meteorological Agency (2025) for 1961 to 2025 are almost flat at Navrongo and Wa and rise by about 1.9 days per decade at Tamale, without a test of significance. The present method gave -0.1 days per decade at Tamale from 1986 to 2010 (95% interval -6.7 to 6.5) and, from 1981 to 2016, 1.4 days per decade at Tamale (-3.4 to 6.2) and 2.7 at Wa (-2.5 to 7.9). These intervals are wide enough to contain most of the published values. The definitions also differ, since Gbangou et al. (2019) used a share of seasonal rainfall and a short-period rainfall threshold. The evidence here therefore shows no consistent shift across the north. It does not exclude a change at a single station.

The failure to anticipate late years agrees with work on forecasting. Vellinga et al. (2013) found that the mean of seasonal forecasts started around 1 May explained about 4% of the variance in regional onset, although forecasts of early and late categories did better. The skill came mainly from June temperatures in the tropical Atlantic, which are not known in February. At Tamale, Gbangou et al. (2019) found some skill in identifying late years from forecasts started on 1 April, and less from those started in March or February. Thompson et al. (2024) concluded that sub-seasonal forecasts for Accra were useful for confirming onset once it had occurred but could not predict it in advance. A long-run date may therefore be of most use before the season, with forecasts and observation taking over as it approaches.

The choice of rule matters more than any other decision in the analysis. The 26-day difference between the two rules is similar in size to the local delays reported by Fitzpatrick et al. (2015), although it arises mainly from the wet threshold and theirs from the dry-spell test. It should not be read as an error in either rule. MERRA-2 represents rainfall on a grid of about 0.5° by 0.625° (Gelaro et al., 2017), which smooths the intense local storms that a threshold of 20 mm in three days is meant to detect, so station data would be needed to measure the true difference. In practice, D80 marks the period by which sustained rain has usually begun. It does not guarantee the absence of a dry spell.

Several limitations remain. The rainfall values are averages over whole areas and will miss dry spells on individual farms. CHIRPS rests on fewer gauges in recent years than in the 1980s. No resulting drift was detected against MERRA-2, but that product also depends on observations, so the comparison cannot settle the question. Yields, soils and crop varieties were not considered. Kumi et al. (2023) associate earlier onset with higher yields for most crops, so waiting for D80 may carry a cost that was not measured. Daily gauge records in the public GHCN-Daily archive (Menne et al., 2012) were examined for 18 Ghanaian stations. The most complete March to July season since 1981 had values on only 76% of days, which was insufficient to verify individual years. Records held by the Ghana Meteorological Agency would allow that test. The results apply to the north only, as the rule was not assessed for the two-season regime of the south.

## 5. Conclusions

The period by which the rains have begun in four years out of five can be estimated for each district of northern Ghana from ten-day satellite rainfall. The dates run from early April to late May, held in 90% of cases in years not used to derive them, and agree with published gauge means to within a few days on average. Sowing at these dates was followed by fewer dry spells than sowing at the median onset. Onset has not shifted detectably since 1981, and late years could not be recognised by the end of February with the predictors examined. The dates are specific to the rule used, and a stricter rule gives later ones. Verification against complete daily station records is the most important next step.

## Data and code availability

All input data are public. Rainfall, vegetation and boundary files were obtained from the Humanitarian Data Exchange ([rainfall](https://data.humdata.org/dataset/gha-rainfall-subnational), [vegetation](https://data.humdata.org/dataset/gha-ndvi-subnational), [boundaries](https://data.humdata.org/dataset/cod-ab-gha)). Daily rainfall came from [NASA POWER](https://power.larc.nasa.gov/), and ocean indices from the [NOAA Climate Prediction Center](https://www.cpc.ncep.noaa.gov/data/indices/oni.ascii.txt) and the [NOAA Physical Sciences Laboratory](https://psl.noaa.gov/data/correlation/tna.data). All were accessed on 22 December 2026. Code, results and an interactive map are available at [github.com/oseiwusuandrew/northern-ghana-rainfall-onset](https://github.com/oseiwusuandrew/northern-ghana-rainfall-onset).

## Acknowledgements

The author acknowledges the Climate Hazards Center at the University of California, Santa Barbara, the World Food Programme, NASA, NOAA and OCHA for making their data freely available.

## References

Amekudzi, L. K., Yamba, E. I., Preko, K., Asare, E. O., Aryee, J., Baidu, M., & Codjoe, S. N. A. (2015). Variabilities in rainfall onset, cessation and length of rainy season for the various agro-ecological zones of Ghana. *Climate*, 3(2), 416-434. [https://doi.org/10.3390/cli3020416](https://doi.org/10.3390/cli3020416)

Atiah, W. A., Muthoni, F. K., Kotu, B., Kizito, F., & Amekudzi, L. K. (2021). Trends of rainfall onset, cessation, and length of growing season in northern Ghana: Comparing the rain gauge, satellite, and farmer's perceptions. *Atmosphere*, 12(12), 1674. [https://doi.org/10.3390/atmos12121674](https://doi.org/10.3390/atmos12121674)

Eilers, P. H. C. (2003). A perfect smoother. *Analytical Chemistry*, 75(14), 3631-3636. [https://doi.org/10.1021/ac034173t](https://doi.org/10.1021/ac034173t)

Fitzpatrick, R. G. J., Bain, C. L., Knippertz, P., Marsham, J. H., & Parker, D. J. (2015). The West African monsoon onset: A concise comparison of definitions. *Journal of Climate*, 28(22), 8673-8694. [https://doi.org/10.1175/JCLI-D-15-0265.1](https://doi.org/10.1175/JCLI-D-15-0265.1)

Funk, C., Peterson, P., Landsfeld, M., Pedreros, D., Verdin, J., Shukla, S., Husak, G., Rowland, J., Harrison, L., Hoell, A., & Michaelsen, J. (2015). The climate hazards infrared precipitation with stations: A new environmental record for monitoring extremes. *Scientific Data*, 2, 150066. [https://doi.org/10.1038/sdata.2015.66](https://doi.org/10.1038/sdata.2015.66)

Gbangou, T., Ludwig, F., van Slobbe, E., Hoang, L., & Kranjac-Berisavljevic, G. (2019). Seasonal variability and predictability of agro-meteorological indices: Tailoring onset of rainy season estimation to meet farmers' needs in Ghana. *Climate Services*, 14, 19-30. [https://doi.org/10.1016/j.cliser.2019.04.002](https://doi.org/10.1016/j.cliser.2019.04.002)

Gelaro, R., McCarty, W., Suárez, M. J., Todling, R., Molod, A., Takacs, L., et al. (2017). The Modern-Era Retrospective Analysis for Research and Applications, version 2 (MERRA-2). *Journal of Climate*, 30(14), 5419-5454. [https://doi.org/10.1175/JCLI-D-16-0758.1](https://doi.org/10.1175/JCLI-D-16-0758.1)

Ghana Meteorological Agency. (2025). *State of the climate report: Ghana 2025*. [https://www.meteo.gov.gh/documents/12579/State_of_the_climate_Report_2025.pdf](https://www.meteo.gov.gh/documents/12579/State_of_the_climate_Report_2025.pdf)

Husak, G. J., Funk, C. C., Michaelsen, J., Magadzire, T., & Goldsberry, K. P. (2013). Developing seasonal rainfall scenarios for food security early warning. *Theoretical and Applied Climatology*, 114, 291-302. [https://doi.org/10.1007/s00704-013-0838-8](https://doi.org/10.1007/s00704-013-0838-8)

Kumi, N., Adeliyi, T. E., Asante, V. A., Abiodun, B. J., & Lamptey, B. L. (2023). Impact of rainfall onset date on crops yield in Ghana. *Frontiers in Sustainable Food Systems*, 7, 1176385. [https://doi.org/10.3389/fsufs.2023.1176385](https://doi.org/10.3389/fsufs.2023.1176385)

Menne, M. J., Durre, I., Vose, R. S., Gleason, B. E., & Houston, T. G. (2012). An overview of the Global Historical Climatology Network-Daily database. *Journal of Atmospheric and Oceanic Technology*, 29(7), 897-910. [https://doi.org/10.1175/JTECH-D-11-00103.1](https://doi.org/10.1175/JTECH-D-11-00103.1)

Pedregosa, F., Varoquaux, G., Gramfort, A., Michel, V., Thirion, B., Grisel, O., et al. (2011). Scikit-learn: Machine learning in Python. *Journal of Machine Learning Research*, 12, 2825-2830. [https://jmlr.org/papers/v12/pedregosa11a.html](https://jmlr.org/papers/v12/pedregosa11a.html)

Rayner, N. A., Parker, D. E., Horton, E. B., Folland, C. K., Alexander, L. V., Rowell, D. P., Kent, E. C., & Kaplan, A. (2003). Global analyses of sea surface temperature, sea ice, and night marine air temperature since the late nineteenth century. *Journal of Geophysical Research: Atmospheres*, 108(D14), 4407. [https://doi.org/10.1029/2002JD002670](https://doi.org/10.1029/2002JD002670)

Roberts, D. R., Bahn, V., Ciuti, S., Boyce, M. S., Elith, J., Guillera-Arroita, G., et al. (2017). Cross-validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure. *Ecography*, 40(8), 913-929. [https://doi.org/10.1111/ecog.02881](https://doi.org/10.1111/ecog.02881)

Rousseeuw, P. J. (1987). Silhouettes: A graphical aid to the interpretation and validation of cluster analysis. *Journal of Computational and Applied Mathematics*, 20, 53-65. [https://doi.org/10.1016/0377-0427(87)90125-7](https://doi.org/10.1016/0377-0427%2887%2990125-7)

Senay, G. B. (2004). *Crop Water Requirement Satisfaction Index (WRSI): Model description*. United States Geological Survey. [https://iridl.ldeo.columbia.edu/documentation/usgs/adds/wrsi/WRSI_readme.pdf](https://iridl.ldeo.columbia.edu/documentation/usgs/adds/wrsi/WRSI_readme.pdf)

Thompson, E. M., Wainwright, C. M., Hirons, L. C., & Woolnough, S. J. (2024). Practical application of real-time sub-seasonal monsoon onset forecasting and monitoring for decision-making. *Frontiers in Climate*, 6, 1441647. [https://doi.org/10.3389/fclim.2024.1441647](https://doi.org/10.3389/fclim.2024.1441647)

Vellinga, M., Arribas, A., & Graham, R. (2013). Seasonal forecasts for regional onset of the West African monsoon. *Climate Dynamics*, 40, 3047-3070. [https://doi.org/10.1007/s00382-012-1520-z](https://doi.org/10.1007/s00382-012-1520-z)

Virtanen, P., Gommers, R., Oliphant, T. E., Haberland, M., Reddy, T., Cournapeau, D., et al. (2020). SciPy 1.0: Fundamental algorithms for scientific computing in Python. *Nature Methods*, 17, 261-272. [https://doi.org/10.1038/s41592-019-0686-2](https://doi.org/10.1038/s41592-019-0686-2)

## Appendix A. Onset dates by area, 1981 to 2026

Intervals for D80 were obtained by resampling years. Names in brackets are newer districts that share the rainfall record of the area.

| Region | Area | D50 | D80 | D80, 95% interval | Latest onset |
|---|---|---|---|---|---|
| Upper West | Daffiama Bussie Issa | 21-30 Apr | 1-10 May | 1-10 May | 1-10 Jun |
| Upper West | Jirapa | 1-10 May | 1-10 May | 1-10 May | 1-10 Jun |
| Upper West | Lambussie-Karni | 1-10 May | 11-20 May | 1-10 May to 11-20 May | 1-10 Jun |
| Upper West | Lawra | 1-10 May | 1-10 May | 1-10 May to 11-20 May | 1-10 Jun |
| Upper West | Nadowli-Kaleo | 11-20 Apr | 1-10 May | 1-10 May | 1-10 Jun |
| Upper West | Nandom | 1-10 May | 11-20 May | 1-10 May to 11-20 May | 1-10 Jun |
| Upper West | Sissala East | 21-30 Apr | 1-10 May | 1-10 May | 21-31 May |
| Upper West | Sissala West | 1-10 May | 1-10 May | 1-10 May to 11-20 May | 1-10 Jun |
| Upper West | Wa East | 11-20 Apr | 1-10 May | 21-30 Apr to 1-10 May | 21-31 May |
| Upper West | Wa Municipal | 11-20 Apr | 1-10 May | 21-30 Apr to 1-10 May | 21-31 May |
| Upper West | Wa West | 11-20 Apr | 1-10 May | 21-30 Apr to 1-10 May | 21-31 May |
| Upper East | Bawku Municipal | 1-10 May | 21-31 May | 11-20 May to 1-10 Jun | 21-30 Jun |
| Upper East | Bawku West | 1-10 May | 1-10 May | 1-10 May to 21-31 May | 1-10 Jun |
| Upper East | Binduri | 1-10 May | 11-20 May | 1-10 May to 21-31 May | 1-10 Jun |
| Upper East | Bolgatanga Municipal (with Bolgatanga East) | 1-10 May | 1-10 May | 1-10 May to 21-31 May | 1-10 Jun |
| Upper East | Bongo | 1-10 May | 11-20 May | 1-10 May to 21-31 May | 1-10 Jun |
| Upper East | Builsa North | 1-10 May | 1-10 May | 1-10 May to 11-20 May | 1-10 Jun |
| Upper East | Builsa South | 21-30 Apr | 1-10 May | 1-10 May | 1-10 Jun |
| Upper East | Garu (with Tempane) | 1-10 May | 1-10 May | 1-10 May to 21-31 May | 1-10 Jun |
| Upper East | Kasena Nankana East | 1-10 May | 11-20 May | 1-10 May to 21-31 May | 1-10 Jun |
| Upper East | Kasena Nankana West | 1-10 May | 11-20 May | 1-10 May to 11-20 May | 1-10 Jun |
| Upper East | Nabdam | 1-10 May | 1-10 May | 1-10 May to 11-20 May | 1-10 Jun |
| Upper East | Pusiga | 1-10 May | 21-31 May | 1-10 May to 1-10 Jun | 21-30 Jun |
| Upper East | Talensi | 1-10 May | 1-10 May | 1-10 May to 11-20 May | 21-31 May |
| North East | Bunkpurugu Nakpanduri (with Yunyoo-Nasuan) | 21-30 Apr | 1-10 May | 21-30 Apr to 1-10 May | 1-10 Jun |
| North East | Chereponi | 21-30 Apr | 1-10 May | 21-30 Apr to 1-10 May | 11-20 Jun |
| North East | East Mamprusi | 21-30 Apr | 1-10 May | 1-10 May | 21-31 May |
| North East | Mamprugu Moagduri | 21-30 Apr | 1-10 May | 1-10 May to 11-20 May | 1-10 Jun |
| North East | West Mamprusi Municipal | 21-30 Apr | 1-10 May | 1-10 May | 11-20 Jun |
| Northern | Gushegu | 21-30 Apr | 1-10 May | 21-30 Apr to 1-10 May | 21-31 May |
| Northern | Karaga | 21-30 Apr | 1-10 May | 21-30 Apr to 1-10 May | 11-20 Jun |
| Northern | Kpandai | 21-31 Mar | 1-10 Apr | 1-10 Apr to 11-20 Apr | 21-30 Apr |
| Northern | Kumbungu | 11-20 Apr | 21-30 Apr | 11-20 Apr to 1-10 May | 11-20 Jun |
| Northern | Mion | 1-10 Apr | 21-30 Apr | 11-20 Apr to 21-30 Apr | 11-20 May |
| Northern | Nanumba North | 1-10 Apr | 11-20 Apr | 1-10 Apr to 11-20 Apr | 21-31 May |
| Northern | Nanumba South | 1-10 Apr | 11-20 Apr | 1-10 Apr to 11-20 Apr | 21-31 May |
| Northern | Saboba | 21-30 Apr | 1-10 May | 21-30 Apr to 1-10 May | 21-31 May |
| Northern | Sagnerigu | 1-10 Apr | 21-30 Apr | 11-20 Apr to 21-30 Apr | 1-10 Jun |
| Northern | Savelugu (with Nanton) | 11-20 Apr | 21-30 Apr | 21-30 Apr to 1-10 May | 11-20 Jun |
| Northern | Tamale Metropolitan | 1-10 Apr | 21-30 Apr | 11-20 Apr to 21-30 Apr | 11-20 May |
| Northern | Tatale Sanguli | 1-10 Apr | 11-20 Apr | 11-20 Apr to 21-30 Apr | 21-31 May |
| Northern | Tolon | 1-10 Apr | 21-30 Apr | 11-20 Apr to 1-10 May | 11-20 Jun |
| Northern | Yendi Municipal | 1-10 Apr | 21-30 Apr | 21-30 Apr | 21-31 May |
| Northern | Zabzugu | 1-10 Apr | 11-20 Apr | 11-20 Apr to 21-30 Apr | 21-31 May |
| Savannah | Bole | 21-31 Mar | 1-10 Apr | 1-10 Apr | 11-20 May |
| Savannah | Central Gonja | 1-10 Apr | 11-20 Apr | 1-10 Apr to 21-30 Apr | 11-20 May |
| Savannah | North East Gonja (with East Gonja Municipal) | 21-31 Mar | 1-10 Apr | 1-10 Apr to 11-20 Apr | 21-30 Apr |
| Savannah | North Gonja | 11-20 Apr | 21-30 Apr | 11-20 Apr to 1-10 May | 11-20 Jun |
| Savannah | Sawla-Tuna-Kalba | 1-10 Apr | 21-30 Apr | 11-20 Apr to 1-10 May | 11-20 May |
| Savannah | West Gonja | 1-10 Apr | 11-20 Apr | 11-20 Apr to 21-30 Apr | 11-20 May |
