# Argentine crisis and default

`argentina-crisis-2001` · financial_market · started 2001-11 · confidence low

Bank deposits were frozen, the government defaulted and the one-to-one peso peg to the dollar ended.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $173B | $347B | $520B |
| Loss to society | $173B | $347B | $520B |
| Loss to those harmed, lives and injuries priced | $173B | $347B | $520B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Output below trend over four years: output_loss | 173,432.5 | 346,866.9 | 520,299.4 | 1 | adjusted |

### 1. Output below trend over four years

Laeven and Valencia output loss for Argentina, converted with World Bank GDP. Low is half the central figure (allows for an inflated pre-crisis trend and for causes other than the crisis); high is 1.5 times it (allows for losses lasting beyond three years). Both factors are our judgement.

| | Formula | Gives | Stored, USD of 2001 |
|---|---|---|---|
| low | `loss_pct / 100 * gdp * low_factor` | 95,387,346,250 | 95,387,000,000 |
| central | `loss_pct / 100 * gdp` | 190,774,692,500 | 190,775,000,000 |
| high | `loss_pct / 100 * gdp * high_factor` | 286,162,038,750 | 286,162,000,000 |

To 2025 US dollars: multiply by 1.8182 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `loss_pct` | 71 | percent of one year's trend GDP | [Laeven and Valencia 2026, Systemic Banking Crises Database 1970 to 2025, IMF Working Paper 26/94, table A1](https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf) “Argentina 2001 2003 71.0” Gap between actual and trend real GDP, added up over 2001 to 2004. The trend is a smoothed line through the 20 years before. |
| `gdp` | 268,696,750,000 | USD, 2001 | [World Bank, GDP in current US dollars (NY.GDP.MKTP.CD), data of 16 December 2026](https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD?format=json&per_page=20000&date=1970:2025) Argentina, 2001, at market exchange rates. |
| `low_factor` | 0.5 | share of the central amount | **Our judgement.** Allows for a trend that was too high because the years before were a boom, and for causes other than the crisis. No calculation behind the half. |
| `high_factor` | 1.5 | times the central amount | **Our judgement.** Allows for losses that go on after the third year. No calculation behind the factor. |
| `gdp_2002` | 97,724,004,252 | USD, 2002 | [World Bank, GDP in current US dollars (NY.GDP.MKTP.CD), data of 16 December 2026](https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD?format=json&per_page=20000&date=1970:2025) Used only for the alternative. |
| `gdp_2003` | 127,586,973,492 | USD, 2003 | [World Bank, GDP in current US dollars (NY.GDP.MKTP.CD), data of 16 December 2026](https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD?format=json&per_page=20000&date=1970:2025) Used only for the alternative. |
| `gdp_2004` | 164,657,930,453 | USD, 2004 | [World Bank, GDP in current US dollars (NY.GDP.MKTP.CD), data of 16 December 2026](https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD?format=json&per_page=20000&date=1970:2025) Used only for the alternative. |
| `fall_in_output` | 0.2 | share of one year of GDP | [IMF 2003, Lessons from the Crisis in Argentina](https://www.imf.org/external/np/pdr/lessons/100803.pdf) “Output fell by about 20 percent over 3 years” Used only for the alternative. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Output below trend over four years | The whole gap below the trend counts as the loss. | Nobody has split the gap between the banks and other causes. The authors say that it is not caused by the banking crisis alone. The low case takes half. | Count half. | −$173B |
| Output below trend over four years | The gap is added up over four years and then stops. | This is how the database defines it. | Count later years too, if output never went back to its old path. The high case stands for this. | +$173B |
| Output below trend over four years | The percentage is of trend GDP and is applied to actual GDP of the first crisis year, in dollars at the market exchange rate. | The database gives no amounts in dollars. No reason on record for the first year and not the average of the four years. | Use the average GDP of the four years. The peso lost its one-to-one peg to the dollar in January 2002, so the average is much lower. | −$140B |
| Output below trend over four years | The cumulative gap is used and not the fall in output. | The fall of 20 percent is the drop in the level at the end of three years. It is not added up over the years. | Count one year at 20 percent. | −$249B |
| the whole record | Losses of foreign bondholders are left out. | They are a transfer: the state kept what the bondholders lost. |  |  |

## Lives and injuries

Deaths: not known (low / central / high). Not assessed: no source read gives a count.

Serious injuries: not known (low / central / high). Not assessed.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

GDP in dollars for 2001 uses the overvalued peg, which inflates the dollar loss. Losses of foreign bondholders are a transfer and are not added. Deaths in the December 2001 protests are not recorded because no source was read.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Laeven and Valencia, IMF Working Paper 26/94 (output loss, Argentina 2001)](https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf) | gdp_output | USD 190,774,692,500 (2001) | output loss of 71.0% of GDP, converted to dollars by us. Laeven and Valencia measure the cumulative gap between actual and trend real GDP over the crisis year and the next three years, as a percent of one year's trend GDP; the trend is a smoothed line through the 20 years before the crisis. The dollar figure is our conversion: percent times World Bank GDP in current dollars for the start year. The authors say these are losses around crisis episodes and are not all caused by the banking crisis. If the pre-crisis years were a boom, the trend is too high and the loss is overstated; if output never returns to the old path, stopping after three years understates it. |
| [Laeven and Valencia, IMF Working Paper 26/94 (gross fiscal cost, Argentina 2001)](https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf) | other | USD 25,794,888,000 (2001) | gross fiscal cost of 9.6% of GDP, converted to dollars by us. Government support to banks, mostly a transfer from taxpayers to depositors and creditors, so it is not added to the output loss. |
| [IMF, Lessons from the Crisis in Argentina](https://www.imf.org/external/np/pdr/lessons/100803.pdf) | gdp_output | USD 53,700,000,000 (2001) | The source gives a fall of about 20 percent over three years; the dollar figure is our conversion of a single-year 20% gap with 2001 GDP. It is a level drop, so it is smaller than a cumulative gap. |
