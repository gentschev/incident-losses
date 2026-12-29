# Republic of Congo banking crisis

`republic-of-congo-banking-crisis-2017` · financial_market · started 2017 · confidence low

A systemic banking crisis in the IMF database of Laeven and Valencia. Not researched beyond that table.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $5.62B | $11.2B | $16.9B |
| Loss to society | $5.62B | $11.2B | $16.9B |
| Loss to those harmed, lives and injuries priced | $5.62B | $11.2B | $16.9B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Output below trend over four years: output_loss | 5,619.0 | 11,238.0 | 16,856.9 | 1 | adjusted |

### 1. Output below trend over four years

Laeven and Valencia output loss for Republic of Congo, converted with World Bank GDP. Low is half the central figure (allows for an inflated pre-crisis trend and for causes other than the crisis); high is 1.5 times it (allows for losses lasting beyond three years). Both factors are our judgement.

| | Formula | Gives | Stored, USD of 2017 |
|---|---|---|---|
| low | `loss_pct / 100 * gdp * low_factor` | 4,278,162,004 | 4,278,162,004 |
| central | `loss_pct / 100 * gdp` | 8,556,324,007 | 8,556,324,007 |
| high | `loss_pct / 100 * gdp * high_factor` | 12,834,486,011 | 12,834,486,011 |

To 2025 US dollars: multiply by 1.3134 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `loss_pct` | 72.3 | percent of one year's trend GDP | [Laeven and Valencia 2026, Systemic Banking Crises Database 1970 to 2025, IMF Working Paper 26/94, table A1](https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf) “Republic of Congo 2017 2020 72.3” Gap between actual and trend real GDP, added up over 2017 to 2020. The trend is a smoothed line through the 20 years before. |
| `gdp` | 11,834,473,039 | USD, 2017 | [World Bank, GDP in current US dollars (NY.GDP.MKTP.CD), data of 16 December 2026](https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD?format=json&per_page=20000&date=1970:2025) Congo, Rep., 2017, at market exchange rates. |
| `low_factor` | 0.5 | share of the central amount | **Our judgement.** Allows for a trend that was too high because the years before were a boom, and for causes other than the crisis. No calculation behind the half. |
| `high_factor` | 1.5 | times the central amount | **Our judgement.** Allows for losses that go on after the third year. No calculation behind the factor. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Output below trend over four years | The whole gap below the trend counts as the loss. | Nobody has split the gap between the banks and other causes. The authors say that it is not caused by the banking crisis alone. The low case takes half. | Count half. | −$5.62B |
| Output below trend over four years | The gap is added up over four years and then stops. | This is how the database defines it. | Count later years too, if output never went back to its old path. The high case stands for this. | +$5.62B |
| Output below trend over four years | The percentage is of trend GDP and is applied to actual GDP of the first crisis year, in dollars at the market exchange rate. | The database gives no amounts in dollars. No reason on record for the first year and not the average of the four years. | Use the average GDP of the four years. | not worked out |

## Lives and injuries

Deaths: not known (low / central / high). Not assessed: no source read gives a count.

Serious injuries: not known (low / central / high). Not assessed.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Output loss around the crisis, not all caused by it. For oil exporters and countries hit by war or a commodity slump much of it has other causes. Recorded so that counts at $10B and above are complete.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Laeven and Valencia, IMF Working Paper 26/94 (output loss, Republic of Congo 2017)](https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf) | gdp_output | USD 8,556,324,007 (2017) | output loss of 72.3% of GDP, converted to dollars by us. Laeven and Valencia measure the cumulative gap between actual and trend real GDP over the crisis year and the next three years, as a percent of one year's trend GDP; the trend is a smoothed line through the 20 years before the crisis. The dollar figure is our conversion: percent times World Bank GDP in current dollars for the start year. The authors say these are losses around crisis episodes and are not all caused by the banking crisis. If the pre-crisis years were a boom, the trend is too high and the loss is overstated; if output never returns to the old path, stopping after three years understates it. |
