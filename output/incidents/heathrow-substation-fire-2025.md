# Heathrow closure after substation fire

`heathrow-substation-fire-2025` · power_infrastructure · started 2025-03-21 · confidence low

A substation fire closed Heathrow for most of a day; about 1,350 flights disrupted.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $65M | $90M | $153M |
| Loss to society | $65M | $90M | $153M |
| Loss to those harmed, lives and injuries priced | $65M | $90M | $153M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Airlines' costs on the day: business_interruption | 65.0 | 90.0 | 153.0 | 1 | adopted |
| 2 | Passengers' time: time_loss (beside the loss, not added) | not measured | not measured | not measured | not known |  |

### 1. Airlines' costs on the day

Forecast for the airlines on the day, $80 million to $100 million (Alton Aviation). It was never updated. Most of it is extra cost for care, rebooking and moved aircraft, so the share is 1. Low is the figure of another expert that day, more than $65 million (AFP). High is the standard range for an estimate.

| | Formula | Gives | Stored, USD of 2025 |
|---|---|---|---|
| low | `expert_floor` | 65,000,000 | 65,000,000 |
| central | `airline_forecast` | 90,000,000 | 90,000,000 |
| high | `airline_forecast * range_estimate_high` | 153,000,000 | 153,000,000 |

To 2025 US dollars: multiply by 1.0000 (US consumer prices).

### 2. Passengers' time

Passengers' time on about 1,350 disrupted flights. No figure was found.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `airline_forecast` | 90,000,000 | USD | [Alton Aviation (Bloomberg)](https://financialpost.com/pmn/business-pmn/london-heathrow-shut-after-fire-in-worst-disruption-in-years) “between $80 million and $100 million” Midpoint of the published $80 million to $100 million. |
| `expert_floor` | 65,000,000 | USD | [Philip Butterworth-Hayes, AFP via France 24](https://www.france24.com/en/live-news/20250321-heathrow-closure-could-cost-millions-disrupt-flights-for-days) “certainly more than 50 million pounds ($65 million)” |

Standard values from `data/cost_model.toml`: `range_estimate_high` = 1.7.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Airlines' costs on the day | A same-day forecast is used and counted in full. | It was never updated. Most of it is extra cost, not lost sales. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). none reported

Serious injuries: 0 / 0 / 0 (low / central / high). Set to 0: the airport was closed and no source read reports anyone hurt.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Alton Aviation (Bloomberg)](https://financialpost.com/pmn/business-pmn/london-heathrow-shut-after-fire-in-worst-disruption-in-years) | business_interruption | USD 90,000,000 (2025) | Same-day forecast. |
| [Butterworth-Hayes (AFP)](https://www.france24.com/en/live-news/20250321-heathrow-closure-could-cost-millions-disrupt-flights-for-days) | business_interruption | GBP 50,000,000 (2025) | Same-day expert view. |
