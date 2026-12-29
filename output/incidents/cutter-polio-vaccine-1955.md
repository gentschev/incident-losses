# Cutter polio vaccine

`cutter-polio-vaccine-1955` · biological · started 1955-04 · confidence low

Batches of Salk vaccine made by Cutter Laboratories contained live poliovirus because inactivation and testing failed.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $118M | $251M | $543M |
| Loss to society | $118M | $251M | $543M |
| Loss to those harmed, lives and injuries priced | $166M | $381M | $1.07B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Treatment of paralysed people: health_care | 53.7 | 89.5 | 187.9 | 1 | calculated |
| 2 | Lower lifetime earnings: output_loss | 24.0 | 60.1 | 150.3 | 1 | assumed |
| 3 | Halt, recall and new tests: response_cleanup | 24.0 | 60.1 | 150.3 | 1 | assumed |
| 4 | Lawyers and court: legal_admin | 16.4 | 41.1 | 54.2 | 1 | calculated |
| 5 | Payments to victims: death_injury_compensation (beside the loss, not added) | 54.8 | 164.3 | 279.3 | 0 | calculated |

### 1. Treatment of paralysed people

200 people paralysed times $250,000 of lifetime treatment, the lower bound in Thompson and Duintjer Tebbens 2006, since care in the 1950s was cheaper. High is their best estimate of $524,118. Low is 0.6 times the central amount.

| | Formula | Gives | Stored, USD of 2002 |
|---|---|---|---|
| low | `paralysed * treatment_lower * range_estimate_low` | 30,000,000 | 30,000,000 |
| central | `paralysed * treatment_lower` | 50,000,000 | 50,000,000 |
| high | `paralysed * treatment_best` | 104,823,600 | 105,000,000 |

To 2025 US dollars: multiply by 1.7898 (US consumer prices).

### 2. Lower lifetime earnings

Lower lifetime earnings of 200 paralysed people, mostly children: a quarter of $4,000 a year over 25 discounted years. The quarter and the years are assumed, so the range is wide.

| | Formula | Gives | Stored, USD of 1955 |
|---|---|---|---|
| low | `paralysed * earnings_lost_share * earnings_year * working_years * range_allowance_low` | 2,000,000 | 2,000,000 |
| central | `paralysed * earnings_lost_share * earnings_year * working_years` | 5,000,000 | 5,000,000 |
| high | `paralysed * earnings_lost_share * earnings_year * working_years * range_allowance_high` | 12,500,000 | 12,500,000 |

To 2025 US dollars: multiply by 12.0240 (US consumer prices).

### 3. Halt, recall and new tests

National halt of the programme for about a week, recall of the vaccine and new tests. An allowance of $5M, about a dollar for each dose that was held back, with the recall. No cost was found.

| | Formula | Gives | Stored, USD of 1955 |
|---|---|---|---|
| low | `response * range_allowance_low` | 2,000,000 | 2,000,000 |
| central | `response` | 5,000,000 | 5,000,000 |
| high | `response * range_allowance_high` | 12,500,000 | 12,500,000 |

To 2025 US dollars: multiply by 12.0240 (US consumer prices).

### 4. Lawyers and court

A quarter (10 to 33 percent) of about $14.7M of payments.

| | Formula | Gives | Stored, USD of 1958 |
|---|---|---|---|
| low | `legal_injury_low * payments` | 1,473,000 | 1,473,000 |
| central | `legal_injury_central * payments` | 3,682,500 | 3,682,000 |
| high | `legal_injury_high * payments` | 4,860,900 | 4,861,000 |

To 2025 US dollars: multiply by 11.1561 (US consumer prices).

### 5. Payments to victims

200 paralysis cases times $73,650, half of the verdict for two children in Gottsdanker. Low assumes that the other cases settled at a third of that. High is 1.7 times the central amount. No total was found.

| | Formula | Gives | Stored, USD of 1958 |
|---|---|---|---|
| low | `payments * settle_share_low` | 4,910,000 | 4,910,000 |
| central | `payments` | 14,730,000 | 14,730,000 |
| high | `payments * range_estimate_high` | 25,041,000 | 25,040,000 |

