# Collins Aerospace airport check-in ransomware

`collins-aerospace-muse-2025` · cyber · started 2025-09-19 · confidence low

Ransomware disabled check-in and boarding software shared by several European airports. At least 217 flights were cancelled and staff wrote boarding passes by hand.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $5.15M | $19.7M | $45.7M |
| Loss to society | $5.15M | $19.7M | $45.7M |
| Loss to those harmed, lives and injuries priced | $5.15M | $19.7M | $45.7M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Airline cancellation and delay costs: business_interruption | 5.2 | 19.7 | 45.7 | 1 | calculated |
| 2 | Passenger time (beside loss): time_loss (beside the loss, not added) | 3.4 | 8.8 | 22.6 | 1 | assumed |

### 1. Airline cancellation and delay costs

217 cancelled flights at Eurocontrol unit costs of 21,000 euros (small aircraft) to 100,000 euros (large aircraft); central takes the geometric mean, 46,000 euros. Added: about 1,000 flights late by 45 minutes on average, both our allowance, at 166 euros a minute. Low counts the cancelled flights only, all as small aircraft. High takes the large aircraft cost and two and a half times the delays. These are extra costs of airlines that nobody could avoid, so the share is 1.

| | Formula | Gives | Stored, EUR of 2025 |
|---|---|---|---|
| low | `cancelled * cancel_low` | 4,557,000 | 4,560,000 |
| central | `cancelled * geomean(cancel_low, cancel_high) + delayed_flights * minutes * delay_minute` | 17,414,189 | 17,400,000 |
| high | `cancelled * cancel_high + delayed_flights * minutes * delay_minute * range_allowance_high` | 40,375,000 | 40,400,000 |

To 2025 US dollars: divide by 0.885 EUR for a dollar, then multiply by 1.0000 (US consumer prices).

### 2. Passenger time (beside loss)

Passengers' time. Assumes 30,000 to 200,000 people delayed by four hours at 25 euros an hour; central takes the geometric mean, about 77,000 people. Shown beside the loss.

| | Formula | Gives | Stored, EUR of 2025 |
|---|---|---|---|
| low | `people_low * hours * hour_value` | 3,000,000 | 3,000,000 |
| central | `geomean(people_low, people_high) * hours * hour_value` | 7,745,967 | 7,750,000 |
| high | `people_high * hours * hour_value` | 20,000,000 | 20,000,000 |

To 2025 US dollars: divide by 0.885 EUR for a dollar, then multiply by 1.0000 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `cancelled` | 217 | flights | [Lawfare, 2025](https://www.lawfaremedia.org/article/lessons-from-the-european-airports-ransomware-attack) “at least 217 canceled flights, thousands of affected passengers” |
| `cancel_low` | 21,000 | EUR a flight | **Our judgement.** Eurocontrol unit cost of a cancelled flight, small aircraft, as given in the basis. No page kept. |
| `cancel_high` | 100,000 | EUR a flight | **Our judgement.** Eurocontrol unit cost of a cancelled flight, large aircraft, as given in the basis. No page kept. |
| `delay_minute` | 166 | EUR a minute | **Our judgement.** Eurocontrol unit cost of a minute of delay, as given in the basis. No page kept. |
| `delayed_flights` | 1,000 | flights | **Our judgement.** Allowance. About 250 departures a day held up over four days at Heathrow, Brussels and Berlin together. |
| `minutes` | 45 | minutes a flight | **Our judgement.** Allowance. Typical delay of a flight checked in by hand. |
| `hours` | 4 | hours a person | **Our judgement.** Allowance. Several hours. |
| `hour_value` | 25 | EUR an hour | **Our judgement.** Rounded value of an hour of leisure and work travel in Europe. |
| `people_low` | 30,000 | people | **Our judgement.** Allowance. About 150 people on each of 200 cancelled flights. |
| `people_high` | 200,000 | people | **Our judgement.** Allowance. The cancelled flights and about 170 people on each of 1,000 delayed flights. |

Standard values from `data/cost_model.toml`: `range_allowance_high` = 2.5.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Airline cancellation and delay costs | All of it is a loss to society. | These are extra costs that nobody could avoid. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in the sources read.

Serious injuries: 0 / 0 / 0 (low / central / high). No serious injuries reported in the sources read.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The parent company told investors the effect was not material.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Microminder Cyber Security](https://www.micromindercs.com/blog/cyberattack-on-heathrow-european-airports) | business_interruption | EUR 1,800,000 (2025) | Airline delay cost for one day at Heathrow, from a vendor blog using Eurocontrol unit costs. Its overall view is a "low-eight-figure" cost for airlines over the first weekend. No official total exists. |
