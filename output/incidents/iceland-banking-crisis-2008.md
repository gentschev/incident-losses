# Icelandic bank collapse

`iceland-banking-crisis-2008` · financial_market · started 2008-10 · confidence medium

All three large Icelandic banks, whose debts were many times national output, failed within days.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $4.71B | $9.41B | $14.1B |
| Loss to society | $4.71B | $9.41B | $14.1B |
| Loss to those harmed, lives and injuries priced | $4.71B | $9.41B | $14.1B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Output below trend over four years: output_loss | 4,707.2 | 9,414.4 | 14,120.1 | 1 | adjusted |

### 1. Output below trend over four years

Laeven and Valencia output loss for Iceland, converted with World Bank GDP. Low is half the central figure (allows for an inflated pre-crisis trend and for causes other than the crisis); high is 1.5 times it (allows for losses lasting beyond three years). Both factors are our judgement.

| | Formula | Gives | Stored, USD of 2008 |
|---|---|---|---|
| low | `loss_pct / 100 * gdp * low_factor` | 3,147,766,435 | 3,148,000,000 |
| central | `loss_pct / 100 * gdp` | 6,295,532,869 | 6,296,000,000 |
| high | `loss_pct / 100 * gdp * high_factor` | 9,443,299,304 | 9,443,000,000 |

To 2025 US dollars: multiply by 1.4953 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `loss_pct` | 34.5 | percent of one year's trend GDP | [Laeven and Valencia 2026, Systemic Banking Crises Database 1970 to 2025, IMF Working Paper 26/94, table A1](https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf) “Iceland 2008 2012 34.5” Gap between actual and trend real GDP, added up over 2008 to 2011. The trend is a smoothed line through the 20 years before. |
| `gdp` | 18,247,921,360 | USD, 2008 | [World Bank, GDP in current US dollars (NY.GDP.MKTP.CD), data of 16 December 2026](https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD?format=json&per_page=20000&date=1970:2025) Iceland, 2008, at market exchange rates. |
| `low_factor` | 0.5 | share of the central amount | **Our judgement.** Allows for a trend that was too high because the years before were a boom, and for causes other than the crisis. No calculation behind the half. |
| `high_factor` | 1.5 | times the central amount | **Our judgement.** Allows for losses that go on after the third year. No calculation behind the factor. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Output below trend over four years | The whole gap below the trend counts as the loss. | Nobody has split the gap between the banks and other causes. The authors say that it is not caused by the banking crisis alone. The low case takes half. | Count half. | −$4.71B |
| Output below trend over four years | The gap is added up over four years and then stops. | This is how the database defines it. | Count later years too, if output never went back to its old path. The high case stands for this. | +$4.71B |
| Output below trend over four years | The percentage is of trend GDP and is applied to actual GDP of the first crisis year, in dollars at the market exchange rate. | The database gives no amounts in dollars. No reason on record for the first year and not the average of the four years. | Use the average GDP of the four years. | not worked out |
| the whole record | What foreign creditors of the three banks lost is left out. | No final recovery figure was read. The debt of the banks was about $61 billion. | Add their loss. It would be far larger than the output loss. | not worked out |

## Lives and injuries

Deaths: not known (low / central / high). Not assessed: no source read gives a count.

Serious injuries: not known (low / central / high). Not assessed.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Part of the global crisis but not counted in that record's components, so it can be added. Foreign creditors lost far more than Iceland's own output, and that loss is missing here because no final recovery figure was read.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Laeven and Valencia, IMF Working Paper 26/94 (output loss, Iceland 2008)](https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf) | gdp_output | USD 6,295,532,869 (2008) | output loss of 34.5% of GDP, converted to dollars by us. Laeven and Valencia measure the cumulative gap between actual and trend real GDP over the crisis year and the next three years, as a percent of one year's trend GDP; the trend is a smoothed line through the 20 years before the crisis. The dollar figure is our conversion: percent times World Bank GDP in current dollars for the start year. The authors say these are losses around crisis episodes and are not all caused by the banking crisis. If the pre-crisis years were a boom, the trend is too high and the loss is overstated; if output never returns to the old path, stopping after three years understates it. |
| [Laeven and Valencia, IMF Working Paper 26/94 (gross fiscal cost, Iceland 2008)](https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf) | other | USD 6,861,218,431 (2008) | gross fiscal cost of 37.6% of GDP, converted to dollars by us. Government support to banks, mostly a transfer from taxpayers to depositors and creditors, so it is not added to the output loss. |
| [IMF, Guide to Stress Testing, chapter 6](https://www.elibrary.imf.org/display/book/9781484368589/ch006.xml) | other | USD 61,000,000,000 (2008) | Total debt of the three banks. An exposure, not a loss: creditors recovered part of it. |
