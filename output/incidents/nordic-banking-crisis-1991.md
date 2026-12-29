# Nordic banking crises

`nordic-banking-crisis-1991` · financial_market · started 1991 · confidence low

Credit and property booms after deregulation ended in bank failures and deep recessions, made worse in Finland by the loss of Soviet trade.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $219B | $438B | $657B |
| Loss to society | $219B | $438B | $657B |
| Loss to those harmed, lives and injuries priced | $219B | $438B | $657B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Output below trend over four years: output_loss | 218,912.8 | 437,825.6 | 656,738.5 | 1 | adjusted |

### 1. Output below trend over four years

Laeven and Valencia output loss for Sweden, Finland and Norway, converted with World Bank GDP. Low is half the central figure (allows for an inflated pre-crisis trend and for causes other than the crisis); high is 1.5 times it (allows for losses lasting beyond three years). Both factors are our judgement.

| | Formula | Gives | Stored, USD of 1991 |
|---|---|---|---|
| low | `(loss_pct_sweden / 100 * gdp_sweden + loss_pct_finland / 100 * gdp_finland + loss_pct_norway / 100 * gdp_norway) * low_factor` | 92,607,049,685 | 92,607,000,000 |
| central | `loss_pct_sweden / 100 * gdp_sweden + loss_pct_finland / 100 * gdp_finland + loss_pct_norway / 100 * gdp_norway` | 185,214,099,369 | 185,214,000,000 |
| high | `(loss_pct_sweden / 100 * gdp_sweden + loss_pct_finland / 100 * gdp_finland + loss_pct_norway / 100 * gdp_norway) * high_factor` | 277,821,149,054 | 277,821,000,000 |

To 2025 US dollars: multiply by 2.3639 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `loss_pct_sweden` | 32.9 | percent of one year's trend GDP | [Laeven and Valencia 2026, Systemic Banking Crises Database 1970 to 2025, IMF Working Paper 26/94, table A1](https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf) “Sweden 1991 1995 32.9” Gap between actual and trend real GDP, added up over 1991 to 1994. The trend is a smoothed line through the 20 years before. |
| `gdp_sweden` | 273,831,464,572 | USD, 1991 | [World Bank, GDP in current US dollars (NY.GDP.MKTP.CD), data of 16 December 2026](https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD?format=json&per_page=20000&date=1970:2025) Sweden, 1991, at market exchange rates. |
| `loss_pct_finland` | 69.6 | percent of one year's trend GDP | [Laeven and Valencia 2026, Systemic Banking Crises Database 1970 to 2025, IMF Working Paper 26/94, table A1](https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf) “Finland 1991 1995 69.6” Gap between actual and trend real GDP, added up over 1991 to 1994. The trend is a smoothed line through the 20 years before. |
| `gdp_finland` | 127,794,441,994 | USD, 1991 | [World Bank, GDP in current US dollars (NY.GDP.MKTP.CD), data of 16 December 2026](https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD?format=json&per_page=20000&date=1970:2025) Finland, 1991, at market exchange rates. |
| `loss_pct_norway` | 5.1 | percent of one year's trend GDP | [Laeven and Valencia 2026, Systemic Banking Crises Database 1970 to 2025, IMF Working Paper 26/94, table A1](https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf) “Norway 1991 1993 5.1” Gap between actual and trend real GDP, added up over 1991 to 1994. The trend is a smoothed line through the 20 years before. |
| `gdp_norway` | 121,149,331,318 | USD, 1991 | [World Bank, GDP in current US dollars (NY.GDP.MKTP.CD), data of 16 December 2026](https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD?format=json&per_page=20000&date=1970:2025) Norway, 1991, at market exchange rates. |
| `finland_crisis_share` | 0.5 | share | **Our judgement.** For the alternative only: an even split, because nobody has measured the part due to the loss of Soviet trade. |
| `low_factor` | 0.5 | share of the central amount | **Our judgement.** Allows for a trend that was too high because the years before were a boom, and for causes other than the crisis. No calculation behind the half. |
| `high_factor` | 1.5 | times the central amount | **Our judgement.** Allows for losses that go on after the third year. No calculation behind the factor. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Output below trend over four years | The whole gap below the trend counts as the loss. | Nobody has split the gap between the banks and other causes. The authors say that it is not caused by the banking crisis alone. The low case takes half. | Count half. | −$219B |
| Output below trend over four years | The gap is added up over four years and then stops. | This is how the database defines it. | Count later years too, if output never went back to its old path. The high case stands for this. | +$219B |
| Output below trend over four years | The percentage is of trend GDP and is applied to actual GDP of the first crisis year, in dollars at the market exchange rate. | The database gives no amounts in dollars. No reason on record for the first year and not the average of the four years. | Use the average GDP of the four years. | not worked out |
| Output below trend over four years | Finland's full gap counts, although trade with the Soviet Union collapsed at the same time. | The database does not separate the two. | Count half of it. | −$105B |
| the whole record | The three countries are one record. | No reason on record. | Three records. Sweden and Finland would each stay above $100 billion in 2025 dollars. | not worked out |

## Lives and injuries

Deaths: not known (low / central / high). Not assessed: no source read gives a count.

Serious injuries: not known (low / central / high). Not assessed.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Supported by one database only. Finland's figure also reflects the collapse of trade with the Soviet Union.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Laeven and Valencia, IMF Working Paper 26/94 (output loss, Sweden 1991)](https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf) | gdp_output | USD 90,090,551,844 (1991) | output loss of 32.9% of GDP, converted to dollars by us. Laeven and Valencia measure the cumulative gap between actual and trend real GDP over the crisis year and the next three years, as a percent of one year's trend GDP; the trend is a smoothed line through the 20 years before the crisis. The dollar figure is our conversion: percent times World Bank GDP in current dollars for the start year. The authors say these are losses around crisis episodes and are not all caused by the banking crisis. If the pre-crisis years were a boom, the trend is too high and the loss is overstated; if output never returns to the old path, stopping after three years understates it. |
| [Laeven and Valencia, IMF Working Paper 26/94 (output loss, Finland 1991)](https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf) | gdp_output | USD 88,944,931,628 (1991) | output loss of 69.6% of GDP, converted to dollars by us. Laeven and Valencia measure the cumulative gap between actual and trend real GDP over the crisis year and the next three years, as a percent of one year's trend GDP; the trend is a smoothed line through the 20 years before the crisis. The dollar figure is our conversion: percent times World Bank GDP in current dollars for the start year. The authors say these are losses around crisis episodes and are not all caused by the banking crisis. If the pre-crisis years were a boom, the trend is too high and the loss is overstated; if output never returns to the old path, stopping after three years understates it. |
| [Laeven and Valencia, IMF Working Paper 26/94 (output loss, Norway 1991)](https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf) | gdp_output | USD 6,178,615,897 (1991) | output loss of 5.1% of GDP, converted to dollars by us. Laeven and Valencia measure the cumulative gap between actual and trend real GDP over the crisis year and the next three years, as a percent of one year's trend GDP; the trend is a smoothed line through the 20 years before the crisis. The dollar figure is our conversion: percent times World Bank GDP in current dollars for the start year. The authors say these are losses around crisis episodes and are not all caused by the banking crisis. If the pre-crisis years were a boom, the trend is too high and the loss is overstated; if output never returns to the old path, stopping after three years understates it. |
