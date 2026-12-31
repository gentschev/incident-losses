# US opioid crisis, the year 2017

`opioid-crisis-us-annual-2017` · product_health · started 2017 · confidence medium

Aggressive marketing of prescription opioids, then heroin and illicit fentanyl, caused hundreds of thousands of overdose deaths. The components below cover the single year 2017.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $91.5B | $107B | $122B |
| Loss to society | $91.5B | $107B | $122B |
| Loss to those harmed, lives and injuries priced | $191B | $347B | $958B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Health care and treatment: health_care | 37,813.1 | 46,100.7 | 54,401.4 | 1 | adopted |
| 2 | Lost work of living users and prisoners: output_loss | 35,041.8 | 41,122.9 | 47,217.1 | 1 | adjusted |
| 3 | Police, courts, prisons and property crime: other_loss | 18,624.2 | 19,464.7 | 20,305.3 | 1 | adopted |

### 1. Health care and treatment

CDC 2017: health care $31.3B + treatment $3.5B + fatal cases $0.26B. Low and high are the ends of the published intervals.

| | Formula | Gives | Stored, USD of 2017 |
|---|---|---|---|
| low | `health_care_lower + treatment_lower + care_of_dead` | 28,786,000,000 | 28,790,000,000 |
| central | `health_care_2017 + treatment_2017 + care_of_dead` | 35,102,000,000 | 35,100,000,000 |
| high | `health_care_upper + treatment_upper + care_of_dead` | 41,418,000,000 | 41,420,000,000 |

To 2025 US dollars: multiply by 1.3134 (US consumer prices).

### 2. Lost work of living users and prisoners

CDC 2017: reduced work of people with opioid use disorder $23.5B and of prisoners $7.8B. Lost earnings of the dead ($68.7B) are left out because deaths are counted separately. Low and high are the ends of the published interval.

| | Formula | Gives | Stored, USD of 2017 |
|---|---|---|---|
| low | `work_lower` | 26,681,000,000 | 26,680,000,000 |
| central | `work_users + work_prisoners` | 31,311,000,000 | 31,310,000,000 |
| high | `work_upper` | 35,954,000,000 | 35,950,000,000 |

To 2025 US dollars: multiply by 1.3134 (US consumer prices).

### 3. Police, courts, prisons and property crime

CDC 2017: police, courts, prisons and property crime. Low and high are the ends of the published interval.

| | Formula | Gives | Stored, USD of 2017 |
|---|---|---|---|
| low | `justice_lower` | 14,181,000,000 | 14,180,000,000 |
| central | `justice_2017` | 14,819,000,000 | 14,820,000,000 |
| high | `justice_upper` | 15,462,000,000 | 15,460,000,000 |

