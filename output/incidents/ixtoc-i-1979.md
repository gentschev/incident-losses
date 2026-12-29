# Ixtoc I blowout

`ixtoc-i-1979` · environmental · started 1979-06-03 · confidence medium

An exploratory well blew out and flowed for about nine months.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $1.95B | $1.95B | $2.73B |
| Loss to society | $1.95B | $1.95B | $2.73B |
| Loss to those harmed, lives and injuries priced | $1.95B | $1.95B | $2.73B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Oil, rig, capping and clean-up: other_loss | 1,945.5 | 1,945.5 | 2,734.7 | 1 | adopted |

### 1. Oil, rig, capping and clean-up

Lost oil, rig, capping of the well and clean-up. High is a judgement for damage to fisheries that was not measured.

| | Formula | Gives | Stored, USD of 1980 |
|---|---|---|---|
| low | `direct_cost` | 498,000,000 | 498,000,000 |
| central | `direct_cost` | 498,000,000 | 498,000,000 |
| high | `cost_high` | 700,000,000 | 700,000,000 |

To 2025 US dollars: multiply by 3.9067 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `direct_cost` | 498,000,000 | USD | [US Minerals Management Service study](https://www.govinfo.gov/content/pkg/GOVPUB-I-07090e49bb16b470be3f99f9a287d592/pdf/GOVPUB-I-07090e49bb16b470be3f99f9a287d592.pdf) “totaled approximately 498 million dollars” Lost oil, platform, capping and clean-up. |
| `cost_high` | 700,000,000 | USD | **Our judgement.** Adds damage to fisheries, which was not measured. The size is ours. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Oil, rig, capping and clean-up | Damage to fisheries and nature is only in the high value. | It was not measured. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). none reported

Serious injuries: not known (low / central / high). not sourced

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [US Minerals Management Service study](https://www.govinfo.gov/content/pkg/GOVPUB-I-07090e49bb16b470be3f99f9a287d592/pdf/GOVPUB-I-07090e49bb16b470be3f99f9a287d592.pdf) | direct_damage | USD 498,000,000 (1980) | Lost oil, platform, capping and cleanup |
