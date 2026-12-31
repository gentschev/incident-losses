# Philips sleep apnoea device recall

`philips-cpap-recall-2021` · product_health · started 2021-06-14 · confidence medium

Sound-dampening foam in more than 5 million breathing machines could break down and be inhaled; replacement took years.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $2.04B | $3.4B | $4.31B |
| Loss to society | $1.79B | $3.07B | $3.9B |
| Loss to those harmed, lives and injuries priced | $2.04B | $3.4B | $12.3B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Repair, replacement and recall costs: response_cleanup | 1,416.6 | 2,444.8 | 3,050.3 | 1 | calculated |
| 2 | Users who had to buy another machine: victim_financial_loss | 506.1 | 656.9 | 821.4 | 0.5 | adopted |
| 3 | Lost margin on stopped sales: business_interruption | not measured | not measured | not measured | 0.25 |  |
| 4 | Lawyers and courts: legal_admin | 118.9 | 301.0 | 436.6 | 1 | calculated |
| 5 | Settlement of injury claims: death_injury_compensation (beside the loss, not added) | 1,103.3 | 1,128.9 | 1,128.9 | 0 | adopted |

### 1. Repair, replacement and recall costs

Philips 2021 to 2024: 1,239M euros added to the provision for repair and replacement, 94M spent directly in 2021, running costs of the recall 567M, and stock, contracts and assets written off under the US consent decree 236M (annual reports and Form 20-F 2024). Low is the provision alone. High is the standard range for booked costs (1.25 times), since the work went on after 2024.

| | Formula | Gives | Stored, EUR of 2023 |
|---|---|---|---|
| low | `added_2021 + added_2022 + added_2023 + added_2024` | 1,239,000,000 | 1,240,000,000 |
| central | `added_2021 + expensed_2021 + added_2022 + added_2023 + added_2024 + running_2022 + running_2023 + running_2024 + (decree_2023 - added_2023) + decree_2024` | 2,136,000,000 | 2,140,000,000 |
| high | `(added_2021 + expensed_2021 + added_2022 + added_2023 + added_2024 + running_2022 + running_2023 + running_2024 + (decree_2023 - added_2023) + decree_2024) * range_reported_high` | 2,670,000,000 | 2,670,000,000 |

To 2025 US dollars: divide by 0.9248 EUR for a dollar, then multiply by 1.0566 (US consumer prices).

### 2. Users who had to buy another machine

Users who bought another machine or went without: the settlement for economic loss stands in, for which Philips set aside 575M euros. Low is the least that the US settlement pays, $479M. High is the standard range for booked costs (1.25 times). Half to society, because a machine bought early keeps part of its value.

| | Formula | Gives | Stored, EUR of 2023 |
|---|---|---|---|
| low | `economic_minimum * fx("EUR", 2023)` | 442,998,149 | 443,000,000 |
| central | `economic_settlement` | 575,000,000 | 575,000,000 |
| high | `economic_settlement * range_reported_high` | 718,750,000 | 719,000,000 |

To 2025 US dollars: divide by 0.9248 EUR for a dollar, then multiply by 1.0566 (US consumer prices).

### 3. Lost margin on stopped sales

Lost margin on sleep and breathing devices, whose US sales were stopped. Philips says sales fell but gives no amount. ResMed took much of the business.

### 4. Lawyers and courts

A quarter (10 to 33 percent) of the $1.1B injury settlement (1,017M euros) plus 3 percent (1 to 10) of the 575M euro settlement for economic loss.

| | Formula | Gives | Stored, EUR of 2024 |
|---|---|---|---|
| low | `injury_settlement * fx("EUR", 2024) * legal_injury_low + economic_settlement * legal_other_low` | 107,377,850 | 107,000,000 |
| central | `injury_settlement * fx("EUR", 2024) * legal_injury_central + economic_settlement * legal_other_central` | 271,319,625 | 271,000,000 |
| high | `injury_settlement * fx("EUR", 2024) * legal_injury_high + economic_settlement * legal_other_high` | 392,871,905 | 393,000,000 |

To 2025 US dollars: divide by 0.9239 EUR for a dollar, then multiply by 1.0263 (US consumer prices).

### 5. Settlement of injury claims

US settlement of injury claims and medical monitoring, April 2024. Harm to users is not established.

| | Formula | Gives | Stored, USD of 2024 |
|---|---|---|---|
| low | `injury_only` | 1,075,000,000 | 1,075,000,000 |
| central | `injury_settlement` | 1,100,000,000 | 1,100,000,000 |
| high | `injury_settlement` | 1,100,000,000 | 1,100,000,000 |

