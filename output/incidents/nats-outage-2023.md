# UK air traffic control flight-plan failure

`nats-outage-2023` · software_it · started 2023-08-28 · confidence high

An unusual flight plan stopped automatic processing, disrupting over 700,000 passengers.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $81.4M | $115M | $153M |
| Loss to society | $81.4M | $115M | $153M |
| Loss to those harmed, lives and injuries priced | $81.4M | $115M | $153M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Airlines' costs: business_interruption | 68.3 | 85.4 | 106.6 | 1 | adopted |
| 2 | Passengers, airports and air traffic company: other_loss | 13.1 | 29.5 | 46.0 | 1 | calculated |

### 1. Airlines' costs

Cost to airlines as estimated by the independent review for the Civil Aviation Authority (November 2024): refunds, care, rebooking and crew. Low and high are the standard range for booked costs.

| | Formula | Gives | Stored, GBP of 2023 |
|---|---|---|---|
| low | `airlines_cost * range_reported_low` | 52,000,000 | 52,000,000 |
| central | `airlines_cost` | 65,000,000 | 65,000,000 |
| high | `airlines_cost * range_reported_high` | 81,250,000 | 81,200,000 |

To 2025 US dollars: divide by 0.8045 GBP for a dollar, then multiply by 1.0566 (US consumer prices).

### 2. Passengers, airports and air traffic company

The rest of the review's total of £75 million to £100 million after the airlines' £65 million: passengers, airports and the air traffic company. Central uses the middle of the total. The review itself was not opened, so part of this may be the value of passengers' time.

| | Formula | Gives | Stored, GBP of 2023 |
|---|---|---|---|
| low | `total_low - airlines_cost` | 10,000,000 | 10,000,000 |
| central | `mean(total_low, total_high) - airlines_cost` | 22,500,000 | 22,500,000 |
| high | `total_high - airlines_cost` | 35,000,000 | 35,000,000 |

To 2025 US dollars: divide by 0.8045 GBP for a dollar, then multiply by 1.0566 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `airlines_cost` | 65,000,000 | GBP | [CAA independent review, final report, via AirAdvisor](https://airadvisor.com/en/statistics/airline-delay-recovery-time) “The panel estimated costs to airlines at about 65 million GBP, and the total at 75 to 100 million GBP.” |
| `total_low` | 75,000,000 | GBP | [CAA independent review](https://www.caa.co.uk/publication/download/23337) “in the region of £75m to £100m” |
| `total_high` | 100,000,000 | GBP | [CAA independent review](https://www.caa.co.uk/publication/download/23337) “in the region of £75m to £100m” |

Standard values from `data/cost_model.toml`: `range_reported_high` = 1.25, `range_reported_low` = 0.8.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Passengers, airports and air traffic company | The rest of the review total is counted. | The review itself was not opened, so part of this may be the value of passengers' time. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in sources opened.

Serious injuries: 0 / 0 / 0 (low / central / high). None reported in sources opened.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [CAA independent review](https://www.caa.co.uk/publication/download/23337) | total_economic | GBP 75,000,000 to 100,000,000 (2023) | Airlines, passengers and others |
| [CAA independent review, final report, via AirAdvisor](https://airadvisor.com/en/statistics/airline-delay-recovery-time) | business_interruption | GBP 65,000,000 (2023) | Airlines' part of the total of £75 million to £100 million. |
