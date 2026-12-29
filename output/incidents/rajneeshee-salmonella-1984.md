# Rajneeshee salmonella attack

`rajneeshee-salmonella-1984` · terrorism_cbrn · started 1984-08-29 · confidence low

Members of a religious commune contaminated restaurant salad bars with salmonella to keep voters home; it was thought natural for a year.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $2.1M | $5.26M | $13.1M |
| Loss to society | $1.79M | $4.48M | $11.2M |
| Loss to those harmed, lives and injuries priced | $9.62M | $23.3M | $80.2M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Restaurants' lost business: business_interruption | 0.6 | 1.5 | 3.9 | 0.5 | assumed |
| 2 | Medical care: health_care | 0.6 | 1.6 | 3.9 | 1 | calculated |
| 3 | Lost work days: output_loss | 0.2 | 0.6 | 1.5 | 1 | calculated |
| 4 | Outbreak investigation and criminal case: response_cleanup | 0.6 | 1.5 | 3.9 | 1 | assumed |

### 1. Restaurants' lost business

Restaurants: the only figure found is 'hundreds of thousands of dollars' (Wikipedia), which we read as $500,000. Most of those affected later closed. Other places served part of the guests, so the share is 0.5. Low and high are the standard range for an allowance.

| | Formula | Gives | Stored, USD of 1984 |
|---|---|---|---|
| low | `restaurants_loss * range_allowance_low` | 200,000 | 200,000 |
| central | `restaurants_loss` | 500,000 | 500,000 |
| high | `restaurants_loss * range_allowance_high` | 1,250,000 | 1,250,000 |

To 2025 US dollars: multiply by 3.0991 (US consumer prices).

### 2. Medical care

45 people admitted at about $5,000 and 706 mild cases at about $400 each. The unit costs are our assumption. Low and high are the standard range for an allowance.

| | Formula | Gives | Stored, USD of 1984 |
|---|---|---|---|
| low | `(admitted * stay_cost + (people_ill - admitted) * visit_cost) * range_allowance_low` | 202,960 | 203,000 |
| central | `admitted * stay_cost + (people_ill - admitted) * visit_cost` | 507,400 | 507,000 |
| high | `(admitted * stay_cost + (people_ill - admitted) * visit_cost) * range_allowance_high` | 1,268,500 | 1,270,000 |

To 2025 US dollars: multiply by 3.0991 (US consumer prices).

### 3. Lost work days

Three lost days for each of the 751 people who fell ill and had a job, at $140 of output a day. All but the number of people is our assumption. Low and high are the standard range for an allowance.

| | Formula | Gives | Stored, USD of 1984 |
|---|---|---|---|
| low | `people_ill * worker_share * days_lost * day_output * range_allowance_low` | 75,701 | 75,700 |
| central | `people_ill * worker_share * days_lost * day_output` | 189,252 | 189,000 |
| high | `people_ill * worker_share * days_lost * day_output * range_allowance_high` | 473,130 | 473,000 |

To 2025 US dollars: multiply by 3.0991 (US consumer prices).

### 4. Outbreak investigation and criminal case

Outbreak investigation and criminal case. Allowance: 20 people for 100 days at $250. No figure was found. Low and high are the standard range for an allowance.

| | Formula | Gives | Stored, USD of 1984 |
|---|---|---|---|
| low | `investigators * inquiry_days * investigator_cost * range_allowance_low` | 200,000 | 200,000 |
| central | `investigators * inquiry_days * investigator_cost` | 500,000 | 500,000 |
| high | `investigators * inquiry_days * investigator_cost * range_allowance_high` | 1,250,000 | 1,250,000 |

To 2025 US dollars: multiply by 3.0991 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `restaurants_loss` | 500,000 | USD | **Our judgement.** Our reading of the phrase 'hundreds of thousands of dollars' (Wikipedia, https://en.wikipedia.org/wiki/1984_Rajneeshee_bioterror_attack), the only figure found. |
| `people_ill` | 751 | people | [Wikipedia, 1984 Rajneeshee bioterror attack](https://en.wikipedia.org/wiki/1984_Rajneeshee_bioterror_attack) |
| `admitted` | 45 | people | [Wikipedia, 1984 Rajneeshee bioterror attack](https://en.wikipedia.org/wiki/1984_Rajneeshee_bioterror_attack) |
| `stay_cost` | 5,000 | USD a patient | **Our judgement.** About ten days in hospital at $500 a day, near the US average cost of a hospital day at the time. |
| `visit_cost` | 400 | USD a patient | **Our judgement.** Middle of an assumed $300 to $500 for a visit, tests and drugs. |
| `worker_share` | 0.6 | share | **Our judgement.** About the share of people of all ages who had a job. |
| `days_lost` | 3 | days | **Our judgement.** A few days of illness each. |
| `day_output` | 140 | USD a day | **Our judgement.** About US output per worker and working day in 1984. |
| `investigators` | 20 | people | **Our judgement.** Allowance. State and federal health staff and police over several months. |
| `inquiry_days` | 100 | days | **Our judgement.** Allowance. The first outbreak inquiry and the criminal inquiry of 1985. |
| `investigator_cost` | 250 | USD a day | **Our judgement.** Assumed pay and travel. |

Standard values from `data/cost_model.toml`: `range_allowance_high` = 2.5, `range_allowance_low` = 0.4.

## Judgement calls

None recorded beyond the general rules.

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). None.

Serious injuries: 45 / 45 / 45 (low / central / high). 45 hospitalised of 751 infected.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The largest biological attack on US soil by number of people made ill.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Wikipedia (only description of cost found)](https://en.wikipedia.org/wiki/1984_Rajneeshee_bioterror_attack) | business_interruption | USD 500,000 (1984) | Dollar amount worked out by us from the source. The source gives only 'hundreds of thousands of dollars' for restaurants. $500,000 is our reading of that phrase. |
