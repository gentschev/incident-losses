# Asian financial crisis

`asian-financial-crisis-1997` · financial_market · started 1997-07 · confidence low

Currency pegs broke after foreign lenders pulled out, and banks and companies with dollar debts failed across the region.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $686B | $1.37T | $2.06T |
| Loss to society | $686B | $1.37T | $2.06T |
| Loss to those harmed, lives and injuries priced | $686B | $1.37T | $2.06T |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Output below trend over four years: output_loss | 685,732.2 | 1,371,464.3 | 2,057,198.5 | 1 | adjusted |

### 1. Output below trend over four years

Laeven and Valencia output loss for Korea, Thailand, Indonesia and Malaysia; the Philippines is zero in the database, converted with World Bank GDP. Low is half the central figure (allows for an inflated pre-crisis trend and for causes other than the crisis); high is 1.5 times it (allows for losses lasting beyond three years). Both factors are our judgement.

| | Formula | Gives | Stored, USD of 1997 |
|---|---|---|---|
| low | `(loss_pct_korea / 100 * gdp_korea + loss_pct_thailand / 100 * gdp_thailand + loss_pct_indonesia / 100 * gdp_indonesia + loss_pct_malaysia / 100 * gdp_malaysia) * low_factor` | 341,898,187,402 | 341,898,000,000 |
| central | `loss_pct_korea / 100 * gdp_korea + loss_pct_thailand / 100 * gdp_thailand + loss_pct_indonesia / 100 * gdp_indonesia + loss_pct_malaysia / 100 * gdp_malaysia` | 683,796,374,805 | 683,796,000,000 |
| high | `(loss_pct_korea / 100 * gdp_korea + loss_pct_thailand / 100 * gdp_thailand + loss_pct_indonesia / 100 * gdp_indonesia + loss_pct_malaysia / 100 * gdp_malaysia) * high_factor` | 1,025,694,562,207 | 1,025,695,000,000 |

