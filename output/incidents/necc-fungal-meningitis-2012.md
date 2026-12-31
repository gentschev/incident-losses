# New England Compounding Center fungal meningitis

`necc-fungal-meningitis-2012` · product_health · started 2012-05 · confidence low

A Massachusetts pharmacy shipped steroid injections contaminated with mould from unclean rooms to clinics in 20 states.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $94.9M | $192M | $330M |
| Loss to society | $94.9M | $192M | $330M |
| Loss to those harmed, lives and injuries priced | $343M | $791M | $2.32B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Treatment of patients: health_care | 53.6 | 89.3 | 152.0 | 1 | calculated |
| 2 | Lost work of survivors: output_loss | 8.6 | 21.4 | 53.5 | 1 | calculated |
| 3 | Investigation and tracing of patients: response_cleanup | 5.5 | 13.8 | 34.5 | 1 | assumed |
| 4 | Lawyers and court: legal_admin | 27.2 | 67.9 | 89.6 | 1 | calculated |
| 5 | Fund for victims: death_injury_compensation (beside the loss, not added) | 271.7 | 271.7 | 271.7 | 0 | adopted |

### 1. Treatment of patients

753 patients (CDC) at about $86,000 each, the cost of a hospital stay for a serious fungal infection: the middle of $77,000 for Aspergillus and $95,000 for other fungal infections at 2013 prices (two national studies). It is a stand-in: no study priced this outbreak, some patients had a joint infection only, and others had months of drugs and several stays. Low and high are 0.6 and 1.7 times the central amount.

| | Formula | Gives | Stored, USD of 2013 |
|---|---|---|---|
| low | `patients * stay * range_estimate_low` | 38,772,939 | 38,800,000 |
| central | `patients * stay` | 64,621,566 | 64,600,000 |
| high | `patients * stay * range_estimate_high` | 109,856,662 | 110,000,000 |

To 2025 US dollars: multiply by 1.3820 (US consumer prices).

### 2. Lost work of survivors

Lost work of 689 survivors: half of them working (median age 64), one year each, at the average US wage of $44,888. The half and the year are assumed, so the range is wide.

| | Formula | Gives | Stored, USD of 2013 |
|---|---|---|---|
| low | `work * range_allowance_low` | 6,185,566 | 6,190,000 |
| central | `work` | 15,463,916 | 15,500,000 |
| high | `work * range_allowance_high` | 38,659,790 | 38,700,000 |

To 2025 US dollars: multiply by 1.3820 (US consumer prices).

### 3. Investigation and tracing of patients

State and federal investigation and the tracing of 13,534 people who had received the drug. An allowance of $10M, about $740 a person. No total was found.

| | Formula | Gives | Stored, USD of 2013 |
|---|---|---|---|
| low | `tracing * range_allowance_low` | 4,000,000 | 4,000,000 |
| central | `tracing` | 10,000,000 | 10,000,000 |
| high | `tracing * range_allowance_high` | 25,000,000 | 25,000,000 |

To 2025 US dollars: multiply by 1.3820 (US consumer prices).

### 4. Lawyers and court

A quarter (10 to 33 percent) of the $200M fund.

| | Formula | Gives | Stored, USD of 2015 |
|---|---|---|---|
| low | `legal_injury_low * fund` | 20,000,000 | 20,000,000 |
| central | `legal_injury_central * fund` | 50,000,000 | 50,000,000 |
| high | `legal_injury_high * fund` | 66,000,000 | 66,000,000 |

To 2025 US dollars: multiply by 1.3583 (US consumer prices).

### 5. Fund for victims

Bankruptcy fund for victims, from owners, insurers and clinics.

| | Formula | Gives | Stored, USD of 2015 |
|---|---|---|---|
| low | `fund` | 200,000,000 | 200,000,000 |
| central | `fund` | 200,000,000 | 200,000,000 |
| high | `fund` | 200,000,000 | 200,000,000 |

