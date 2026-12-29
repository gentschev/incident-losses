# Hawks Nest tunnel silicosis disaster

`hawks-nest-1930` · industrial · started 1930 · confidence low

Tunnel workers drilling silica without protection developed acute silicosis.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | no figure | no figure | no figure |
| Loss to society | no figure | no figure | no figure |
| Loss to those harmed, lives and injuries priced | $992M | $3.85B | $14.2B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Settlement with some workers: death_injury_compensation (beside the loss, not added) | 5.0 | 5.0 | 5.0 | 0 | adopted |
| 2 | Medical care for silicosis: health_care | not measured | not measured | not measured | 1 |  |

### 1. Settlement with some workers

Settlement only; badly understates harm

| | Formula | Gives | Stored, USD of 1933 |
|---|---|---|---|
| low | `settlement` | 200,000 | 200,000 |
| central | `settlement` | 200,000 | 200,000 |
| high | `settlement` | 200,000 | 200,000 |

To 2025 US dollars: multiply by 24.8931 (US consumer prices).

### 2. Medical care for silicosis

Medical care for hundreds of men with silicosis. No figure was found.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `settlement` | 200,000 | USD | [West Virginia Encyclopedia](https://wvencyclopedia.org/entries/313) “$200,000” One early settlement. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Settlement with some workers | Record the one settlement that was found | The basis says that it badly understates the harm. No other figure was found. |  |  |

## Lives and injuries

Deaths: 476 / 764 / 1000 (low / central / high). e-WV 476 to about 1,000; NPS at least 764

Serious injuries: not known (low / central / high). not sourced

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [e-WV West Virginia Encyclopedia](https://wvencyclopedia.org/entries/313) | settlement_compensation | USD 200,000 (1933) | One early settlement |
