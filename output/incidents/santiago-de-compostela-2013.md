# Santiago de Compostela derailment

`santiago-de-compostela-2013` · transport · started 2013-07-24 · confidence low

A train took a curve at more than twice the limit; no automatic protection at that point.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $28.8M | $52.9M | $82.9M |
| Loss to society | $28.8M | $52.9M | $82.9M |
| Loss to those harmed, lives and injuries priced | $215M | $513M | $1.43B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Train and track: property_damage | 22.7 | 37.4 | 42.8 | 1 | calculated |
| 2 | Rescue, clearing and inquiries: response_cleanup | 3.7 | 9.2 | 22.9 | 1 | assumed |
| 3 | Lost service: business_interruption | 2.2 | 5.5 | 13.7 | 1 | calculated |
| 4 | Court-ordered compensation: death_injury_compensation (beside the loss, not added) | 27.8 | 27.8 | 34.7 | 0 | adopted |
| 5 | Lawyers and administration: legal_admin | 0.3 | 0.8 | 3.5 | 1 | calculated |

### 1. Train and track

Train of the S-130 class at EUR 16.7M plus conversion to S-730 at EUR 5.2M (EUR 78M for 15 trains) = EUR 21.9M new. It was about four years old; on a life of 30 years EUR 19M is left. Plus EUR 1.4M of track. Low is half of the new price, high the new price, both with the track.

| | Formula | Gives | Stored, EUR of 2013 |
|---|---|---|---|
| low | `(train_new + conversion) * low_part + track` | 12,350,000 | 12,350,000 |
| central | `(train_new + conversion) * (1 - train_age / train_life) + track` | 20,380,000 | 20,400,000 |
| high | `(train_new + conversion) + track` | 23,300,000 | 23,300,000 |

To 2025 US dollars: divide by 0.7529 EUR for a dollar, then multiply by 1.3820 (US consumer prices).

### 2. Rescue, clearing and inquiries

Rescue, cranes, clearing the line and more than ten years of technical and court inquiries. No published total was found; EUR 5M is our allowance. Low and high are the standard range for an amount that rests on our own assumption (0.4 and 2.5 times).

| | Formula | Gives | Stored, EUR of 2013 |
|---|---|---|---|
| low | `(rescue_central) * range_allowance_low` | 2,000,000 | 2,000,000 |
| central | `rescue_central` | 5,000,000 | 5,000,000 |
| high | `(rescue_central) * range_allowance_high` | 12,500,000 | 12,500,000 |

To 2025 US dollars: divide by 0.7529 EUR for a dollar, then multiply by 1.3820 (US consumer prices).

### 3. Lost service

One of 15 hybrid trains missing for a year. At 10% a year for capital, a EUR 22M train costs EUR 2.2M a year. A few days of closure are added as our allowance, EUR 0.8M. No published figure was found. Low and high are the standard range for an amount that rests on our own assumption (0.4 and 2.5 times). It is the cost of a train that could not run, so the share is 1.

| | Formula | Gives | Stored, EUR of 2013 |
|---|---|---|---|
| low | `((train_new + conversion) * capital_rate * idle_years + closure) * range_allowance_low` | 1,196,000 | 1,200,000 |
| central | `(train_new + conversion) * capital_rate * idle_years + closure` | 2,990,000 | 2,990,000 |
| high | `((train_new + conversion) * capital_rate * idle_years + closure) * range_allowance_high` | 7,475,000 | 7,480,000 |

To 2025 US dollars: divide by 0.7529 EUR for a dollar, then multiply by 1.3820 (US consumer prices).

### 4. Court-ordered compensation

Court-ordered compensation of more than EUR 25M, which is central and low. High adds a quarter, the standard for reported amounts.

| | Formula | Gives | Stored, EUR of 2024 |
|---|---|---|---|
| low | `court_compensation` | 25,000,000 | 25,000,000 |
| central | `court_compensation` | 25,000,000 | 25,000,000 |
| high | `court_compensation * range_reported_high` | 31,250,000 | 31,200,000 |

To 2025 US dollars: divide by 0.9239 EUR for a dollar, then multiply by 1.0263 (US consumer prices).

### 5. Lawyers and administration

Lawyers and administration: 3 percent (1 to 10) of the payments to victims, the rate for settlements outside US injury suits.

| | Formula | Gives | Stored, EUR of 2024 |
|---|---|---|---|
| low | `(court_compensation) * legal_other_low` | 250,000 | 250,000 |
| central | `(payments_central) * legal_other_central` | 750,000 | 750,000 |
| high | `(payments_high) * legal_other_high` | 3,125,000 | 3,120,000 |

To 2025 US dollars: divide by 0.9239 EUR for a dollar, then multiply by 1.0263 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `rescue_central` | 5,000,000 | EUR | **Our judgement.** Allowance. Rescue of more than 200 people, cranes, clearing the line and more than ten years of technical and court inquiries. About the same as an average US air accident investigation. |
| `court_compensation` | 25,000,000 | EUR | [International Railway Journal, 2024](https://www.railjournal.com/regions/europe/prison-sentences-issued-over-2013-derailment-at-santiago-de-compostela/) “Over €25m in compensation to be paid” Court-ordered compensation. |
| `payments_central` | 25,000,000 | EUR | `court_compensation` Payments, central case. |
| `payments_high` | 31,250,000 | EUR | `court_compensation * range_reported_high` Payments, high case. |
| `train_new` | 16,700,000 | EUR | **Our judgement.** Price of a train of the S-130 class, as given in the basis. The pages are in the record notes. |
| `conversion` | 5,200,000 | EUR | **Our judgement.** Conversion to a hybrid train: 78 million euros for 15 trains. |
| `train_age` | 4 | years | **Our judgement.** Built around 2009. |
| `train_life` | 30 | years | **Our judgement.** Usual life of a train. |
| `track` | 1,400,000 | EUR | **Our judgement.** Track and equipment, as given in the basis. |
| `low_part` | 0.5 | share | **Our judgement.** Low case: half of the new price. |
| `capital_rate` | 0.1 | a year | **Our judgement.** Yearly cost of owning a train, as a share of its price. |
| `idle_years` | 1 | years | **Our judgement.** One train missing until the timetable was changed. |
| `closure` | 800,000 | EUR | **Our judgement.** Allowance. A few days without trains on one line: buses and refunds. |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01, `range_allowance_high` = 2.5, `range_allowance_low` = 0.4, `range_reported_high` = 1.25.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Train and track | The train is valued at new price less wear. | Value just before the loss. The video and operator pages behind the unit prices are in the record notes. |  |  |

## Lives and injuries

Deaths: 78 / 80 / 80 (low / central / high). sources give 78-80

Serious injuries: 143 / 143 / 143 (low / central / high). court case

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Unit prices used in the build-up: https://www.youtube.com/watch?v=lv34j60lkiE, https://grupo.renfe.com/es/es/conoce-renfe/nuestros-trenes/s-730-dual.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [International Railway Journal](https://www.railjournal.com/regions/europe/prison-sentences-issued-over-2013-derailment-at-santiago-de-compostela/) | settlement_compensation | EUR 25,000,000 (2024) | Court-ordered compensation. |
