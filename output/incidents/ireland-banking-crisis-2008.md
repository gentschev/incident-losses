# Irish banking crisis

`ireland-banking-crisis-2008` · financial_market · started 2008-09 · confidence low

A property crash bankrupted the Irish banks; the state guaranteed their debts and later needed a rescue loan.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $222B | $443B | $665B |
| Loss to society | $222B | $443B | $665B |
| Loss to those harmed, lives and injuries priced | $222B | $443B | $665B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Output below trend over four years: output_loss | 221,644.1 | 443,288.3 | 664,932.4 | 1 | adjusted |

### 1. Output below trend over four years

Laeven and Valencia output loss for Ireland, converted with World Bank GDP. Low is half the central figure (allows for an inflated pre-crisis trend and for causes other than the crisis); high is 1.5 times it (allows for losses lasting beyond three years). Both factors are our judgement.

| | Formula | Gives | Stored, USD of 2008 |
|---|---|---|---|
| low | `loss_pct / 100 * gdp * low_factor` | 148,227,161,592 | 148,227,000,000 |
| central | `loss_pct / 100 * gdp` | 296,454,323,183 | 296,454,000,000 |
| high | `loss_pct / 100 * gdp * high_factor` | 444,681,484,775 | 444,681,000,000 |

To 2025 US dollars: multiply by 1.4953 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `loss_pct` | 107.7 | percent of one year's trend GDP | [Laeven and Valencia 2026, Systemic Banking Crises Database 1970 to 2025, IMF Working Paper 26/94, table A1](https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf) “Ireland 2008 2012 107.7” Gap between actual and trend real GDP, added up over 2008 to 2011. The trend is a smoothed line through the 20 years before. |
| `gdp` | 275,259,353,002 | USD, 2008 | [World Bank, GDP in current US dollars (NY.GDP.MKTP.CD), data of 16 December 2026](https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD?format=json&per_page=20000&date=1970:2025) Ireland, 2008, at market exchange rates. |
| `low_factor` | 0.5 | share of the central amount | **Our judgement.** Allows for a trend that was too high because the years before were a boom, and for causes other than the crisis. No calculation behind the half. |
| `high_factor` | 1.5 | times the central amount | **Our judgement.** Allows for losses that go on after the third year. No calculation behind the factor. |
| `state_net_cost_eur` | 45,700,000,000 | EUR, end of 2021 | [Comptroller and Auditor General of Ireland](https://www.audit.gov.ie/media/zmkbwrge/2-net-cost-of-banking-stabilisation-measures.pdf) “The estimate of net cost of the stabilisation measures based on end 2021 information (€45.7 billion)” Used only for the alternative. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Output below trend over four years | The whole gap below the trend counts as the loss. | Nobody has split the gap between the banks and other causes. The authors say that it is not caused by the banking crisis alone. The low case takes half. | Count half. | −$222B |
| Output below trend over four years | The gap is added up over four years and then stops. | This is how the database defines it. | Count later years too, if output never went back to its old path. The high case stands for this. | +$222B |
| Output below trend over four years | The percentage is of trend GDP and is applied to actual GDP of the first crisis year, in dollars at the market exchange rate. | The database gives no amounts in dollars. No reason on record for the first year and not the average of the four years. | Use the average GDP of the four years. | not worked out |
| Output below trend over four years | The output loss is used although it is probably too high. | It is the only published measure. The trend was drawn through a property boom, and Irish GDP is distorted by the accounts of multinational firms. The record is marked low confidence. | Use the net cost to the state in place of the output loss. It is largely a transfer to creditors of the banks. | −$379B |

## Lives and injuries

Deaths: not known (low / central / high). Not assessed: no source read gives a count.

Serious injuries: not known (low / central / high). Not assessed.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The largest output loss in percent of GDP among rich countries, and probably overstated because the trend was drawn through a property boom. Irish GDP is also distorted by multinational accounting. The rescue cost is not added to the output loss.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Laeven and Valencia, IMF Working Paper 26/94 (output loss, Ireland 2008)](https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf) | gdp_output | USD 296,454,323,183 (2008) | output loss of 107.7% of GDP, converted to dollars by us. Laeven and Valencia measure the cumulative gap between actual and trend real GDP over the crisis year and the next three years, as a percent of one year's trend GDP; the trend is a smoothed line through the 20 years before the crisis. The dollar figure is our conversion: percent times World Bank GDP in current dollars for the start year. The authors say these are losses around crisis episodes and are not all caused by the banking crisis. If the pre-crisis years were a boom, the trend is too high and the loss is overstated; if output never returns to the old path, stopping after three years understates it. |
| [Comptroller and Auditor General of Ireland](https://www.audit.gov.ie/media/zmkbwrge/2-net-cost-of-banking-stabilisation-measures.pdf) | other | EUR 45,700,000,000 (2021) | Net cost to the state of bank rescues at the end of 2021, including interest on the debt. A fiscal cost, largely a transfer to bank creditors. |
| [The Irish Times](https://www.irishtimes.com/business/financial-services/was-it-worth-paying-41-7bn-to-bail-out-irish-banks-1.4036792) | other | EUR 64,000,000,000 (2010) | Gross cost before share sales, dividends and fees came back to the state. |
