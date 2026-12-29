# Algeria banking crisis

`algeria-banking-crisis-1990` · financial_market · started 1990 · confidence low

A systemic banking crisis in the IMF database of Laeven and Valencia. Not researched beyond that table.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $31.6B | $63.3B | $94.9B |
| Loss to society | $31.6B | $63.3B | $94.9B |
| Loss to those harmed, lives and injuries priced | $31.6B | $63.3B | $94.9B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Output below trend over four years: output_loss | 31,647.9 | 63,295.8 | 94,943.6 | 1 | adjusted |

### 1. Output below trend over four years

Laeven and Valencia output loss for Algeria, converted with World Bank GDP. Low is half the central figure (allows for an inflated pre-crisis trend and for causes other than the crisis); high is 1.5 times it (allows for losses lasting beyond three years). Both factors are our judgement.

| | Formula | Gives | Stored, USD of 1990 |
|---|---|---|---|
| low | `loss_pct / 100 * gdp * low_factor` | 12,844,041,059 | 12,844,041,059 |
| central | `loss_pct / 100 * gdp` | 25,688,082,118 | 25,688,082,118 |
| high | `loss_pct / 100 * gdp * high_factor` | 38,532,123,177 | 38,532,123,177 |

To 2025 US dollars: multiply by 2.4640 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `loss_pct` | 41.4 | percent of one year's trend GDP | [Laeven and Valencia 2026, Systemic Banking Crises Database 1970 to 2025, IMF Working Paper 26/94, table A1](https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf) “Algeria 1990 1994 41.4” Gap between actual and trend real GDP, added up over 1990 to 1993. The trend is a smoothed line through the 20 years before. |
| `gdp` | 62,048,507,531 | USD, 1990 | [World Bank, GDP in current US dollars (NY.GDP.MKTP.CD), data of 16 December 2026](https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD?format=json&per_page=20000&date=1970:2025) Algeria, 1990, at market exchange rates. |
| `low_factor` | 0.5 | share of the central amount | **Our judgement.** Allows for a trend that was too high because the years before were a boom, and for causes other than the crisis. No calculation behind the half. |
| `high_factor` | 1.5 | times the central amount | **Our judgement.** Allows for losses that go on after the third year. No calculation behind the factor. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Output below trend over four years | The whole gap below the trend counts as the loss. | Nobody has split the gap between the banks and other causes. The authors say that it is not caused by the banking crisis alone. The low case takes half. | Count half. | −$31.6B |
| Output below trend over four years | The gap is added up over four years and then stops. | This is how the database defines it. | Count later years too, if output never went back to its old path. The high case stands for this. | +$31.6B |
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
| [Laeven and Valencia, IMF Working Paper 26/94 (output loss, Algeria 1990)](https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf) | gdp_output | USD 25,688,082,118 (1990) | output loss of 41.4% of GDP, converted to dollars by us. Laeven and Valencia measure the cumulative gap between actual and trend real GDP over the crisis year and the next three years, as a percent of one year's trend GDP; the trend is a smoothed line through the 20 years before the crisis. The dollar figure is our conversion: percent times World Bank GDP in current dollars for the start year. The authors say these are losses around crisis episodes and are not all caused by the banking crisis. If the pre-crisis years were a boom, the trend is too high and the loss is overstated; if output never returns to the old path, stopping after three years understates it. |
