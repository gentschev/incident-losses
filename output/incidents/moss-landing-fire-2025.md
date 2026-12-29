# Moss Landing battery storage fire

`moss-landing-fire-2025` · power_infrastructure · started 2025-01-16 · confidence medium

A fire destroyed a large grid battery building and led to evacuations.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $575M | $575M | $1.04B |
| Loss to society | $575M | $575M | $1.04B |
| Loss to those harmed, lives and injuries priced | $575M | $575M | $1.04B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Battery building written off: property_damage | 400.0 | 400.0 | 824.0 | 1 | adopted |
| 2 | Clean-up and remediation: response_cleanup | 175.0 | 175.0 | 219.0 | 1 | adopted |

### 1. Battery building written off

Write-off of the battery building at book value, which is after depreciation (Vistra annual report, SEC filing). High adds the two neighbouring battery buildings, which did not burn: $155 million for the one that the company will not restart and $269 million for the one whose restart is uncertain.

| | Formula | Gives | Stored, USD of 2025 |
|---|---|---|---|
| low | `writeoff` | 400,000,000 | 400,000,000 |
| central | `writeoff` | 400,000,000 | 400,000,000 |
| high | `writeoff + impairment_100 + impairment_350` | 824,000,000 | 824,000,000 |

To 2025 US dollars: multiply by 1.0000 (US consumer prices).

### 2. Clean-up and remediation

The company's estimate of the clean-up cost (Vistra, third quarter 2026). It has grown by $65 million in 2026, so high adds a quarter, the standard for reported costs.

| | Formula | Gives | Stored, USD of 2025 |
|---|---|---|---|
| low | `remediation` | 175,000,000 | 175,000,000 |
| central | `remediation` | 175,000,000 | 175,000,000 |
| high | `remediation * range_reported_high` | 218,750,000 | 219,000,000 |

To 2025 US dollars: multiply by 1.0000 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `writeoff` | 400,000,000 | USD | [Vistra 10-K (SEC)](https://www.sec.gov/Archives/edgar/data/1692819/000169281926000006/R19.htm) “wrote-off the net book value of Moss Landing 300 of approximately $400 million” Net book value written off. |
| `remediation` | 175,000,000 | USD | [Vistra 10-Q, third quarter 2026](https://www.sec.gov/Archives/edgar/data/1692819/000169281926000025/R16.htm) “Total costs are currently estimated at approximately $175 million” Includes a $65 million increase in 2026. |
| `impairment_100` | 155,000,000 | USD | [Vistra 10-Q, third quarter 2026](https://www.sec.gov/Archives/edgar/data/1692819/000169281926000025/R16.htm) “determined not to return the Moss Landing 100 MW battery facility to service and recognized an impairment loss of approximately $155 million” |
| `impairment_350` | 269,000,000 | USD | [Vistra 10-Q, third quarter 2026](https://www.sec.gov/Archives/edgar/data/1692819/000169281926000025/R16.htm) “an impairment charge of approximately $269 million during the three months ended September 30, 2026” The restart of this building is uncertain. |

Standard values from `data/cost_model.toml`: `range_reported_high` = 1.25.

## Judgement calls

None recorded beyond the general rules.

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). none

Serious injuries: 0 / 0 / 0 (low / central / high). Set to 0: the building was evacuated and no source read reports anyone in hospital.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Vistra 10-K (SEC)](https://www.sec.gov/Archives/edgar/data/1692819/000169281926000006/R19.htm) | direct_damage | USD 400,000,000 (2025) | Asset write-off |
