# Lebanese financial collapse

`lebanon-financial-crisis-2019` · financial_market · started 2019-10 · confidence low

Banks closed and then froze dollar deposits after years in which new deposits paid the interest on old ones through the central bank.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $44.8B | $89.6B | $134B |
| Loss to society | $44.8B | $89.6B | $134B |
| Loss to those harmed, lives and injuries priced | $44.8B | $89.6B | $134B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Output below trend over four years: output_loss | 44,807.6 | 89,615.2 | 134,421.5 | 1 | adjusted |

### 1. Output below trend over four years

Laeven and Valencia output loss for Lebanon, converted with World Bank GDP. Low is half the central figure (allows for an inflated pre-crisis trend and for causes other than the crisis); high is 1.5 times it (allows for losses lasting beyond three years). Both factors are our judgement.

| | Formula | Gives | Stored, USD of 2019 |
|---|---|---|---|
| low | `loss_pct / 100 * gdp * low_factor` | 35,581,815,219 | 35,582,000,000 |
| central | `loss_pct / 100 * gdp` | 71,163,630,438 | 71,164,000,000 |
| high | `loss_pct / 100 * gdp * high_factor` | 106,745,445,658 | 106,745,000,000 |

To 2025 US dollars: multiply by 1.2593 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `loss_pct` | 133.5 | percent of one year's trend GDP | [Laeven and Valencia 2026, Systemic Banking Crises Database 1970 to 2025, IMF Working Paper 26/94, table A1](https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf) “Lebanon 2019 2023 133.5” Gap between actual and trend real GDP, added up over 2019 to 2022. The trend is a smoothed line through the 20 years before. |
| `gdp` | 53,306,090,216 | USD, 2019 | [World Bank, GDP in current US dollars (NY.GDP.MKTP.CD), data of 16 December 2026](https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD?format=json&per_page=20000&date=1970:2025) Lebanon, 2019, at market exchange rates. |
| `low_factor` | 0.5 | share of the central amount | **Our judgement.** Allows for a trend that was too high because the years before were a boom, and for causes other than the crisis. No calculation behind the half. |
| `high_factor` | 1.5 | times the central amount | **Our judgement.** Allows for losses that go on after the third year. No calculation behind the factor. |
| `gdp_2020` | 23,921,066,269 | USD, 2020 | [World Bank, GDP in current US dollars (NY.GDP.MKTP.CD), data of 16 December 2026](https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD?format=json&per_page=20000&date=1970:2025) Used only for the alternative. |
| `gdp_2021` | 19,588,299,372 | USD, 2021 | [World Bank, GDP in current US dollars (NY.GDP.MKTP.CD), data of 16 December 2026](https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD?format=json&per_page=20000&date=1970:2025) Used only for the alternative. |
| `gdp_2022` | 20,387,895,000 | USD, 2022 | [World Bank, GDP in current US dollars (NY.GDP.MKTP.CD), data of 16 December 2026](https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD?format=json&per_page=20000&date=1970:2025) Used only for the alternative. |
| `hole_in_banks` | 72,000,000,000 | USD, 2021 | [World Bank, Lebanon Economic Monitor, November 2022](https://www.worldbank.org/en/news/press-release/2022/11/23/lebanon-time-for-an-equitable-banking-resolution) “financial losses exceeding US$72 billion, equivalent to more than three times of GDP in 2021” Used only for the alternative. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Output below trend over four years | The whole gap below the trend counts as the loss. | Nobody has split the gap between the banks and other causes. The authors say that it is not caused by the banking crisis alone. The low case takes half. | Count half. | −$44.8B |
| Output below trend over four years | The gap is added up over four years and then stops. | This is how the database defines it. | Count later years too, if output never went back to its old path. The high case stands for this. | +$44.8B |
| Output below trend over four years | The percentage is of trend GDP and is applied to actual GDP of the first crisis year, in dollars at the market exchange rate. | The database gives no amounts in dollars. No reason on record for the first year and not the average of the four years. | Use the average GDP of the four years. The Lebanese pound collapsed, so the average is much lower. | −$40.4B |
| Output below trend over four years | The hole of $72 billion in the banks and the central bank is not added. | Frozen deposits are one cause of the lost output, so adding them would count the damage twice. That the two amounts are close is a coincidence. | Use the hole in place of the output loss. | −$4.07B |
| Output below trend over four years | The effects of Covid-19 and of the explosion in the port of Beirut in August 2020 are inside the figure. | The database measures the whole gap from 2019 to 2022 and nobody has split it. | Take part of it off. | not worked out |

## Lives and injuries

Deaths: not known (low / central / high). Not assessed: no source read gives a count.

Serious injuries: not known (low / central / high). Not assessed.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The two $70 billion figures are different things and are close by coincidence. Adding them would double count, because frozen deposits are one cause of the lost output. The output loss also includes Covid-19 and the August 2020 Beirut port explosion, which another researcher may record.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Laeven and Valencia, IMF Working Paper 26/94 (output loss, Lebanon 2019)](https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf) | gdp_output | USD 71,163,630,438 (2019) | output loss of 133.5% of GDP, converted to dollars by us. Laeven and Valencia measure the cumulative gap between actual and trend real GDP over the crisis year and the next three years, as a percent of one year's trend GDP; the trend is a smoothed line through the 20 years before the crisis. The dollar figure is our conversion: percent times World Bank GDP in current dollars for the start year. The authors say these are losses around crisis episodes and are not all caused by the banking crisis. If the pre-crisis years were a boom, the trend is too high and the loss is overstated; if output never returns to the old path, stopping after three years understates it. |
| [World Bank, Lebanon Economic Monitor release](https://www.worldbank.org/en/news/press-release/2022/11/23/lebanon-time-for-an-equitable-banking-resolution) | victim_financial_loss | USD 72,000,000,000 (2021) | Hole in the balance sheets of the central bank and banks, which falls on depositors and creditors. It is a stock of promises that cannot be met, spent over earlier years. |