To 2025 US dollars: multiply by 1.3583 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `patients` | 753 | people | [CDC, final count October 2015](https://archive.cdc.gov/www_cdc_gov/hai/outbreaks/meningitis.html) “Case Count: 753” |
| `fund` | 200,000,000 | USD | [CBS News, 2015](https://www.cbsnews.com/news/judge-approves-200-million-settlement-over-meningitis-outbreak/) “will have access to a $200 million compensation fund” |
| `stays_mould` | 14,820 | hospital stays | [CDC authors, Benedict and co-authors 2019](https://stacks.cdc.gov/view/cdc/76446/cdc_76446_DS1.pdf) “Aspergillus infections (n=14,820, total cost $1.2 billion)” Aspergillus, a mould infection of the lungs and other organs. |
| `cost_mould` | 1,200,000,000 | USD of 2017 | [CDC authors, Benedict and co-authors 2019](https://stacks.cdc.gov/view/cdc/76446/cdc_76446_DS1.pdf) “Aspergillus infections (n=14,820, total cost $1.2 billion)” |
| `stays_other` | 23,530 | hospital stays | [Economic Burden of Fungal Diseases in the United States](https://pmc.ncbi.nlm.nih.gov/articles/PMC12281149) ““other and unspecified mycoses” (23,530 hospitalizations, $3.0 billion)” All other fungal infections, including rare moulds. |
| `cost_other` | 3,000,000,000 | USD of 2024 | [Economic Burden of Fungal Diseases in the United States](https://pmc.ncbi.nlm.nih.gov/articles/PMC12281149) ““other and unspecified mycoses” (23,530 hospitalizations, $3.0 billion)” |
| `stay` | 85,819 | USD of 2013 a patient | `mean(cost_mould / stays_mould * cpi(2017, 2013), cost_other / stays_other * cpi(2024, 2013))` Middle of the two costs of a stay. |
| `dead` | 64 | people | [CDC, final count October 2015](https://archive.cdc.gov/www_cdc_gov/hai/outbreaks/meningitis.html) |
| `share_working` | 0.5 | share | **Our judgement.** Half of the patients. Their median age was 64 (https://www.nejm.org/doi/full/10.1056/NEJMoa1213978). |
| `years_off` | 1 | years | **Our judgement.** Treatment took months, and many had relapses. Assumed. |
| `wage_2013` | 44,888 | USD a year | [Social Security Administration, average wage index](https://www.ssa.gov/oact/cola/AWI.html) “2013 \| 44,888.16” US average wage. |
| `work` | 15,463,916 | USD of 2013 | `(patients - dead) * share_working * years_off * wage_2013`  |
| `tracing` | 10,000,000 | USD of 2013 | **Our judgement.** Allowance. About $740 for each of the 13,534 people who had to be found and followed (https://www.nejm.org/doi/full/10.1056/NEJMoa1213978), with the federal and state investigation. Local work was cheap: one health district in Virginia spent $30,413 (https://pmc.ncbi.nlm.nih.gov/articles/PMC5716923). |

Standard values from `data/cost_model.toml`: `legal_injury_central` = 0.25, `legal_injury_high` = 0.33, `legal_injury_low` = 0.1, `range_allowance_high` = 2.5, `range_allowance_low` = 0.4, `range_estimate_high` = 1.7, `range_estimate_low` = 0.6.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Treatment of patients | The cost of a hospital stay for other serious fungal infections stands in for the cost of each patient. | No study of the cost of this outbreak was found. | Use the higher of the two costs of a stay. | +$9.23M |

## Lives and injuries

Deaths: 64 / 64 / not known (low / central / high). 64 deaths (CDC, final count October 2015). Later deaths are not in this count.

Serious injuries: 689 / 689 / 730 (low / central / high). 753 cases less 64 deaths. Infections of the brain lining, spine or joints from a contaminated injection; we take all as needing hospital care

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [CBS News, bankruptcy settlement](https://www.cbsnews.com/news/judge-approves-200-million-settlement-over-meningitis-outbreak/) | settlement_compensation | USD 200,000,000 (2015) | Fund from owners, insurers and clinics. Limited by what they could pay, not by the harm. About 3,300 claimants. |
