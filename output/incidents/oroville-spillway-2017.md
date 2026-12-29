# Oroville Dam spillway crisis

`oroville-spillway-2017` · power_infrastructure · started 2017-02-07 · confidence high

Erosion threatened to undermine the emergency spillway of a very large dam. About 188,000 people were evacuated for two days and the structure held.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $462M | $640M | $1.06B |
| Loss to society | $462M | $640M | $1.06B |
| Loss to those harmed, lives and injuries priced | $462M | $640M | $1.06B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Emergency response: response_cleanup | 205.1 | 205.1 | 205.1 | 1 | adopted |
| 2 | Restoring the old spillways: property_damage | 232.1 | 385.9 | 756.4 | 1 | calculated |
| 3 | Evacuation of residents: relocation | 24.7 | 49.4 | 98.8 | 1 | calculated |

### 1. Emergency response

State estimate of emergency response cost.

| | Formula | Gives | Stored, USD of 2018 |
|---|---|---|---|
| low | `emergency` | 160,000,000 | 160,000,000 |
| central | `emergency` | 160,000,000 | 160,000,000 |
| high | `emergency` | 160,000,000 | 160,000,000 |

To 2025 US dollars: multiply by 1.2821 (US consumer prices).

### 2. Restoring the old spillways

Rebuilding cost $940 million. The state put the part that restores the old spillways, with the emergency work, at about $750 million of $1.1 billion (state water department, 2020); less $160 million of emergency work that leaves $590 million. The spillways were 49 years old; on a 100-year life (assumed) 51 percent is left, $300 million. Low takes off 40 percent, the standard for an estimate. High takes nothing off for age.

| | Formula | Gives | Stored, USD of 2018 |
|---|---|---|---|
| low | `(eligible - emergency) * (1 - age / life) * range_estimate_low` | 180,540,000 | 181,000,000 |
| central | `(eligible - emergency) * (1 - age / life)` | 300,900,000 | 301,000,000 |
| high | `eligible - emergency` | 590,000,000 | 590,000,000 |

To 2025 US dollars: multiply by 1.2821 (US consumer prices).

### 3. Evacuation of residents

188,000 people away for two days. Low is $50 a person a day, for people who stayed with family; high is $200, for a hotel and meals. Central takes the geometric mean, $100. The daily costs are our assumption.

| | Formula | Gives | Stored, USD of 2017 |
|---|---|---|---|
| low | `people * days_away * day_low` | 18,800,000 | 18,800,000 |
| central | `people * days_away * geomean(day_low, day_high)` | 37,600,000 | 37,600,000 |
| high | `people * days_away * day_high` | 75,200,000 | 75,200,000 |

To 2025 US dollars: multiply by 1.3134 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `emergency` | 160,000,000 | USD | [California Department of Water Resources](https://water.ca.gov/News/News-Releases/2018/Sept-18/Oroville-Spillways-Construction-and-Cost-Estimate-Update) “The current estimate for emergency response and reconstruction of the main and emergency spillways is $1.1 billion.” Emergency response cost. |
| `eligible` | 750,000,000 | USD | [California Department of Water Resources, via CBS Sacramento](https://www.cbsnews.com/gooddaysacramento/news/california-federal-money-oroville-dam-repairs) “DWR estimates that approximately $750 million of the $1.1 billion in project costs is eligible for federal reimbursement” Part eligible for federal aid, so not improvement. Includes emergency work. |
| `age` | 49 | years | Age of the spillways in 2017 (no link kept) Dam completed 1968. |
| `life` | 100 | years | **Our judgement.** Assumed design life. |
| `people` | 188,000 | people | **Our judgement.** People ordered to leave, as given in the basis. |
| `days_away` | 2 | days | **Our judgement.** The order was lifted after two days. |
| `day_low` | 50 | USD a person a day | **Our judgement.** Allowance. Fuel and food for people who stayed with family. |
| `day_high` | 200 | USD a person a day | **Our judgement.** Allowance. A hotel room and meals. |

Standard values from `data/cost_model.toml`: `range_estimate_low` = 0.6.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Restoring the old spillways | The value left after 49 of 100 years is counted, without the improvements. | Property is valued just before the loss, without upgrades. | Take nothing off for age, as in the high case. *Disputed:* A reviewer would count replacement of equal service capacity with only the upgrades taken out. | +$371M |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). None attributed

Serious injuries: 0 / 0 / 0 (low / central / high). None attributed

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

EVIDENCE ON WHY: mitigation in the moment (reopening the damaged main spillway lowered the lake) and luck with the weather. The forensic team blamed a long-term failure to act on known deficiencies. No sourced estimate of downstream damage from a failure was found, so none is given. Cash spending was about $1.1 billion. The loss is lower because the new spillways are better and newer than the old ones.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [California Department of Water Resources](https://water.ca.gov/News/News-Releases/2018/Sept-18/Oroville-Spillways-Construction-and-Cost-Estimate-Update) | total_economic | USD 1,100,000,000 (2018) | $160M emergency response and $940M rebuilding of both spillways and related recovery. Excludes evacuee costs. Part of the rebuilding is improvement, not repair. |
| [California Department of Water Resources, via CBS Sacramento](https://www.cbsnews.com/gooddaysacramento/news/california-federal-money-oroville-dam-repairs) | direct_damage | USD 750,000,000 (2018) | Part of the $1.1 billion that the state considers eligible for federal aid, so not improvement. Includes emergency work. |
