# ITC Deer Park tank farm fire

`itc-deer-park-2019` · industrial · started 2019-03-17 · confidence medium

A pump failure started a fire that destroyed 15 storage tanks and closed part of the Houston Ship Channel.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $189M | $189M | $321M |
| Loss to society | $189M | $189M | $321M |
| Loss to those harmed, lives and injuries priced | $189M | $189M | $321M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Damage to the tank farm: property_damage | 188.9 | 188.9 | 321.1 | 1 | adopted |
| 2 | Closed ship channel and lost storage: business_interruption | not measured | not measured | not measured | 0.5 |  |

### 1. Damage to the tank farm

The company's estimate of more than $150M (Chemical Safety Board, 2023). It is also the low value, because the source says more than this. High is the standard range for a published estimate.

| | Formula | Gives | Stored, USD of 2019 |
|---|---|---|---|
| low | `company_estimate` | 150,000,000 | 150,000,000 |
| central | `company_estimate` | 150,000,000 | 150,000,000 |
| high | `company_estimate*range_estimate_high` | 255,000,000 | 255,000,000 |

To 2025 US dollars: multiply by 1.2593 (US consumer prices).

### 2. Closed ship channel and lost storage

Closure of part of the Houston Ship Channel for about three days and lost tank storage for months. No figure was found.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `company_estimate` | 150,000,000 | USD | [US Chemical Safety Board, final report, July 2023](https://www.csb.gov/assets/1/20/itc_report_-_final_(july_6,_2023).pdf) “exceeded $150 million” The company's estimate. The source says more than this amount. |

Standard values from `data/cost_model.toml`: `range_estimate_high` = 1.7.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Closed ship channel and lost storage | Leave it blank | Part of the channel was closed for about three days and storage was lost for months. No figure was found. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). CSB

Serious injuries: 0 / 0 / 0 (low / central / high). CSB

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [US Chemical Safety Board](https://www.csb.gov/assets/1/20/itc_report_-_final_(july_6,_2023).pdf) | direct_damage | USD 150,000,000 (2019) | Company property damage estimate |
