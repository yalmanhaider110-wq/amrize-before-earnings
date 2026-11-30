# Underwriting notes

## The Q4 earnings bridge

The prior-year quarter captures winter seasonality. The model calculates sales changes for cement and aggregates as the volume change times last year's price plus the price change times current volume. This convention allocates their interaction to price. It preserves the full revenue change.

The residual equals reported Materials sales less both tons-times-price proxies. It includes other construction materials, trading, freight, interproduct eliminations and rounding effects. It is a reconciliation item, not a disclosed segment. Reported cement statistics exclude trading, and aggregate pricing excludes freight. Grow the residual separately to allow for acquisitions and surcharges. The forecast only measures their combined effect.

| Q4 assumption | Bear | Base | Bull | Rationale |
|---|---:|---:|---:|---|
| Cement volume overlay, percentage points on prior-year tons | −6 | 0 | +5 | Roughly brackets the observed Q3 benchmark miss and an upside weather reversal. |
| Cement price growth, reported USD | 0% | 1.5% | 3% | Q3 reported growth was 1.7%. |
| Aggregate volume growth | −2.5% | 1% | 3.5% | Modest recovery from a 0.2% Q3 decline. |
| Aggregate price growth, reported USD | 3.5% | 5.5% | 7% | Allows some moderation from 6.6% in Q3. |
| Residual sales growth | 1% | 4.5% | 7.5% | Judgments on acquired operations, mix and freight recovery. |
| Incremental cost headwind | $35m | $18m | $8m | Net expense beyond costs captured by the contribution rates. |
| Envelope sales growth / margin | −6% / 14.5% | −2% / 16.5% | +2.5% / 19% | Seasonal roofing destocking; Q3 margin was 19.6%. |

Assumed EBITDA capture is 40% on cement volume, 75% on cement price, 35% on aggregate volume, 80% on aggregate price and 20% on residual sales. Price increases carry less incremental production cost. Volume carries operating and distribution costs. The separate headwind represents incremental inflation on the prior-year base, net of recoveries already in the bridge. The disclosures do not isolate product contribution margins. The model lets readers change them directly.

## From operating earnings to equity

Start from nine-month results plus the Q4 build. Deduct full-year corporate costs of $200m, consistent with management's guidance. For 2027–31, grow Materials sales by 3.5% annually and Envelope by 2.5%. Move their adjusted EBITDA margins in equal annual steps from FY26 estimates to 30.5% and 20.0%. Corporate costs grow 2.5%. The Materials endpoint allows recovery toward FY24's 30.6%. The Envelope endpoint assumes partial normalization toward FY25's originally reported 22.2%.

Charge a recurring cash normalization equal to 0.5% of sales against adjusted EBITDA before tax. The $61m of trailing acquisition and integration adjustments illustrates the scale. Actual adjustment categories and cash timing vary. Depreciation is 8% of sales, planned capital spending 7.5%, and taxes 24%. These assumptions broadly track trailing depreciation and 2026 guidance. Working capital consumes 10% of incremental sales during the explicit forecast. The November 27–December 31 stub uses 34/365 of annual normalized FCFF, zero incremental working capital and a year-end discount convention. That simplification smooths seasonal cash generation.

Terminal cash flow equals next year's NOPAT times (1 − perpetual growth / terminal return on invested capital). This resets terminal reinvestment to support growth. Base assumptions are 8.5% WACC, 2.5% perpetual growth and 12% terminal ROIC. WACC is an underwriting hurdle; the grid tests 7.5%–9.5%. It is not a directly observed cost of capital. Enterprise value sums discounted stub, five annual cash flows and terminal value. Subtract reported net debt and divide by outstanding ordinary shares. No separate mark is assigned to pension deficits, minority interests, or non-operating investments; net debt and share dates differ from the price date. A $100m equity bridge adjustment changes fair value by roughly $0.19 per share.

The reverse DCF solves the 2031 Materials margin at the market price. The intervening margin path moves with the endpoint. The 2031 margin also anchors terminal profitability. Every other assumption remains fixed. Scenario share values isolate the Q4 cases under this common long-run underwriting; the WACC/growth grid measures a separate source of uncertainty.

## What the close implies

The 10-year U.S. Treasury yielded 4.94% on November 27. Using a 1.0 levered beta and a 4.50% equity risk premium gives a 9.44% cost of equity. Adding a 1.25% credit spread over Treasuries gives 6.19% pretax debt cost, or 4.70% after the modeled 24% tax rate. Beta, premium and spread are illustrative analyst assumptions. This is a cross-check on the selected hurdle, not an independent estimate of Amrize’s traded credit spread or statistical beta. [U.S. Treasury, November daily par yields](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?field_tdr_date_value_month=202611&type=daily_treasury_yield_curve)

| Capitalization at the November 27 price | USD millions | Use |
|---|---:|---|
| Ordinary equity | 23,558 | $44.25 × 532.391396m shares |
| Gross financial debt, September 30 | 5,848 | Book-value proxy for debt weight |
| Cash, September 30 | 299 | Deducted when calculating enterprise value |
| Enterprise value | 29,107 | Equity plus net debt |

Those inputs give equity an 80.1% weight and debt a 19.9% weight. The resulting WACC rounds to 8.50%. Reducing it by about 98 basis points to 7.52% makes the base cash flows worth the closing price. At an 8.0% rate the required FY31 Materials margin falls to 33.0%. The market can price several combinations of cash flows and required returns. [Reproducible calculations](../outputs/market_checks.csv) · [Full implied-margin grid](../outputs/implied_margins.csv)
