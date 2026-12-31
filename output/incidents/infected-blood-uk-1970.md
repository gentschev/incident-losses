# UK infected blood

`infected-blood-uk-1970` · product_health · started 1970 · confidence medium

The NHS gave more than 30,000 people blood products carrying HIV and hepatitis C, many from paid US donors; a 2024 inquiry found cover-up.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $2.32B | $4.18B | $8.16B |
| Loss to society | $2.32B | $4.18B | $8.16B |
| Loss to those harmed, lives and injuries priced | $7.32B | $22.8B | $108B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Care of infected people: health_care | 1,453.4 | 2,236.5 | 3,199.3 | 1 | calculated |
| 2 | Lost work while alive: output_loss | 514.2 | 1,285.5 | 3,213.7 | 1 | calculated |
| 3 | Public inquiry, scheme and lawyers: legal_admin | 350.2 | 659.8 | 1,744.6 | 1 | calculated |
| 4 | Compensation budget: death_injury_compensation (beside the loss, not added) | 15,478.4 | 15,478.4 | 15,478.4 | 0 | adopted |

### 1. Care of infected people

Care needs priced with the care part of the government's compensation tariff: about 11,800 people with long-term hepatitis C (8,120 infected by transfusion and alive after ten years, plus about 3,700 with bleeding disorders) at about £90,000 = £1.06B, and 1,350 with HIV at £475,000 = £0.64B, since most died early. The averages between tariff bands (£54,600 to £680,000) are ours. Low takes the lowest number of people (8,730 and 1,329) and the lowest band for hepatitis C. High takes the highest number (16,900) and the full tariff for HIV. Includes unpaid family care.

| | Formula | Gives | Stored, GBP of 2024 |
|---|---|---|---|
| low | `(hepatitis_transfusion_low + hepatitis_bleeding_low) * care_hepatitis_low + (hiv_bleeding + hiv_transfusion_low) * care_hiv` | 1,107,933,000 | 1,108,000,000 |
| central | `hepatitis_c * care_hepatitis + (hiv_bleeding + hiv_transfusion) * care_hiv` | 1,705,050,000 | 1,705,000,000 |
| high | `(hepatitis_transfusion_high + hepatitis_bleeding_high) * care_hepatitis + (hiv_bleeding + hiv_transfusion) * care_hiv_high` | 2,439,000,000 | 2,439,000,000 |

To 2025 US dollars: divide by 0.7824 GBP for a dollar, then multiply by 1.0263 (US consumer prices).

### 2. Lost work while alive

Lost work while alive, with the tariff's yearly amounts: £11,863 for chronic hepatitis C over 6 years for 11,800 people, and £29,657 over 15 years for the 310 people with HIV who are still alive (a quarter of 1,250). The years are assumed, so the range is wide. Earnings after death are left out.

| | Formula | Gives | Stored, GBP of 2024 |
|---|---|---|---|
| low | `work_lost * range_allowance_low` | 392,136,459 | 392,000,000 |
| central | `work_lost` | 980,341,148 | 980,000,000 |
| high | `work_lost * range_allowance_high` | 2,450,852,869 | 2,450,000,000 |

To 2025 US dollars: divide by 0.7824 GBP for a dollar, then multiply by 1.0263 (US consumer prices).

### 3. Public inquiry, scheme and lawyers

Public inquiry £148.6M over its whole life (final finance report 2026) plus 3 percent (1 to 10) of the £11.8B compensation budget for running the scheme and lawyers.

| | Formula | Gives | Stored, GBP of 2024 |
|---|---|---|---|
| low | `inquiry + legal_other_low * budget` | 266,621,787 | 267,000,000 |
| central | `inquiry + legal_other_central * budget` | 502,621,787 | 503,000,000 |
| high | `inquiry + legal_other_high * budget` | 1,328,621,787 | 1,330,000,000 |

To 2025 US dollars: divide by 0.7824 GBP for a dollar, then multiply by 1.0263 (US consumer prices).