To 2025 US dollars: multiply by 1.0263 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `added_2021` | 719,000,000 | EUR | [Philips, Form 20-F 2021, note on provisions](https://www.sec.gov/Archives/edgar/data/313216/000031321622000008/R27.htm) “2021 Additions 719” Added to the provision for the recall. |
| `expensed_2021` | 94,000,000 | EUR | [Philips, Form 20-F 2021, note on provisions](https://www.sec.gov/Archives/edgar/data/313216/000031321622000008/R27.htm) “expensed as incurred amounted to EUR 94 million for the year ended December 31, 2021” Testing, advisers and regulators. Spent directly, not through the provision. |
| `added_2022` | 250,000,000 | EUR | [Philips, annual report 2022, financial summary](https://www.results.philips.com/app/uploads/2026/04/PhilipsAnnualReport2022-FinancialPerformanceSummary.pdf) “we recorded an additional provision of EUR 250 million” |
| `added_2023` | 240,000,000 | EUR | [Philips, Form 20-F 2024](https://www.sec.gov/Archives/edgar/data/313216/000031321625000009/phg-20241231.htm) “Additions \| 240 \| 30” |
| `added_2024` | 30,000,000 | EUR | [Philips, Form 20-F 2024](https://www.sec.gov/Archives/edgar/data/313216/000031321625000009/phg-20241231.htm) “Additions \| 240 \| 30” |
| `running_2022` | 210,000,000 | EUR | [Philips, Form 20-F 2024](https://www.sec.gov/Archives/edgar/data/313216/000031321625000009/phg-20241231.htm) “EUR 133 million (2023: EUR 224 million, 2022: EUR 210 million)” |
| `running_2023` | 224,000,000 | EUR | [Philips, Form 20-F 2024](https://www.sec.gov/Archives/edgar/data/313216/000031321625000009/phg-20241231.htm) |
| `running_2024` | 133,000,000 | EUR | [Philips, Form 20-F 2024](https://www.sec.gov/Archives/edgar/data/313216/000031321625000009/phg-20241231.htm) |
| `decree_2023` | 363,000,000 | EUR | [Philips, Form 20-F 2023, note on provisions](https://www.sec.gov/Archives/edgar/data/313216/000031321624000003/R25.htm) “the company recorded charges of EUR 363 million in December 2023” Includes the 240M added to the provision, stock 82M, contracts 31M and assets 6M. |
| `decree_2024` | 113,000,000 | EUR | [Philips, Form 20-F 2024](https://www.sec.gov/Archives/edgar/data/313216/000031321625000009/phg-20241231.htm) “Respironics consent decree charges \| 363 \| 113” |
| `economic_settlement` | 575,000,000 | EUR of 2023 | [Philips, first quarter 2024 report](https://www.results.philips.com/app/uploads/2026/04/philips-first-quarter-results-2024-report.pdf) “Q1 2023 included a Respironics litigation provision of EUR 575 million.” |
| `injury_settlement` | 1,100,000,000 | USD of 2024 | [Philips, first quarter 2024 report](https://www.results.philips.com/app/uploads/2026/04/philips-first-quarter-results-2024-report.pdf) “Philips Respironics has agreed to pay a total of USD 1.1 billion” 1,017M euros at the exchange rate of the year. Philips itself books 982M euros, after discounting for time. |
| `injury_only` | 1,075,000,000 | USD of 2024 | [LegalClarity, on the Philips settlements](https://legalclarity.org/philips-technology-settlement-eligibility-and-awards) “$1.075 billion is designated for personal injury claimants” Without $25M for medical monitoring. |
| `economic_minimum` | 479,000,000 | USD of 2023 | [CNN Business, September 2023](https://www.cnn.com/2023/09/08/business/philips-cpap-recall-settlement) “agreed to pay at least $479 million in a settlement” The least that the US settlement pays. |

Standard values from `data/cost_model.toml`: `legal_injury_central` = 0.25, `legal_injury_high` = 0.33, `legal_injury_low` = 0.1, `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01, `range_reported_high` = 1.25.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Repair, replacement and recall costs | Stock, contracts and assets written off under the US consent decree count as loss. | They are goods and agreements that the recall made worthless. | Leave them out. | −$270M |
| Users who had to buy another machine | The settlement stands in for the loss of users. | No measure of what they spent was found. | The sum that a survey of users would give. | not worked out |
| Lost margin on stopped sales | The row has no amount. | Philips says that sales fell but gives no amount. | Lost sales of the sleep business times a margin. | not worked out |
| Settlement of injury claims | No medical cost is counted. | Harm to users is not established. | A row for care without an amount. | not worked out |
| Users who had to buy another machine | Half of it is a loss to society. | A machine bought early keeps part of its value. |  |  |
| Repair, replacement and recall costs | The 30M euros added to the provision in 2024 are counted beside the 113M decree charge of that year. | Philips lists them apart. In 2023 the decree charge contained the amount added to the provision, so up to 30M may be counted twice. | Take them off. | −$34.3M |

## Lives and injuries

Deaths: 0 / not known / 561 (low / central / high). 561 death reports to the FDA linked to the foam, which the FDA says cannot establish cause. Later testing by the company found little hazard.

Serious injuries: not known (low / central / high). Unknown. About 58,000 US claimants; harm from the foam is not established.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Philips' share price fall is not a loss to society and is not recorded. Lost profit on stopped sales has no amount.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Philips Q1 2024 report, injury settlement](https://www.results.philips.com/app/uploads/2026/04/philips-first-quarter-results-2024-report.pdf) | settlement_compensation | USD 1,100,000,000 (2024) | US personal injury and medical monitoring. Partly paid by insurers (540M euros, a transfer). |
| [Philips Q1 2024 report, economic loss settlement](https://www.results.philips.com/app/uploads/2026/04/philips-first-quarter-results-2024-report.pdf) | settlement_compensation | EUR 575,000,000 (2023) | Provision for users who paid for the devices. |
| [Philips, annual report 2023](https://www.results.philips.com/app/uploads/2026/04/PhilipsFullAnnualReport2023-English.pdf) | response_cleanup | EUR 363,000,000 (2023) | Charges for the US consent decree booked in 2023: provision 240M, stock 82M, contracts 31M, assets 6M. |
