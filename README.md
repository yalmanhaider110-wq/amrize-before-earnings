# Amrize Before Earnings

**NYSE · AMRZ  |  Q4 2026 earnings preview  |  November 29, 2026**  
Syed Yalman Haider Jaffri

**Underweight at $44.25.** A modest cement recovery can put Amrize near the top of its full-year EBITDA guidance. The share price already asks for considerably more. My base DCF is **$35.64 per share**, or **19.4% below** the November 27 close. At an 8.5% discount rate, matching the close takes a **35.6% FY31 Building Materials margin**, against 30.5% in my model.

[Read the two-page investment memo](research/Amrize-Q4-preview.pdf) · [Open the Excel model](model/Amrize.xlsx) · [View the forecast of record](research/forecast-of-record.csv)

![Required FY31 Building Materials margin at different discount rates](research/market-expectations.png)

**Where the call can be wrong.** Keeping base margins fixed, the stock price is justified at a **7.52% WACC**. Keeping the 8.5% hurdle fixed instead requires a **35.6% Materials margin**, about five percentage points above FY24’s 30.6%. At the close, the business trades at **9.58× forecast FY26 adjusted EBITDA**. The base DCF implies **8.07×**. Both multiples use the same earnings denominator. [Capital costs and valuation bridge](research/assumptions.md#what-the-close-implies)

## The earnings call

| Q4 operating metric | Q4 2025 reported | Bear | Base | Bull |
|---|---:|---:|---:|---:|
| Cement shipments, million tons | 5.7 | 5.45 | **5.79** | 6.08 |
| Cement selling price, USD/ton | 167.52 | 167.52 | **170.03** | 172.55 |
| Building Materials adjusted EBITDA, USD millions | 705 | 663 | **732** | 787 |

The base case puts FY26 group adjusted EBITDA at **$3.038bn**, inside management’s $2.95–3.05bn range. Of the $27m year-over-year increase in quarterly Materials earnings, only $6m comes from additional cement tons. Aggregate pricing contributes $19m, nearly enough to offset the modeled $18m cost headwind on its own. Ranges are operating scenarios.

![USGS regional and national growth compared with Amrize quarterly volume growth](research/volume.png)

August deliveries fell 24.1% year over year in northern Texas, the district used for Midlothian, while Oklahoma grew 16.0%. The nine-district median was +2.9%, identical to the national reading. August offers little evidence of a company-specific rebound. A Canadian construction indicator and a 50% discount on the blended signal translate to **1.63% growth in Q4 company tons**. Weather remains a plausible explanation for Q3. Plant locations and destination data cannot establish causality.

## How the signal performed

Retrospective reconstructions use original releases available by each cutoff. Million tons are shown to three decimals to make differences visible; Amrize reports actuals to one decimal.

| Target | Cutoff | Actual | Repeat prior year | US national | Regional + Canada |
|---|---|---:|---:|---:|---:|
| Q2 | July 31 | 6.300 | 6.000 | 6.210 | 6.302 |
| Q3 | September 30 | 6.800 | 7.100 | 7.121 | 7.153 |
| **Mean absolute error** | **2 quarters** | | **0.300** | **0.206** | **0.178** |
| Q4 forecast | November 29 | Pending | 5.700 | 5.865 | 5.793 |

The regional method missed the Q3 slowdown by 0.35m tons, more than either benchmark. Most of its two-quarter advantage came from Q2. The Q4 release is the first prospective test. Cutoffs differ in distance to earnings. [Signal construction and original vintages](research/sources.md)

**How much does the plant sample matter?** Rerunning the forecast nine times, each time dropping a different district, produces **5.72m–5.81m tons**. Dropping northern Texas raises the estimate to 5.81m despite its large local decline. The national and regional August observations coincide, so substituting the national figure inside the same Canada blend and shrinkage rule produces exactly the same Q4 forecast. The difference from the stand-alone national benchmark comes entirely from blending and shrinkage. [District-by-district results](outputs/district_checks.csv)

## What would change the view?

The bull operating case produces $787m of Q4 Materials EBITDA. Under the same long-run assumptions it lifts value to only **$36.32**. Sustained margin expansion matters more. A second path to the observed price is a lower required return: at 7.5% WACC and 2.5% perpetual growth the DCF reaches **$44.46**. Discounted terminal value is 71% of base enterprise value.

![Per-share valuation across discount rates and long-run growth](research/sensitivity.png)

I would revisit the operating thesis if volume falls below 5.45m tons or Materials EBITDA misses $663m. I would revisit the valuation if Amrize demonstrates a credible route to sustained mid-30s Materials margins, or if evidence supports a lower cost of capital. A single strong winter quarter would move the forecast more than the valuation. [Underwriting assumptions](research/assumptions.md)

## Reproduce the work

Python 3.10+ runs the model and checks with the standard library. The dated input snapshots are included. From the repository root:

```bash
python model.py
python -m unittest discover -s tests -v
```

The model writes [operating scenarios](outputs/scenarios.csv), [volume benchmarks](outputs/volume_benchmarks.csv), the [EBITDA bridge](outputs/earnings_bridge.csv), [annual DCF](outputs/dcf.csv), and [valuation grid](outputs/sensitivity.csv). To recreate the charts, install the optional dependencies in `requirements-charts.txt` and run `python charts.py`. In Excel, change the case number in **Inputs!F34** or edit a blue assumption. The workbook contains native formulas and opens independently of Python.

### After earnings

Keep the dated [forecast of record](research/forecast-of-record.csv) intact. Run `python score.py --help` for the three required actuals. The command emits a CSV with reported minus forecast, percentage error versus forecast, and whether the result fell inside the scenario range. Cite the earnings release alongside the scorecard. Q4 actuals are pending.
