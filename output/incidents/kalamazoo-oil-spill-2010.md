# Enbridge Kalamazoo River oil spill

`kalamazoo-oil-spill-2010` · environmental · started 2010-07-25 · confidence high

A pipeline ruptured and the control room restarted it twice before recognising the leak.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $1.65B | $1.65B | $1.65B |
| Loss to society | $1.65B | $1.65B | $1.65B |
| Loss to those harmed, lives and injuries priced | $1.65B | $1.65B | $1.65B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Clean-up: response_cleanup | 1,645.5 | 1,645.5 | 1,645.5 | 1 | adopted |

### 1. Clean-up

Clean-up cost reported by Enbridge, $1.21B.

| | Formula | Gives | Stored, USD of 2014 |
|---|---|---|---|
| low | `cleanup` | 1,210,000,000 | 1,210,000,000 |
| central | `cleanup` | 1,210,000,000 | 1,210,000,000 |
| high | `cleanup` | 1,210,000,000 | 1,210,000,000 |

To 2025 US dollars: multiply by 1.3599 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `cleanup` | 1,210,000,000 | USD | [MLive, from a filing of Enbridge, November 2014](https://www.mlive.com/news/grand-rapids/2014/11/2010_oil_spill_cost_enbridge_1.html) “$1.21 billion” |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Clean-up | The $110M of prevention that a settlement required is left out. | It protects against later spills. |  |  |
| the whole record | No range is given. | The company booked the cost. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). none

Serious injuries: not known (low / central / high). not sourced

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [MLive citing Enbridge SEC filing](https://www.mlive.com/news/grand-rapids/2014/11/2010_oil_spill_cost_enbridge_1.html) | response_cleanup | USD 1,210,000,000 (2014) | Total cleanup cost |
| [US EPA](https://www.epa.gov/archive/epa/newsreleases/united-states-enbridge-reach-177-million-settlement-after-2010-oil-spills-michigan-and.html) | mitigation_post | USD 110,000,000 (2016) | Required prevention spending |
