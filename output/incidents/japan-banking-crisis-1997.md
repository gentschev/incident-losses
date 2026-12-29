# Japanese banking crisis

`japan-banking-crisis-1997` · financial_market · started 1997 · confidence low

Bad property loans from the 1980s boom led to the failure of Yamaichi Securities and several large banks in 1997-98 and a long stagnation.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $2.07T | $4.13T | $6.2T |
| Loss to society | $2.07T | $4.13T | $6.2T |
| Loss to those harmed, lives and injuries priced | $2.07T | $4.13T | $6.2T |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Output below trend over four years: output_loss | 2,066,737.4 | 4,133,472.8 | 6,200,210.2 | 1 | adjusted |

### 1. Output below trend over four years

Laeven and Valencia output loss for Japan, converted with World Bank GDP. Low is half the central figure (allows for an inflated pre-crisis trend and for causes other than the crisis); high is 1.5 times it (allows for losses lasting beyond three years). Both factors are our judgement.

| | Formula | Gives | Stored, USD of 1997 |
|---|---|---|---|
| low | `loss_pct / 100 * gdp * low_factor` | 1,030,450,678,522 | 1,030,451,000,000 |
| central | `loss_pct / 100 * gdp` | 2,060,901,357,044 | 2,060,901,000,000 |
| high | `loss_pct / 100 * gdp * high_factor` | 3,091,352,035,567 | 3,091,352,000,000 |

To 2025 US dollars: multiply by 2.0057 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `loss_pct` | 45 | percent of one year's trend GDP | [Laeven and Valencia 2026, Systemic Banking Crises Database 1970 to 2025, IMF Working Paper 26/94, table A1](https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf) “Japan 1997 2001 45.0” Gap between actual and trend real GDP, added up over 1997 to 2000. The trend is a smoothed line through the 20 years before. |
| `gdp` | 4,579,780,793,432 | USD, 1997 | [World Bank, GDP in current US dollars (NY.GDP.MKTP.CD), data of 16 December 2026](https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD?format=json&per_page=20000&date=1970:2025) Japan, 1997, at market exchange rates. |
| `low_factor` | 0.5 | share of the central amount | **Our judgement.** Allows for a trend that was too high because the years before were a boom, and for causes other than the crisis. No calculation behind the half. |
| `high_factor` | 1.5 | times the central amount | **Our judgement.** Allows for losses that go on after the third year. No calculation behind the factor. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Output below trend over four years | The whole gap below the trend counts as the loss. | Nobody has split the gap between the banks and other causes. The authors say that it is not caused by the banking crisis alone. The low case takes half. | Count half. | −$2.07T |
| Output below trend over four years | The gap is added up over four years and then stops. | This is how the database defines it. | Count later years too, if output never went back to its old path. The high case stands for this. | +$2.07T |
| Output below trend over four years | The percentage is of trend GDP and is applied to actual GDP of the first crisis year, in dollars at the market exchange rate. | The database gives no amounts in dollars. No reason on record for the first year and not the average of the four years. | Use the average GDP of the four years. | not worked out |
| Output below trend over four years | The figure of the database is kept as the central case. | How much of the slow growth of Japan was caused by the banks is disputed. The record calls the central figure an upper-middle estimate and is marked low confidence. | Count half, as in the low case. | not worked out |

## Lives and injuries

Deaths: not known (low / central / high). Not assessed: no source read gives a count.

Serious injuries: not known (low / central / high). Not assessed.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Second-largest single-country figure in the database. How much of Japan's slow growth was caused by the banks is disputed, so treat the central figure as an upper-middle estimate. Sweden, Finland and Norway in 1991 and other crises are separate records.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Laeven and Valencia, IMF Working Paper 26/94 (output loss, Japan 1997)](https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf) | gdp_output | USD 2,060,901,357,044 (1997) | output loss of 45.0% of GDP, converted to dollars by us. Laeven and Valencia measure the cumulative gap between actual and trend real GDP over the crisis year and the next three years, as a percent of one year's trend GDP; the trend is a smoothed line through the 20 years before the crisis. The dollar figure is our conversion: percent times World Bank GDP in current dollars for the start year. The authors say these are losses around crisis episodes and are not all caused by the banking crisis. If the pre-crisis years were a boom, the trend is too high and the loss is overstated; if output never returns to the old path, stopping after three years understates it. |
| [Laeven and Valencia, IMF Working Paper 26/94 (gross fiscal cost, Japan 1997)](https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf) | other | USD 393,861,148,235 (1997) | gross fiscal cost of 8.6% of GDP, converted to dollars by us. Government support to banks, mostly a transfer from taxpayers to depositors and creditors, so it is not added to the output loss. |
