# Jack in the Box E. coli outbreak

`jack-in-the-box-ecoli-1993` · product_health · started 1993-01 · confidence medium

Undercooked hamburgers contaminated with E. coli O157:H7 sickened about 700 people, mostly children.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $197M | $260M | $283M |
| Loss to society | $59.9M | $89.1M | $104M |
| Loss to those harmed, lives and injuries priced | $212M | $349M | $595M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Lost profit of the chain: business_interruption | 182.2 | 228.1 | 238.9 | 0.25 | adjusted |
| 2 | Hospital and kidney care: health_care | 3.5 | 5.0 | 8.4 | 1 | calculated |
| 3 | Lawyers and courts: legal_admin | 10.9 | 27.1 | 35.8 | 1 | calculated |
| 4 | Payments for injury and death: death_injury_compensation (beside the loss, not added) | 108.6 | 108.6 | 135.7 | 0 | adopted |

### 1. Lost profit of the chain

Foodmaker's result before tax fell from a profit of $38.7M in 1992 to a loss of $66.2M in 1993, $105M. That includes $44.5M paid to franchise owners for their lost sales and $15M of extra advertising. Low is the standard range for booked costs (0.8 times). High is the $160M company loss given by the US Department of Agriculture less $50M of injury settlements. Other restaurants took most of the customers.

| | Formula | Gives | Stored, USD of 1994 |
|---|---|---|---|
| low | `(profit_1992 + loss_1993) * range_reported_low` | 83,920,000 | 83,900,000 |
| central | `profit_1992 + loss_1993` | 104,900,000 | 105,000,000 |
| high | `company_loss - injury_payments` | 110,000,000 | 110,000,000 |

To 2025 US dollars: multiply by 2.1720 (US consumer prices).

### 2. Hospital and kidney care

41 patients with kidney failure at $31,000 and 130 others in hospital at $5,600 (Frenzen 2005), $2.0M, which is the low value. Plus lifetime kidney treatment at $620,000 for 3.3 percent of the first group, between one and two people (same study). High is the standard range for estimates (1.7 times).

| | Formula | Gives | Stored, USD of 2003 |
|---|---|---|---|
| low | `kidney_patients * cost_kidney + other_patients * cost_other` | 1,998,788 | 2,000,000 |
| central | `kidney_patients * cost_kidney + other_patients * cost_other + kidney_patients * lasting_share * cost_lasting` | 2,837,648 | 2,840,000 |
| high | `(kidney_patients * cost_kidney + other_patients * cost_other + kidney_patients * lasting_share * cost_lasting) * range_estimate_high` | 4,824,002 | 4,820,000 |

To 2025 US dollars: multiply by 1.7501 (US consumer prices).

### 3. Lawyers and courts

A quarter (10 to 33 percent) of about $50M of injury settlements.

| | Formula | Gives | Stored, USD of 1994 |
|---|---|---|---|
| low | `injury_payments * legal_injury_low` | 5,000,000 | 5,000,000 |
| central | `injury_payments * legal_injury_central` | 12,500,000 | 12,500,000 |
| high | `injury_payments * legal_injury_high` | 16,500,000 | 16,500,000 |

To 2025 US dollars: multiply by 2.1720 (US consumer prices).

### 4. Payments for injury and death

Injury and death settlements of more than $50M (US Department of Agriculture). Low is this sum. High is the standard range for booked costs (1.25 times).

| | Formula | Gives | Stored, USD of 1994 |
|---|---|---|---|
| low | `injury_payments` | 50,000,000 | 50,000,000 |
| central | `injury_payments` | 50,000,000 | 50,000,000 |
| high | `injury_payments * range_reported_high` | 62,500,000 | 62,500,000 |

To 2025 US dollars: multiply by 2.1720 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `profit_1992` | 38,700,000 | USD | [Foodmaker, Form 10-K 1994](https://www.sec.gov/Archives/edgar/data/807882/000080788294000031/0000807882-94-000031.txt) Before tax. |
| `loss_1993` | 66,200,000 | USD | [Foodmaker, Form 10-K 1994](https://www.sec.gov/Archives/edgar/data/807882/000080788294000031/0000807882-94-000031.txt) Before tax. |
| `company_loss` | 160,000,000 | USD of 1994 | [US Department of Agriculture, Economic Research Service](https://ers.usda.gov/sites/default/files/_laserfiche/publications/41634/18038_aer831d.pdf) “the Jack in the Box company lost approximately $160 million in reduced sales and other costs” Over 18 months. |
| `injury_payments` | 50,000,000 | USD of 1994 | [US Department of Agriculture, Economic Research Service](https://ers.usda.gov/sites/default/files/_laserfiche/publications/41634/18038_aer831d.pdf) More than $50M. |
| `kidney_patients` | 41 | people | [Marler Clark (law firm)](https://marlerclark.com/news_events/jack-in-the-box-e-coli-outbreak-western-states) “144 people were hospitalized; 30 developed HUS” Sum of four states: Washington 30, Idaho 1, California 7, Nevada 3. |
| `other_patients` | 130 | people | [Marler Clark (law firm)](https://marlerclark.com/news_events/jack-in-the-box-e-coli-outbreak-western-states) 171 people in hospital in the four states (144, 4, 14 and 9) less the 41. |
| `cost_kidney` | 30,998 | USD of 2003 a patient | [Frenzen, Drake and Angulo 2005](https://doi.org/10.4315/0362-028x-68.12.2623) |
| `cost_other` | 5,599 | USD of 2003 a patient | [Frenzen, Drake and Angulo 2005](https://doi.org/10.4315/0362-028x-68.12.2623) |
| `lasting_share` | 0.033 | share of kidney patients | [Frenzen, Drake and Angulo 2005](https://doi.org/10.4315/0362-028x-68.12.2623) “the mean proportion of surviving patients who developed ESRD (3.3%)” |
| `cost_lasting` | 620,000 | USD of 2003 a patient | [Frenzen, Drake and Angulo 2005](https://doi.org/10.4315/0362-028x-68.12.2623) Lifetime medical care: $6.2M for 10 patients. |

Standard values from `data/cost_model.toml`: `legal_injury_central` = 0.25, `legal_injury_high` = 0.33, `legal_injury_low` = 0.1, `range_estimate_high` = 1.7, `range_reported_high` = 1.25, `range_reported_low` = 0.8.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Lost profit of the chain | The fall in profit is used, also the $44.5M paid to franchise owners. | Those owners lost sales too. |  |  |

## Lives and injuries

Deaths: 4 / 4 / 4 (low / central / high). USDA Economic Research Service.

Serious injuries: 41 / 171 / 171 (low / central / high). 171 hospitalised, 41 with kidney failure (Marler Clark).

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The regulatory result (E. coli declared an adulterant, new inspection rules) is policy-induced spending and excluded.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [USDA Economic Research Service](https://ers.usda.gov/sites/default/files/_laserfiche/publications/41634/18038_aer831d.pdf) | total_economic | USD 160,000,000 (1994) | Company only: lost sales, recall and legal costs over 18 months, including settlements of over $50M. |
| [Foodmaker, Form 10-K 1994](https://www.sec.gov/Archives/edgar/data/807882/000080788294000031/0000807882-94-000031.txt) | business_interruption | USD 44,500,000 (1993) | Paid to franchise owners for lost sales. The company lost $66.2M before tax in 1993 after a profit of $38.7M in 1992. |