To 2025 US dollars: multiply by 11.1561 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `paralysed` | 200 | people | [Offit, The Cutter Incident, in a review by Publishers Weekly](https://www.publishersweekly.com/9780300108644) “40,000 children became ill, 200 were permanently paralyzed, 10 died” Other accounts give 164. |
| `treatment_lower` | 250,000 | USD of 2002 a case | [Thompson and Duintjer Tebbens 2006, Risk Analysis](https://onlinelibrary.wiley.com/doi/full/10.1111/j.1539-6924.2006.00831.x) “Average treatment cost per paralytic polio case (US$2002) \| 250,000 \| 524,118 \| 1,500,000” Their lower bound, because care in the 1950s was cheaper. |
| `treatment_best` | 524,118 | USD of 2002 a case | [Thompson and Duintjer Tebbens 2006, Risk Analysis](https://onlinelibrary.wiley.com/doi/full/10.1111/j.1539-6924.2006.00831.x) Their best estimate, for the high case. |
| `earnings_lost_share` | 0.25 | share | **Our judgement.** Assumed. The basis says only that they were mostly children. |
| `earnings_year` | 4,000 | USD of 1955 a year | **Our judgement.** A round yearly wage over a working life that began in the 1960s and 1970s, at the prices of 1955. The average US wage was $3,301 in 1955 (Social Security Administration, https://www.ssa.gov/oact/cola/AWI.html) and rose faster than prices for the next twenty years. |
| `working_years` | 25 | discounted years | **Our judgement.** Assumed. |
| `verdict_two` | 147,300 | USD of 1958 | [Gottsdanker v. Cutter Laboratories, California Court of Appeal](https://law.justia.com/cases/california/court-of-appeal/2d/182/602.html) “a total of $139,000, and for their parents for $8,300 in special damages” For two children, so $73,650 a case. |
| `settle_share_low` | 0.333333 | share | **Our judgement.** Low assumes that the other cases settled at a third of the verdict. |
| `response` | 5,000,000 | USD of 1955 | **Our judgement.** Allowance. A national halt of about a week, recall and new tests. About five million doses had gone out and the makers held back 3.9 million more (https://en.wikipedia.org/wiki/Bernice_E._Eddy), so $5M is about a dollar a dose for those held back, with the recall. |
| `payments` | 14,730,000 | USD of 1958 | `paralysed * verdict_two / 2` Half of the verdict for two children, times the number of paralysed people. No total was found. |

Standard values from `data/cost_model.toml`: `legal_injury_central` = 0.25, `legal_injury_high` = 0.33, `legal_injury_low` = 0.1, `range_allowance_high` = 2.5, `range_allowance_low` = 0.4, `range_estimate_high` = 1.7, `range_estimate_low` = 0.6.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Treatment of paralysed people | The lower bound of the study is the central case. | Care in the 1950s was cheaper than the care the study prices. | Use the best estimate of the study. | +$98.1M |
| Payments to victims | One verdict for two children stands for all 200 cases. | No total of the payments was found. |  |  |

## Lives and injuries

Deaths: 10 / 10 / 10 (low / central / high). Offit, via Publishers Weekly review: 40,000 ill, 200 permanently paralysed, 10 died.

Serious injuries: 164 / 200 / 260 (low / central / high). 200 permanently paralysed (Offit); other accounts give 51 among recipients and 113 among contacts, or 164.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The lasting effect was strict liability for vaccine makers and tighter federal control.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Gottsdanker v. Cutter Laboratories, California Court of Appeal](https://law.justia.com/cases/california/court-of-appeal/2d/182/602.html) | settlement_compensation | USD 147,300 (1958) | Jury verdict for two paralysed children: $139,000 plus $8,300 for parents' expenses. Used below as a price per case. |
| [Thompson and Duintjer Tebbens, Risk Analysis](https://onlinelibrary.wiley.com/doi/full/10.1111/j.1539-6924.2006.00831.x) | health | USD 524,118 (2002) | Treatment of one paralytic polio case. |