### 4. Compensation budget

Government budget for compensation, October 2024. Covers injury, loss of autonomy, care, earnings and bereavement.

| | Formula | Gives | Stored, GBP of 2024 |
|---|---|---|---|
| low | `budget` | 11,800,000,000 | 11,800,000,000 |
| central | `budget` | 11,800,000,000 | 11,800,000,000 |
| high | `budget` | 11,800,000,000 | 11,800,000,000 |

To 2025 US dollars: divide by 0.7824 GBP for a dollar, then multiply by 1.0263 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `hepatitis_transfusion` | 8,120 | people | [Infected Blood Inquiry, statistics expert group](https://www.infectedbloodinquiry.org.uk/reports/seg-report.html) “Number chronically infected who survived to 10 years after transfusion \| 8,120 \| 6,330 to 11,900” |
| `hepatitis_bleeding_low` | 2,400 | people | [Infected Blood Inquiry, final report, volume 1](https://assets.publishing.service.gov.uk/media/66bb11f4fc8e12ac3edb0e2d/Volume_1_-_Overview_and_Recommendations.pdf) “between 2,400 and 5,000 people with bleeding disorders” |
| `hepatitis_bleeding_high` | 5,000 | people | [Infected Blood Inquiry, final report, volume 1](https://assets.publishing.service.gov.uk/media/66bb11f4fc8e12ac3edb0e2d/Volume_1_-_Overview_and_Recommendations.pdf) |
| `hepatitis_c` | 11,820 | people | `hepatitis_transfusion + mean(hepatitis_bleeding_low, hepatitis_bleeding_high)` Long-term hepatitis C, about 11,800. |
| `hiv_bleeding` | 1,250 | people | [Infected Blood Inquiry, statistics expert group](https://www.infectedbloodinquiry.org.uk/reports/seg-report.html) “around 1,250 people with bleeding disorders were infected with HIV in the UK between 1970 and 1991” |
| `hiv_transfusion` | 100 | people | [Expert report on statistics to the Infected Blood Inquiry](https://www.infectedbloodinquiry.org.uk/sites/default/files/documents/Expert%20Report%20to%20the%20Infected%20Blood%20Inquiry%20-%20Statistics.pdf) “At least 79, and possibly up to ~100, people were infected with HIV through blood transfusions” |
| `care_hepatitis` | 90,000 | GBP a person | **Our judgement.** Our average between the care bands of the tariff. The lowest is £54,600 (£5,460 a year for ten years). |
| `care_hiv` | 475,000 | GBP a person | **Our judgement.** Below the tariff of about £680,000, because most died early. The average is ours. |
| `earnings_hepatitis` | 11,863 | GBP a year | [UK government, Infected Blood Compensation Scheme](https://www.gov.uk/government/publications/infected-blood-compensation-scheme/government-update-on-the-infected-blood-compensation-scheme-html) “Pre effective treatment (2008 and earlier) \| £11,863 per year” |
| `years_hepatitis` | 6 | years | **Our judgement.** Assumed. |
| `earnings_hiv` | 29,657 | GBP a year | [UK government, Infected Blood Compensation Scheme](https://www.gov.uk/government/publications/infected-blood-compensation-scheme/government-update-on-the-infected-blood-compensation-scheme-html) “they can be eligible for up to £29,657” |
| `years_hiv` | 15 | years | **Our judgement.** Assumed. |
| `inquiry` | 148,621,787 | GBP | [Infected Blood Inquiry, final finance report 2026](https://www.infectedbloodinquiry.org.uk/sites/default/files/2026-04/IBI%20Finance%20report%202025-26.pdf) “whole life costs are £148.622m” |
| `budget` | 11,800,000,000 | GBP | [UK government, on the Autumn Budget 2024](https://www.gov.uk/government/news/changes-to-infected-blood-compensation-scheme-will-improve-support-for-victims) “the wider £11.8 billion allocated by the government in the 2024 Autumn budget to compensate victims” |
| `hepatitis_transfusion_low` | 6,330 | people | [Infected Blood Inquiry, statistics expert group](https://www.infectedbloodinquiry.org.uk/reports/seg-report.html) “Number chronically infected who survived to 10 years after transfusion \| 8,120 \| 6,330 to 11,900” |
| `hepatitis_transfusion_high` | 11,900 | people | [Infected Blood Inquiry, statistics expert group](https://www.infectedbloodinquiry.org.uk/reports/seg-report.html) “Number chronically infected who survived to 10 years after transfusion \| 8,120 \| 6,330 to 11,900” |
| `hiv_transfusion_low` | 79 | people | [Expert report on statistics to the Infected Blood Inquiry](https://www.infectedbloodinquiry.org.uk/sites/default/files/documents/Expert%20Report%20to%20the%20Infected%20Blood%20Inquiry%20-%20Statistics.pdf) “At least 79, and possibly up to ~100, people were infected with HIV through blood transfusions” |
| `care_hepatitis_low` | 54,600 | GBP a person | **Our judgement.** The lowest care band of the tariff: £5,460 a year for ten years. |
| `care_hiv_high` | 680,000 | GBP a person | **Our judgement.** The care part of the tariff for HIV, about £680,000. |
| `hiv_died_share` | 0.75 | share | [Infected Blood Inquiry, statistics expert group](https://www.infectedbloodinquiry.org.uk/reports/seg-report.html) “Around three-quarters of these have died” By 2019. The Haemophilia Society says that fewer than 250 of the 1,250 are still alive. |
| `hiv_alive` | 312.5 | people | `hiv_bleeding * (1 - hiv_died_share)` About 310 people. |
| `work_lost` | 980,341,148 | GBP | `hepatitis_c * earnings_hepatitis * years_hepatitis + hiv_alive * earnings_hiv * years_hiv`  |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01, `range_allowance_high` = 2.5, `range_allowance_low` = 0.4.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Care of infected people | The care amounts of the government's compensation tariff stand in for the cost of care, with unpaid care by families. | No tally of the actual cost of care was found. | Use the lowest care band for everyone with hepatitis C. | −$549M |
| Care of infected people | Only people with long-term hepatitis C count, 11,800 of more than 30,000 infected. | Many others cleared the virus or died of other causes within ten years. | Count all chronic infections. | not worked out |
| Lost work while alive | Six years of lost work for hepatitis C and fifteen for HIV. | The years are assumed. | Count twice the years for hepatitis C. | +$1.1B |
| Compensation budget | The £11.8B is shown beside the loss. | It pays for injury, loss of autonomy and bereavement as well as care and earnings, and no split was published. | Take a third as care and earnings, as an earlier version did. | +$1.64B |

## Lives and injuries

Deaths: 1750 / 2900 / 4650 (low / central / high). Deaths from the infections in 1970-2019 (statistics group of the Infected Blood Inquiry).

Serious injuries: 8120 / 10000 / 23000 (low / central / high). People with lasting infection, less deaths. Central: about 11,800 with long-term hepatitis C and 380 surviving with HIV (later work gives about 310), less about 2,000 who died. Low: transfusion patients alive after ten years. High: all chronic infections. Many are ill only mildly.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Overlaps in cause, not in victims, with the US haemophilia record.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [UK government, 2024 Budget allocation plus 2026 changes](https://www.gov.uk/government/news/changes-to-infected-blood-compensation-scheme-will-improve-support-for-victims) | settlement_compensation | GBP 11,800,000,000 (2024) | Compensation budget. Covers injury, social impact, autonomy, care and financial loss for infected people and families, so it prices suffering and deaths. £2.6B offered by April 2026 plus £1.4B interim payments. |
| [Infected Blood Inquiry, final finance report](https://www.infectedbloodinquiry.org.uk/sites/default/files/2026-04/IBI%20Finance%20report%202025-26.pdf) | other | GBP 148,621,787 (2024) | Whole-life cost of the public inquiry, 2018 to March 2026. |
