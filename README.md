# SDG 6: How far is the village behind the town on water?

An interactive dashboard on basic drinking water in villages and towns. Part of a series with one project for each Sustainable Development Goal.

**Finding.** In Sub-Saharan Africa, 53 of every 100 people in villages have basic drinking water, against 87 of every 100 in towns. The gap has closed by only 13 points since 2000.

![Two charts. Left: village and town lines for Sub-Saharan Africa and Kenya since 2000, with villages far below. Right: the ten countries with the widest gaps in 2024.](results/water_gap.png)

## Open the dashboard

Download the project and open `dashboard/index.html` in a browser. It needs no server and no internet connection. You can:

- guess how many rural Kenyans have basic water, then check
- compare village and town in any country since 2000
- see where the gap has narrowed or widened
- see the ten widest gaps

## Problem

SDG 6 promises clean water for everyone. National averages hide who is left out, so this project compares villages with towns.

## Key findings

- Worldwide, 85 of every 100 rural people had basic drinking water in 2024, against 96 in towns.
- In Sub-Saharan Africa the gap narrowed from 46.4 points in 2000 to 33.6 in 2024.
- In Kenya, 56 of every 100 rural people had basic water, against 89 in towns.
- The gap narrowed in 122 of 160 countries. In Burkina Faso it grew from 28 to 47 points, the widest of all.

## Data and ethics

| Series | Code | Original source |
|---|---|---|
| Rural people using at least basic drinking water, % | `SH.H2O.BASW.RU.ZS` | WHO/UNICEF Joint Monitoring Programme |
| Urban people using at least basic drinking water, % | `SH.H2O.BASW.UR.ZS` | WHO/UNICEF Joint Monitoring Programme |

Licence: CC BY 4.0, as stated in the World Bank's record for each series. Download date, web address and checksum for each file are in [`data/sources.json`](data/sources.json).

The data are national and regional figures, with no personal information. Limits to keep in mind:

- Basic drinking water means water from an improved source, such as a piped supply or a protected well, with a round trip of no more than 30 minutes to collect it.
- Basic does not mean safe. The water may still be unclean or run dry on some days.
- The figures are estimates: lines fitted through household surveys and censuses. Year-to-year changes are smoother than real life.
- Each country decides what counts as a town.
- As towns grow, some villages become part of them, which can change both figures.
- There is no forecast here. The yearly figures already come from a fitted line, so testing a forecast on them would prove little.

## Methods

1. **Gap.** The urban figure minus the rural figure, in percentage points.
2. **Change.** The 2024 gap against the 2000 gap, for countries with both figures in both years.
3. **No forecast.** The yearly figures already come from a fitted line.

## Reproduce it

Python 3.13.

```
pip install -r requirements.txt
python src/build.py
python src/check.py
```

`build.py` rebuilds every table and the dashboard data from the files in `data/raw`. `check.py` recalculates the published figures with separate code and confirms they match. To refresh the data, run `python src/download_data.py` first; newer files will change the results. [`notebooks/main.ipynb`](notebooks/main.ipynb) walks through the analysis.

## Future improvements

- Add safely managed water, which also covers quality and supply.
- Add county-level figures for Kenya from its household surveys.

Author: Clarence Karanja
