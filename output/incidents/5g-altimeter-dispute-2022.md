# 5G and aircraft altimeters dispute

`5g-altimeter-dispute-2022` · transport · started 2022-01-19 · confidence low

US airlines warned that new 5G signals near airports would force mass cancellations. Carriers limited power near airports, regulators cleared most aircraft within days, and few flights were cancelled.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $1.1M | $7.38M | $49.5M |
| Loss to society | $550,038 | $3.69M | $24.8M |
| Loss to those harmed, lives and injuries priced | $1.1M | $7.38M | $49.5M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Cancelled flights: business_interruption | 1.1 | 7.4 | 49.5 | 0.5 | assumed |

### 1. Cancelled flights

Our estimate: some foreign carriers cancelled US flights for a day or two (AP, Reuters) and American Airlines reported four cancellations. No total was found; taken as 20 to 300 widebody flights at about $50,000 to $150,000 each, or $1 million to $45 million. Central is the geometric mean, $6.7 million. Other airlines carried part of the passengers, so the share is 0.5.

| | Formula | Gives | Stored, USD of 2022 |
|---|---|---|---|
| low | `flights_low * cost_per_flight_low` | 1,000,000 | 1,000,000 |
| central | `geomean(flights_low * cost_per_flight_low, flights_high * cost_per_flight_high)` | 6,708,204 | 6,710,000 |
| high | `flights_high * cost_per_flight_high` | 45,000,000 | 45,000,000 |

To 2025 US dollars: multiply by 1.1001 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `flights_low` | 20 | flights | **Our judgement.** Widebody flights cancelled, low. |
| `flights_high` | 300 | flights | **Our judgement.** Widebody flights cancelled, high. |
| `cost_per_flight_low` | 50,000 | USD a flight | **Our judgement.** Low cost per flight. |
| `cost_per_flight_high` | 150,000 | USD a flight | **Our judgement.** High cost per flight. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Cancelled flights | Only cancellations count, not the forecast yearly cost of landing limits. | Limits were lifted or waived before they applied widely. The airline group forecast was made by one side. | Take the plain average of the two ends. | +$17.9M |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). None attributed

Serious injuries: 0 / 0 / 0 (low / central / high). None attributed

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

EVIDENCE ON WHY: both. The FAA itself said none of the 88 most affected airports would have been open in low visibility on 5 January without agreement, and voluntary limits and equipment approvals raised cleared aircraft from 45% on 16 January to 78% on 20 January. That speed also shows most altimeters were never at risk. Reuters headlined the first day "U.S. airlines report only minor impact from 5G deployment".

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Airlines for America](https://www.airlines.org/wp-content/uploads/2021/12/FINAL-A4A-5G-Impact-Summary-20211215.pdf) | predicted_loss | USD 3,690,000,000 (2019) | Forecast. yearly cost if landing limits applied to 2019 traffic: $1.7B passenger airlines, $0.4B cargo, $1.59B passenger time. The sum is ours. Produced by one side in a dispute, and assumes no buffer zones or cleared equipment. |
| [US Federal Aviation Administration (AD 2021-23-12)](https://www.govinfo.gov/content/pkg/FR-2021-12-09/pdf/2021-26777.pdf) | mitigation_pre | USD 580,890 (2021) | Manual revision for 6,834 aircraft at $85 each. Excludes the operating limits and the later altimeter filter retrofit, whose cost we did not find. |
