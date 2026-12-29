# GPS week number rollover

`gps-week-rollover-2019` · software_it · started 2019-04-06 · confidence low

The GPS week counter reset to zero. Most receivers coped. New York City lost its public-safety wireless network for 11 days because firmware had not been updated, and some airliners were delayed.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $1.01M | $2.01M | $4.03M |
| Loss to society | $1.01M | $2.01M | $4.03M |
| Loss to those harmed, lives and injuries priced | $1.01M | $2.01M | $4.03M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | New York City network restoration: response_cleanup | not measured | not measured | not measured | not known |  |
| 2 | Delayed or cancelled flights: business_interruption | 1.0 | 2.0 | 4.0 | 1 | calculated |

### 1. New York City network restoration

New York City restored its public-safety wireless network over 11 days with staff from about 10 agencies. No cost was published; the earlier $2 million was our estimate.

### 2. Delayed or cancelled flights

About 16 delayed or cancelled Boeing 777 and 787 flights (Ars Technica) at an assumed $50,000, $100,000 and $200,000 each. These are the airlines' extra costs, so the share is 1.

| | Formula | Gives | Stored, USD of 2019 |
|---|---|---|---|
| low | `flights * cost_low` | 800,000 | 800,000 |
| central | `flights * cost_central` | 1,600,000 | 1,600,000 |
| high | `flights * cost_high` | 3,200,000 | 3,200,000 |

To 2025 US dollars: multiply by 1.2593 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `flights` | 16 | flights | [Ars Technica, April 2019](https://arstechnica.com/information-technology/2019/04/gps-rollover-apparently-cause-of-multiple-flight-delays-groundings/) The basis says about 16 delayed or cancelled Boeing 777 and 787 flights. |
| `cost_low` | 50,000 | USD a flight | **Our judgement.** Assumed. |
| `cost_central` | 100,000 | USD a flight | **Our judgement.** Assumed. |
| `cost_high` | 200,000 | USD a flight | **Our judgement.** Assumed. |

## Judgement calls

None recorded beyond the general rules.

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). None attributed

Serious injuries: 0 / 0 / 0 (low / central / high). None attributed

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

EVIDENCE ON WHY: mitigation, with a natural comparison. New York failed because it ran outdated firmware although an update was on sale beforehand and a federal warning had gone out in April 2018. The same kind of defect as Y2K, with a visible failure where nothing was done, and even there the harm was modest (traffic lights kept working, inspections continued). No global remediation spending figure was found.