To 2025 US dollars: multiply by 2.0057 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `loss_pct_korea` | 57.6 | percent of one year's trend GDP | [Laeven and Valencia 2026, Systemic Banking Crises Database 1970 to 2025, IMF Working Paper 26/94, table A1](https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf) “Korea 1997 1998 57.6” Gap between actual and trend real GDP, added up over 1997 to 2000. The trend is a smoothed line through the 20 years before. |
| `gdp_korea` | 589,202,526,424 | USD, 1997 | [World Bank, GDP in current US dollars (NY.GDP.MKTP.CD), data of 16 December 2026](https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD?format=json&per_page=20000&date=1970:2025) Korea, Rep., 1997, at market exchange rates. |
| `loss_pct_thailand` | 109.3 | percent of one year's trend GDP | [Laeven and Valencia 2026, Systemic Banking Crises Database 1970 to 2025, IMF Working Paper 26/94, table A1](https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf) “Thailand 1997 2000 109.3” Gap between actual and trend real GDP, added up over 1997 to 2000. The trend is a smoothed line through the 20 years before. |
| `gdp_thailand` | 150,180,456,566 | USD, 1997 | [World Bank, GDP in current US dollars (NY.GDP.MKTP.CD), data of 16 December 2026](https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD?format=json&per_page=20000&date=1970:2025) Thailand, 1997, at market exchange rates. |
| `loss_pct_indonesia` | 69 | percent of one year's trend GDP | [Laeven and Valencia 2026, Systemic Banking Crises Database 1970 to 2025, IMF Working Paper 26/94, table A1](https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf) “Indonesia 1997 2001 69.0” Gap between actual and trend real GDP, added up over 1997 to 2000. The trend is a smoothed line through the 20 years before. |
| `gdp_indonesia` | 215,748,998,610 | USD, 1997 | [World Bank, GDP in current US dollars (NY.GDP.MKTP.CD), data of 16 December 2026](https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD?format=json&per_page=20000&date=1970:2025) Indonesia, 1997, at market exchange rates. |
| `loss_pct_malaysia` | 31.4 | percent of one year's trend GDP | [Laeven and Valencia 2026, Systemic Banking Crises Database 1970 to 2025, IMF Working Paper 26/94, table A1](https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf) “Malaysia 1997 1999 31.4” Gap between actual and trend real GDP, added up over 1997 to 2000. The trend is a smoothed line through the 20 years before. |
| `gdp_malaysia` | 100,005,323,302 | USD, 1997 | [World Bank, GDP in current US dollars (NY.GDP.MKTP.CD), data of 16 December 2026](https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD?format=json&per_page=20000&date=1970:2025) Malaysia, 1997, at market exchange rates. |
| `gdp_korea_1998` | 397,297,216,492 | USD, 1998 | [World Bank, GDP in current US dollars (NY.GDP.MKTP.CD), data of 16 December 2026](https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD?format=json&per_page=20000&date=1970:2025) Used only for the alternative. |
| `gdp_korea_1999` | 515,697,079,289 | USD, 1999 | [World Bank, GDP in current US dollars (NY.GDP.MKTP.CD), data of 16 December 2026](https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD?format=json&per_page=20000&date=1970:2025) Used only for the alternative. |
| `gdp_korea_2000` | 597,487,173,479 | USD, 2000 | [World Bank, GDP in current US dollars (NY.GDP.MKTP.CD), data of 16 December 2026](https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD?format=json&per_page=20000&date=1970:2025) Used only for the alternative. |
| `gdp_thailand_1998` | 113,675,596,788 | USD, 1998 | [World Bank, GDP in current US dollars (NY.GDP.MKTP.CD), data of 16 December 2026](https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD?format=json&per_page=20000&date=1970:2025) Used only for the alternative. |
| `gdp_thailand_1999` | 126,669,211,779 | USD, 1999 | [World Bank, GDP in current US dollars (NY.GDP.MKTP.CD), data of 16 December 2026](https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD?format=json&per_page=20000&date=1970:2025) Used only for the alternative. |
| `gdp_thailand_2000` | 126,392,224,254 | USD, 2000 | [World Bank, GDP in current US dollars (NY.GDP.MKTP.CD), data of 16 December 2026](https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD?format=json&per_page=20000&date=1970:2025) Used only for the alternative. |
| `gdp_indonesia_1998` | 95,445,547,873 | USD, 1998 | [World Bank, GDP in current US dollars (NY.GDP.MKTP.CD), data of 16 December 2026](https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD?format=json&per_page=20000&date=1970:2025) Used only for the alternative. |
| `gdp_indonesia_1999` | 140,001,351,215 | USD, 1999 | [World Bank, GDP in current US dollars (NY.GDP.MKTP.CD), data of 16 December 2026](https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD?format=json&per_page=20000&date=1970:2025) Used only for the alternative. |
| `gdp_indonesia_2000` | 165,021,012,078 | USD, 2000 | [World Bank, GDP in current US dollars (NY.GDP.MKTP.CD), data of 16 December 2026](https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD?format=json&per_page=20000&date=1970:2025) Used only for the alternative. |
| `gdp_malaysia_1998` | 72,167,498,981 | USD, 1998 | [World Bank, GDP in current US dollars (NY.GDP.MKTP.CD), data of 16 December 2026](https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD?format=json&per_page=20000&date=1970:2025) Used only for the alternative. |
| `gdp_malaysia_1999` | 79,148,421,053 | USD, 1999 | [World Bank, GDP in current US dollars (NY.GDP.MKTP.CD), data of 16 December 2026](https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD?format=json&per_page=20000&date=1970:2025) Used only for the alternative. |
| `gdp_malaysia_2000` | 93,789,736,842 | USD, 2000 | [World Bank, GDP in current US dollars (NY.GDP.MKTP.CD), data of 16 December 2026](https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD?format=json&per_page=20000&date=1970:2025) Used only for the alternative. |
| `low_factor` | 0.5 | share of the central amount | **Our judgement.** Allows for a trend that was too high because the years before were a boom, and for causes other than the crisis. No calculation behind the half. |
| `high_factor` | 1.5 | times the central amount | **Our judgement.** Allows for losses that go on after the third year. No calculation behind the factor. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Output below trend over four years | The whole gap below the trend counts as the loss. | Nobody has split the gap between the banks and other causes. The authors say that it is not caused by the banking crisis alone. The low case takes half. | Count half. | −$686B |
| Output below trend over four years | The gap is added up over four years and then stops. | This is how the database defines it. | Count later years too, if output never went back to its old path. The high case stands for this. | +$686B |
| Output below trend over four years | The percentage is of trend GDP and is applied to actual GDP of the first crisis year, in dollars at the market exchange rate. | The database gives no amounts in dollars. No reason on record for the first year and not the average of the four years. | Use the average GDP of 1997 to 2000. Most of the devaluation came after 1997, so the dollar amount is lower. | −$214B |
| the whole record | The Philippines adds nothing. | The database gives an output loss of zero for that crisis. | Measure against another trend. | not worked out |
| the whole record | The $80 billion of capital that left the countries is not counted. | It is a flow of financing and not a loss. |  |  |

