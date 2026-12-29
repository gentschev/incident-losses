# Venezuela national blackouts

`venezuela-blackouts-2019` · power_infrastructure · started 2019-03-07 · confidence low

Grid failures tied to under-maintenance left most states dark for more than five days.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $1.01B | $1.3B | $3.65B |
| Loss to society | $1.01B | $1.3B | $3.65B |
| Loss to those harmed, lives and injuries priced | $1.06B | $1.43B | $4.02B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Lost output, first national blackout: output_loss | 1,007.4 | 1,297.1 | 3,651.9 | 1 | adopted |

### 1. Lost output, first national blackout

Torino Economics: $1.03 billion for the blackout of 7 March, built from each sector's direct losses, indirect cost and lasting losses. Ecoanalítica gave $875 million. Low is the business federation's $200 million a day for the four days an average area was dark. High is a press figure of $2.9 billion for all March blackouts. None is a measured fall in output.

| | Formula | Gives | Stored, USD of 2019 |
|---|---|---|---|
| low | `loss_per_day * dark_days` | 800,000,000 | 800,000,000 |
| central | `torino_loss` | 1,030,000,000 | 1,030,000,000 |
| high | `press_high` | 2,900,000,000 | 2,900,000,000 |

To 2025 US dollars: multiply by 1.2593 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `torino_loss` | 1,030,000,000 | USD | [Torino Economics, via Banca y Negocios](https://www.bancaynegocios.com/torino-apagon-del-7-de-marzo-deja-perdidas-por-1-000-millones-en-venezuela) “dejó pérdidas por $1,03 millardos o una caída de 1,05% del PIB” |
| `loss_per_day` | 200,000,000 | USD a day | [Business federation head, in AFP via France 24, 28 March 2019](https://www.france24.com/en/20190328-blackouts-savage-venezuelas-already-tattered-economy) “Each day of blackout... we have losses of around $200 million” |
| `dark_days` | 4 | days | **Our judgement.** The number of days an average area was dark. |
| `press_high` | 2,900,000,000 | USD | [Venezuelanalysis, April 2019](https://venezuelanalysis.com/news/14425) “the March blackouts have cost Venezuela US $2.9 billion, or 3.3 percent of GDP” |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Lost output, first national blackout | Torino Economics is central, not Ecoanalitica ($875 million). | It has a stated method: sector losses, indirect cost and lasting losses. | Use Ecoanalitica, $875 million. | not worked out |
| Lost output, first national blackout | Only the blackout of 7 to 14 March is counted. | Lost oil output later in the year is much larger but cannot be separated from sanctions that began at the same time. | Include all March blackouts, as in the high case. | +$2.35B |
| Lost output, first national blackout | No part is deducted for output made up later, and all is a loss to society. | No reason on record. |  |  |

## Lives and injuries

Deaths: 26 / 26 / 26 (low / central / high). reported hospital deaths (Elcano)

Serious injuries: not known (low / central / high). not sourced

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Covers the first national blackout, 7 to 14 March 2019. Lost oil output later in the year is much larger, but sanctions began at the same time and cannot be separated.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Elcano Royal Institute](https://www.realinstitutoelcano.org/en/commentaries/blackouts-in-venezuela-why-the-power-system-failed-and-how-to-fix-it/) | total_economic | USD 875,000,000 (2019) | Early estimate, method not given. |
| [Torino Economics, via Banca y Negocios](https://www.bancaynegocios.com/torino-apagon-del-7-de-marzo-deja-perdidas-por-1-000-millones-en-venezuela) | gdp_output | USD 1,030,000,000 (2019) | First blackout only. Sum of sector losses, indirect cost and permanent losses. |
| [Venezuelanalysis, April 2019](https://venezuelanalysis.com/news/14425) | gdp_output | USD 2,900,000,000 (2019) | All March blackouts. The search result does not name the author of the estimate; the page itself did not load. |
