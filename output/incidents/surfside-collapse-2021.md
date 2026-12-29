# Champlain Towers South collapse

`surfside-collapse-2021` · power_infrastructure · started 2021-06-24 · confidence low

Condominium tower partly collapsed at night.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $290M | $371M | $450M |
| Loss to society | $290M | $371M | $450M |
| Loss to those harmed, lives and injuries priced | $494M | $866M | $1.86B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Unit owners' lost property: property_damage | 84.5 | 105.6 | 130.9 | 1 | adopted |
| 2 | Emergency response and investigation: response_cleanup | 117.6 | 155.1 | 181.5 | 1 | calculated |
| 3 | Payments to families, shown beside: death_injury_compensation (beside the loss, not added) | 907.6 | 1,017.6 | 1,122.1 | 0 | adjusted |
| 4 | Lawyers' fees in the settlement: legal_admin | 88.0 | 110.0 | 137.5 | 1 | adopted |

### 1. Unit owners' lost property

$96M is the court's separate award to the 136 unit owners for lost property (AP). It is a court award for lost property, so it stands for the property loss. The land was sold and not destroyed, but the award does not say how it treats the land. Low is the standard range for booked costs. High is the $105M the owners asked for, plus contents and cars at an assumed $100,000 a unit.

| | Formula | Gives | Stored, USD of 2022 |
|---|---|---|---|
| low | `property_award * range_reported_low` | 76,800,000 | 76,800,000 |
| central | `property_award` | 96,000,000 | 96,000,000 |
| high | `owners_sought + units * contents_each` | 118,600,000 | 119,000,000 |

To 2025 US dollars: multiply by 1.1001 (US consumer prices).

### 2. Emergency response and investigation

FEMA had obligated $106.9M by June 2023 (GAO). FEMA repays 75 to 100 percent of local emergency costs; central assumes 90 percent, so county and state carried about $12M. Added: $22M appropriated for the NIST investigation. Low is FEMA alone. High assumes FEMA repaid only 75 percent, the lowest share the law allows.

| | Formula | Gives | Stored, USD of 2022 |
|---|---|---|---|
| low | `fema_obligated` | 106,900,000 | 106,900,000 |
| central | `fema_obligated / fema_share + nist_money` | 140,777,778 | 141,000,000 |
| high | `fema_obligated / fema_share_least + nist_money` | 164,533,333 | 165,000,000 |

To 2025 US dollars: multiply by 1.1001 (US consumer prices).

### 3. Payments to families, shown beside

$1,021M settlement less the $96M for property. Low also takes off about $100M of lawyers' fees. High is the whole settlement.

| | Formula | Gives | Stored, USD of 2022 |
|---|---|---|---|
| low | `settlement - property_award - lawyer_fees` | 825,000,000 | 825,000,000 |
| central | `settlement - property_award` | 925,000,000 | 925,000,000 |
| high | `settlement` | 1,021,000,000 | 1,020,000,000 |

To 2025 US dollars: multiply by 1.1001 (US consumer prices).

### 4. Lawyers' fees in the settlement

About $100 million of the settlement was set aside for lawyers (CBS Miami, June 2022). The final award was not found. Low and high are the standard range for booked costs.

| | Formula | Gives | Stored, USD of 2022 |
|---|---|---|---|
| low | `lawyer_fees * range_reported_low` | 80,000,000 | 80,000,000 |
| central | `lawyer_fees` | 100,000,000 | 100,000,000 |
| high | `lawyer_fees * range_reported_high` | 125,000,000 | 125,000,000 |

To 2025 US dollars: multiply by 1.1001 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `property_award` | 96,000,000 | USD | [AP](https://apnews.com/article/florida-surfside-building-collapse-4bc6819c64027055a15c3bcef36839db) “Judge: Surfside collapse property owners bumped up to $96M” |
| `owners_sought` | 105,000,000 | USD | [Good Morning America (ABC)](https://www.goodmorningamerica.com/news/story/total-surfside-building-collapse-settlement-now-tops-billion-84943103) “less than the $105 million allocation that had been sought” |
| `fema_obligated` | 106,900,000 | USD | [GAO-24-106558](https://www.gao.gov/assets/d24106558.pdf) “FEMA had obligated about $106.9 million” |
| `nist_money` | 22,000,000 | USD | [NIST](https://www.nist.gov/news-events/news/2022/02/feb-18-2022-update-nist-champlain-towers-south-investigation-adds-new) “NIST received $22 million in supplemental funding” |
| `settlement` | 1,021,000,000 | USD | [UPI](https://www.upi.com/Top_News/US/2022/06/23/surfside-condo-collapse-final-settlement/6071656011239/) “Miami judge approves $1.02 billion settlement in Surfside condo collapse” UPI rounds it to $1.02 billion. |
| `lawyer_fees` | 100,000,000 | USD | [CBS Miami, June 2022](https://www.cbsnews.com/miami/news/judge-approves-billion-dollar-settlement-surfside-condo-collapse) “Roughly $100 million is earmarked for legal fees and $96 million will go to owners of condos.” |
| `fema_share` | 0.9 | share | **Our judgement.** FEMA repays at least 75 percent of a local government's emergency costs, and up to all of them after a large disaster. The share here was not found; this is the middle, rounded up. |
| `fema_share_least` | 0.75 | share | Stafford Act, sections 403 and 406: the federal share is not less than 75 percent (no link kept) No link recorded. |
| `contents_each` | 100,000 | USD a unit | **Our judgement.** Furniture, belongings and a car. An ordinary level for homes worth about $700,000. |
| `units` | 136 | units | [AP, on the award to the unit owners](https://apnews.com/article/florida-surfside-building-collapse-4bc6819c64027055a15c3bcef36839db) |

Standard values from `data/cost_model.toml`: `range_reported_high` = 1.25, `range_reported_low` = 0.8.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Unit owners' lost property | The court's property award stands for the property loss. | It is an award for lost property. |  |  |

## Lives and injuries

Deaths: 98 / 98 / 98 (low / central / high). count in memorial coverage of the collapse

Serious injuries: 1 / 3 / 11 (low / central / high). Early reports: 10 or 11 people treated, 2 to 4 of them in hospital, one of whom died later.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [UPI](https://www.upi.com/Top_News/US/2022/06/23/surfside-condo-collapse-final-settlement/6071656011239/) | settlement_compensation | USD 1,020,000,000 (2022) | Settlement for survivors, families and unit owners. |
| [AP](https://apnews.com/article/florida-surfside-building-collapse-4bc6819c64027055a15c3bcef36839db) | direct_damage | USD 96,000,000 (2022) | Property share of the settlement, for 136 unit owners. |
| [Good Morning America (ABC)](https://www.goodmorningamerica.com/news/story/total-surfside-building-collapse-settlement-now-tops-billion-84943103) | direct_damage | USD 105,000,000 (2022) | Amount sought for the unit owners. |
| [GAO-24-106558](https://www.gao.gov/assets/d24106558.pdf) | response_cleanup | USD 106,900,000 (2023) | FEMA obligations by June 2023. |
| [NIST](https://www.nist.gov/news-events/news/2022/02/feb-18-2022-update-nist-champlain-towers-south-investigation-adds-new) | response_cleanup | USD 22,000,000 (2022) | Appropriation for the technical investigation. |
| [CBS Miami, June 2022](https://www.cbsnews.com/miami/news/judge-approves-billion-dollar-settlement-surfside-condo-collapse) | other | USD 100,000,000 (2022) | Lawyers' fees inside the $1.02 billion settlement. |