To 2025 US dollars: multiply by 1.3134 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `health_care_2017` | 31,308,000,000 | USD | [CDC, Florence and co-authors 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8091480/) “Total \| $31,308 \| 3.1%” |
| `treatment_2017` | 3,534,000,000 | USD | [CDC, Florence and co-authors 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8091480/) “Substance Abuse Treatment ... Total \| $3,534” |
| `care_of_dead` | 260,000,000 | USD | [CDC, Florence and co-authors 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8091480/) “Fatal Costs ... Health Care \| $260” |
| `health_care_upper` | 37,444,000,000 | USD | [CDC, Florence and co-authors 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8091480/) “($25,171, $37,444)” Upper end of the published interval. |
| `treatment_upper` | 3,714,000,000 | USD | [CDC, Florence and co-authors 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8091480/) “($3,355, $3,714)” Upper end of the published interval. |
| `work_users` | 23,479,000,000 | USD | [CDC, Florence and co-authors 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8091480/) “Reduced productive time/increased disability \| $23,479” |
| `work_prisoners` | 7,832,000,000 | USD | [CDC, Florence and co-authors 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8091480/) “Production lost for incarcerated individuals \| $7,832” |
| `work_upper` | 35,954,000,000 | USD | [CDC, Florence and co-authors 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8091480/) “($26,681, $35,954)” Upper end of the published interval. |
| `justice_2017` | 14,819,000,000 | USD | [CDC, Florence and co-authors 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8091480/) “Total criminal justice costs \| $14,819” |
| `justice_upper` | 15,462,000,000 | USD | [CDC, Florence and co-authors 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8091480/) “($14,181, $15,462)” Upper end of the published interval. |
| `stolen_property` | 347,000,000 | USD | [CDC, Florence and co-authors 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8091480/) “Property lost due to crime \| $347” Only for the alternative below. |
| `actuaries_health` | 55,800,000,000 | USD | [Society of Actuaries and Milliman 2019](https://www.soa.org/globalassets/assets/files/resources/research-report/2019/econ-impact-non-medical-opioid-use.pdf) “Health care Costs $36.7 $51.7 $55.8 $60.4” The year 2017. Only for the alternative below. |
| `actuaries_work` | 25,000,000,000 | USD | [Society of Actuaries and Milliman 2019](https://www.soa.org/globalassets/assets/files/resources/research-report/2019/econ-impact-non-medical-opioid-use.pdf) “Lost Productivity Costs $20.7 $23.5 $25.0 $26.5” The year 2017. Only for the alternative below. |
| `health_care_lower` | 25,171,000,000 | USD | [CDC, Florence and co-authors 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8091480/) “($25,171, $37,444)” Lower end of the published interval. |
| `treatment_lower` | 3,355,000,000 | USD | [CDC, Florence and co-authors 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8091480/) “($3,355, $3,714)” Lower end of the published interval. |
| `work_lower` | 26,681,000,000 | USD | [CDC, Florence and co-authors 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8091480/) “($26,681, $35,954)” Lower end of the published interval. |
| `justice_lower` | 14,181,000,000 | USD | [CDC, Florence and co-authors 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8091480/) “($14,181, $15,462)” Lower end of the published interval. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Health care and treatment | The CDC study is used and not that of the actuaries. | No reason on record. The record for 1999 to 2023 takes the mean of the two. | Use the actuaries. | +$18.9B |
| Lost work of living users and prisoners | The CDC study is used and not that of the actuaries. | No reason on record. | Use the actuaries. | +$18.9B |
| Lost work of living users and prisoners | Lost earnings of the dead, $68.7B, are left out. | Deaths are counted separately. |  |  |
| the whole record | The larger published totals of $504B to $2.7T are not used. | Most of them is priced lives and lost quality of life. They are listed as outside estimates. |  |  |
| Police, courts, prisons and property crime | Property lost to crime counts as a loss to society. | No reason on record. | Leave it out of both totals, as a transfer. *Disputed:* A reviewer would treat stolen property as a transfer. | −$456M |
| the whole record | The record covers the one year 2017. | It is an annual figure and must not be compared with single events. |  |  |

## Lives and injuries

Deaths: 47600 / 47600 / 59000 (low / central / high). 2017 only, to match the components: 47,600 (CDC, Florence and co-authors). High applies CEA's 24% correction for under-recording. By year in the sources: 33,091 (2015), 69,061 (2020), 80,926 (2021), 74,702 (2023).

Serious injuries: not known (low / central / high). About 2.1 million people had opioid use disorder in 2017 (CDC); not counted as injuries

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Where the growth from $504B (2015) to $2.7T (2023) came from, in constant December 2024 dollars ($671B to $2.73T, up $2.06T): pricing lost quality of life, absent in 2017, 65%; more deaths 23%; market costs 9%; higher price per death 3%. In nominal dollars the split is 61%, 16%, 9% and 15%. So the value per life itself barely rose in real terms; the added category did the work, and its case count (2.1M to 5.7M) was itself widened by a new survey definition. Market cost at the 2023 scale is $277B on CEA's figures. Annual figure: do not compare with one-off events without annualising.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Council of Economic Advisers (2015 figure, published November 2017)](https://trumpwhitehouse.archives.gov/sites/whitehouse.gov/files/images/The%20Underestimated%20Cost%20of%20the%20Opioid%20Crisis.pdf) | total_economic | USD 504,000,000,000 (2015) | 2015. Fatalities $431.7B (86%) = 41,033 deaths (33,091 recorded, raised 24% for under-reporting) x about $10.5M on average (age-dependent values; $13.0M per recorded death). Non-mortality remainder $72.3B: health care, crime, lost work of the living. No quality-of-life pricing. At DOT's low value of $5.4M the total falls to $293.9B, at the high $13.4M it rises to $622.1B. |
| [CDC, Florence and co-authors (2017 figure)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8091480/) | total_economic | USD 1,020,700,000,000 (2017) | 2017. Lives $480.7B = 47,600 x $10.1M; quality of life of 2.1M people with opioid use disorder $390.0B; lost earnings of the dead $68.7B (on top of the value of life, which arguably double counts). Remainder $81.2B: health care and treatment $35.1B, criminal justice $14.8B, lost work of the living $31.3B. Priced lives and quality of life are 85% of the total. |
| [Joint Economic Committee, Democratic staff (2020 figure)](https://www.jec.senate.gov/wp-content/uploads/2026/09/67bced7f-4232-40ea-9263-f033d280c567-jec-cost-of-opioids-issue-brief.pdf) | total_economic | USD 1,470,000,000,000 (2020) | 2020. CDC's 2017 cost per case times 2020 counts (69,061 deaths, 2.7M with opioid use disorder), inflated to 2020 dollars. Our rebuild: deaths x $12.2M all-in (value of life about $10.7M plus lost earnings) = $0.84T; use disorder x $234,000 = $0.63T; total $1.47T. No new measurement; the survey definition of use disorder widened in 2020. |
| [Council of Economic Advisers (2023 figure, published March 2025)](https://www.whitehouse.gov/releases/2025/03/the-staggering-cost-of-the-illicit-opioid-epidemic-in-the-united-states/) | total_economic | USD 2,700,000,000,000 (2024) | 2023, in December 2024 dollars. Deaths $1.11T = 74,702 x $13.0M value of life ($0.97T) plus about $1.9M each for lost earnings and care; quality of life $1.34T = 5.7M people x $234,478; remainder $277B (health care $107B, productivity $107B, crime $63B). $13.0M is CDC's $10.1M moved up only for inflation. |