## Lives and injuries

Deaths: not known (low / central / high). Not assessed: no source read gives a count.

Serious injuries: not known (low / central / high). Not assessed.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Not included: people killed in the May 1998 riots in Indonesia, because no source was read. Dollar conversion uses 1997 GDP, before most of the devaluation, so later-year dollar figures would be lower.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Laeven and Valencia, IMF Working Paper 26/94 (output loss, Korea 1997)](https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf) | gdp_output | USD 339,380,655,220 (1997) | output loss of 57.6% of GDP, converted to dollars by us. Laeven and Valencia measure the cumulative gap between actual and trend real GDP over the crisis year and the next three years, as a percent of one year's trend GDP; the trend is a smoothed line through the 20 years before the crisis. The dollar figure is our conversion: percent times World Bank GDP in current dollars for the start year. The authors say these are losses around crisis episodes and are not all caused by the banking crisis. If the pre-crisis years were a boom, the trend is too high and the loss is overstated; if output never returns to the old path, stopping after three years understates it. |
| [Laeven and Valencia, IMF Working Paper 26/94 (output loss, Thailand 1997)](https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf) | gdp_output | USD 164,147,239,026 (1997) | output loss of 109.3% of GDP, converted to dollars by us. Laeven and Valencia measure the cumulative gap between actual and trend real GDP over the crisis year and the next three years, as a percent of one year's trend GDP; the trend is a smoothed line through the 20 years before the crisis. The dollar figure is our conversion: percent times World Bank GDP in current dollars for the start year. The authors say these are losses around crisis episodes and are not all caused by the banking crisis. If the pre-crisis years were a boom, the trend is too high and the loss is overstated; if output never returns to the old path, stopping after three years understates it. |
| [Laeven and Valencia, IMF Working Paper 26/94 (output loss, Indonesia 1997)](https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf) | gdp_output | USD 148,866,809,041 (1997) | output loss of 69.0% of GDP, converted to dollars by us. Laeven and Valencia measure the cumulative gap between actual and trend real GDP over the crisis year and the next three years, as a percent of one year's trend GDP; the trend is a smoothed line through the 20 years before the crisis. The dollar figure is our conversion: percent times World Bank GDP in current dollars for the start year. The authors say these are losses around crisis episodes and are not all caused by the banking crisis. If the pre-crisis years were a boom, the trend is too high and the loss is overstated; if output never returns to the old path, stopping after three years understates it. |
| [Laeven and Valencia, IMF Working Paper 26/94 (output loss, Malaysia 1997)](https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf) | gdp_output | USD 31,401,671,517 (1997) | output loss of 31.4% of GDP, converted to dollars by us. Laeven and Valencia measure the cumulative gap between actual and trend real GDP over the crisis year and the next three years, as a percent of one year's trend GDP; the trend is a smoothed line through the 20 years before the crisis. The dollar figure is our conversion: percent times World Bank GDP in current dollars for the start year. The authors say these are losses around crisis episodes and are not all caused by the banking crisis. If the pre-crisis years were a boom, the trend is too high and the loss is overstated; if output never returns to the old path, stopping after three years understates it. |
| [Bank for International Settlements conference paper](https://www.bis.org/publ/confer08o.pdf) | other | USD 80,000,000,000 (1998) | Net capital outflow from the crisis countries. A financing flow, not a loss. |
