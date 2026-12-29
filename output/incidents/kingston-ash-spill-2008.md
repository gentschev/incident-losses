# TVA Kingston coal ash spill

`kingston-ash-spill-2008` · environmental · started 2008-12-22 · confidence high

A coal ash pond dike failed, spilling 5.4 million cubic yards onto land and into rivers.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $1.6B | $1.6B | $2B |
| Loss to society | $1.6B | $1.6B | $2B |
| Loss to those harmed, lives and injuries priced | $1.6B | $1.6B | $2B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Clean-up and recovery: response_cleanup | 1,602.0 | 1,602.0 | 2,001.8 | 1 | adopted |

### 1. Clean-up and recovery

Clean-up and recovery cost reported by the Tennessee Valley Authority, $1.178B. The work is finished, so low is equal to central. High is the standard range for reported spending, because costs of later claims and of watching the river are not in the figure.

| | Formula | Gives | Stored, USD of 2014 |
|---|---|---|---|
| low | `cleanup` | 1,178,000,000 | 1,178,000,000 |
| central | `cleanup` | 1,178,000,000 | 1,178,000,000 |
| high | `cleanup * range_reported_high` | 1,472,500,000 | 1,472,000,000 |

To 2025 US dollars: multiply by 1.3599 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `cleanup` | 1,178,000,000 | USD | [POWER magazine, from a fact sheet of the Environmental Protection Agency and the Tennessee Valley Authority](https://www.powermag.com/kingston-coal-ash-spill-cleanup-workers-were-the-unfortunate-losers/) “$1.178 billion” |

Standard values from `data/cost_model.toml`: `range_reported_high` = 1.25.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Clean-up and recovery | The $1.5B to $2B for dry storage at other plants is left out. | It is prevention for the future. |  |  |
| Clean-up and recovery | Illness of clean-up workers is not in the loss. | It is harm to people and no count of cases was used. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). none at the spill; later cleanup-worker illness deaths are alleged and not counted

Serious injuries: not known (low / central / high). not sourced

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [POWER magazine citing EPA/TVA completion fact sheet](https://www.powermag.com/kingston-coal-ash-spill-cleanup-workers-were-the-unfortunate-losers/) | response_cleanup | USD 1,178,000,000 (2014) | Cleanup |
| [AP via Oak Ridger](https://www.oakridger.com/story/news/2013/12/26/tva-to-recoup-150m-for/41443875007/) | mitigation_post | USD 1,500,000,000 to 2,000,000,000 (2013) | Conversion of other TVA wet ash sites to dry storage |
