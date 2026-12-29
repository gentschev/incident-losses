# Chile national blackout

`chile-blackout-2025` · power_infrastructure · started 2025-02-25 · confidence medium

An unscheduled protection change split the grid and cut most of the country.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $53M | $450M | $984M |
| Loss to society | $53M | $450M | $984M |
| Loss to those harmed, lives and injuries priced | $53M | $450M | $984M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Value of power not supplied: output_loss | 53.0 | 450.0 | 984.2 | 1 | adopted |

### 1. Value of power not supplied

International Energy Agency (Electricity 2026). It is an assumed value per unit of the 81 gigawatt-hours not supplied, not a measured loss. High is the Enel Foundation study. Low is measured: card spending fell by about $53 million (Gonzales, Ito and Reguant). Part of that came back on later days and is not taken off here.

| | Formula | Gives | Stored, USD of 2025 |
|---|---|---|---|
| low | `card_fall` | 53,000,000 | 53,000,000 |
| central | `iea_loss` | 450,000,000 | 450,000,000 |
| high | `enel_loss` | 984,200,000 | 984,200,000 |

To 2025 US dollars: multiply by 1.0000 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `iea_loss` | 450,000,000 | USD | [IEA Electricity 2026](https://www.iea.org/reports/electricity-2026/reliability) “estimated USD 450 million in economic losses” |
| `enel_loss` | 984,200,000 | USD | [Enel Foundation / ISCI](https://www.enelfoundation.org/content/dam/enel-foundation/news/2026/chile/Chile_ExecutiveSummary.pdf) “81,430 MWh of energy and generated an estimated total economic cost of about 984.2 million USD. The total unserved” |
| `card_fall` | 53,000,000 | USD | [Gonzales, Ito and Reguant, study of card spending](https://koichiroito.com/pdfs/Chile_Blackout.pdf) Fall in card spending on the day. Part came back on the days after. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Value of power not supplied | The IEA figure is central although it assumes a value per unit of power. | The card study measures only sales to consumers, not the output of mines, factories and services. | Use the card study, $53 million. | −$397M |

## Lives and injuries

Deaths: not known (low / central / high). not sourced

Serious injuries: not known (low / central / high). not sourced

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Enel Foundation / ISCI](https://www.enelfoundation.org/content/dam/enel-foundation/news/2026/chile/Chile_ExecutiveSummary.pdf) | total_economic | USD 984,200,000 (2025) | 81,430 MWh under several VoLL methods. |
| [IEA Electricity 2026](https://www.iea.org/reports/electricity-2026/reliability) | total_economic | USD 450,000,000 (2025) | Method not shown. |
| [Gonzales, Ito, Reguant](https://koichiroito.com/pdfs/Chile_Blackout.pdf) | gdp_output | USD 53,000,000 (2025) | Card transactions, net loss $36-70M for low-voltage users only. |
