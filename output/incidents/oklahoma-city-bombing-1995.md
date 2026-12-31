# Oklahoma City bombing

`oklahoma-city-bombing-1995` · terrorism_cbrn · started 1995-04-19 · confidence medium

A truck bomb destroyed a federal office building and damaged more than 300 others.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $626M | $861M | $1.49B |
| Loss to society | $600M | $818M | $1.42B |
| Loss to those harmed, lives and injuries priced | $990M | $1.74B | $5.14B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Buildings, contents and public works: property_damage | 321.1 | 452.1 | 933.8 | 1 | calculated |
| 2 | Rescue, investigation and relocation: response_cleanup | 245.1 | 308.5 | 384.5 | 1 | calculated |
| 3 | Private lost business: business_interruption | 52.0 | 86.8 | 147.5 | 0.5 | calculated |
| 4 | Medical care and counselling: health_care | 8.3 | 13.8 | 23.5 | 1 | calculated |

### 1. Buildings, contents and public works

What was paid for property. Insurers paid or set aside $124M (state insurance department, December 1995). Congress gave $40.4M for the federal building and $3.3M for repairs to others (Public Law 104-19). Damage without insurance is taken as the $39M of block grants to the city and $7.3M of disaster loans. Low is the insured loss and $28M, an early figure for rebuilding the federal building. High is the often quoted study of May 1995 (Peat Marwick, $652 million): its $427M of non-federal losses, less our low values for lost business and care, plus the federal buildings. That study was made to support a request for aid and includes lost sales and taxes. Counted without a deduction for age because the split is not published.

| | Formula | Gives | Stored, USD of 1995 |
|---|---|---|---|
| low | `insurance_paid + murrah_rebuild` | 152,000,000 | 152,000,000 |
| central | `insurance_paid + federal_building + federal_repairs + block_grants + disaster_loans` | 213,970,000 | 214,000,000 |
| high | `study_nonfederal + federal_building + federal_repairs - business_sum * range_estimate_low - care_sum * range_estimate_low` | 441,736,889 | 442,000,000 |

To 2025 US dollars: multiply by 2.1127 (US consumer prices).

### 2. Rescue, investigation and relocation

Federal investigation and trials $82.5M; lawyers for the two accused, paid from public funds, $25.4M (memorial museum); FEMA for rescue teams and local costs $11.3M; pulling down the building, new offices for the agencies and their running costs $26.3M (Public Law 104-19). The FBI's extra $77M in that law is left out, because it also set up a counterterrorism centre. Low and high are the standard range for booked costs.

| | Formula | Gives | Stored, USD of 1995 |
|---|---|---|---|
| low | `response_sum * range_reported_low` | 116,428,068 | 116,000,000 |
| central | `response_sum` | 145,535,085 | 146,000,000 |
| high | `response_sum * range_reported_high` | 181,918,856 | 182,000,000 |

To 2025 US dollars: multiply by 2.1127 (US consumer prices).

### 3. Private lost business

About 7,000 people lost their workplace (Oklahoma Historical Society). At the average US output per worker, $61,000 a year, and five weeks until the area reopened, that is $41M. The five weeks are our assumption. Other places took part of the trade, so the share is 0.5. Low and high are the standard range for an estimate.

| | Formula | Gives | Stored, USD of 1995 |
|---|---|---|---|
| low | `business_sum * range_estimate_low` | 24,634,615 | 24,600,000 |
| central | `business_sum` | 41,057,692 | 41,100,000 |
| high | `business_sum * range_estimate_high` | 69,798,077 | 69,800,000 |

To 2025 US dollars: multiply by 2.1127 (US consumer prices).

### 4. Medical care and counselling

82 inpatients at $12,000 and 519 others treated at $400, both assumed, $1.2M. Counselling for 8,868 people cost $5.3M in four grants (memorial museum). Low and high are the standard range for an estimate.

| | Formula | Gives | Stored, USD of 1995 |
|---|---|---|---|
| low | `care_sum * range_estimate_low` | 3,922,495 | 3,920,000 |
| central | `care_sum` | 6,537,492 | 6,540,000 |
| high | `care_sum * range_estimate_high` | 11,113,736 | 11,100,000 |

To 2025 US dollars: multiply by 2.1127 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `insurance_paid` | 124,000,000 | USD | [Oklahoma insurance department study, in The Oklahoman, 18 December 1995](https://www.oklahoman.com/story/news/1995/12/18/blast-claims-falling-short-of-estimates/62370138007) “Insurance settlements paid or reserved due to the April 19 downtown bombing total about $124 million” The article itself could not be opened, so it may include claims other than property. |
| `federal_building` | 40,400,000 | USD | [Public Law 104-19, 27 July 1995](https://www.govinfo.gov/link/plaw/104/public/19) “of which $40,400,000 shall remain available until expended for necessary expenses of real property management” Planning, building, demolition, moving and other work after the bombing. Separate from the sums below for demolition, repairs, rent and running costs. |
| `federal_repairs` | 3,300,000 | USD | [Public Law 104-19, 27 July 1995](https://www.govinfo.gov/link/plaw/104/public/19) “for ''Minor Repairs and Alterations'', $3,300,000” Other federal buildings. |
| `block_grants` | 39,000,000 | USD | [Public Law 104-19, 27 July 1995](https://www.govinfo.gov/link/plaw/104/public/19) “to assist property and victims damaged and economic revitalization due to the bombing” Grants to the city for damage that insurance did not pay. Part went to revival of the area. |
| `disaster_loans` | 7,270,000 | USD | [Oklahoma City National Memorial and Museum, Recovery: the financial impact](https://memorialmuseum.com/wp-content/uploads/2019/09/okcnm-recovery-the-financial-impact.pdf) Loans of the Small Business Administration to owners and firms. |
| `murrah_rebuild` | 28,000,000 | USD | [Los Angeles Times, 28 April 1995](https://www.latimes.com/archives/la-xpm-1995-04-28-mn-59932-story.html) Early figure for rebuilding the federal building. |
| `study_nonfederal` | 426,594,000 | USD | [Governor's Task Force study (Peat Marwick and others), May 1995, in Oklahoma City National Memorial and Museum, Recovery: the financial impact](https://memorialmuseum.com/wp-content/uploads/2019/09/okcnm-recovery-the-financial-impact.pdf) “$426,594,000 in non-federal losses (i.e. losses to buildings and property, medical services, lost income, sales and taxes)” |
| `investigation_trials` | 82,500,000 | USD | [Oklahoma City National Memorial and Museum, Recovery: the financial impact](https://memorialmuseum.com/wp-content/uploads/2019/09/okcnm-recovery-the-financial-impact.pdf) “the federal government spent $82.5 million dollars investigating the bombing and for trying Timothy McVeigh and Terry Nichols” |
| `defence_mcveigh` | 15,000,000 | USD | [Oklahoma City National Memorial and Museum, Recovery: the financial impact](https://memorialmuseum.com/wp-content/uploads/2019/09/okcnm-recovery-the-financial-impact.pdf) “The defense of McVeigh cost $15 million” |
| `defence_nichols` | 6,300,000 | USD | [Oklahoma City National Memorial and Museum, Recovery: the financial impact](https://memorialmuseum.com/wp-content/uploads/2019/09/okcnm-recovery-the-financial-impact.pdf) “the defense of Nichols' cost $6.3 million” |
| `defence_state` | 4,120,000 | USD | [Oklahoma City National Memorial and Museum, Recovery: the financial impact](https://memorialmuseum.com/wp-content/uploads/2019/09/okcnm-recovery-the-financial-impact.pdf) Defence of Nichols in the state trial, 2004. |
| `fema_paid` | 11,315,085 | USD | [Oklahoma City National Memorial and Museum, Recovery: the financial impact](https://memorialmuseum.com/wp-content/uploads/2019/09/okcnm-recovery-the-financial-impact.pdf) Rescue teams and public assistance. |
| `demolition` | 2,300,000 | USD | [Public Law 104-19, 27 July 1995](https://www.govinfo.gov/link/plaw/104/public/19) “Alfred P. Murrah Federal Building, demolition, $2,300,000” |
| `new_offices` | 8,300,000 | USD | [Public Law 104-19, 27 July 1995](https://www.govinfo.gov/link/plaw/104/public/19) “$8,300,000, to be used to lease, furnish, and equip replacement space” |
| `building_operations` | 12,500,000 | USD | [Public Law 104-19, 27 July 1995](https://www.govinfo.gov/link/plaw/104/public/19) “for ''Buildings Operations'', $12,500,000” |
| `housing_department` | 3,200,000 | USD | [Public Law 104-19, 27 July 1995](https://www.govinfo.gov/link/plaw/104/public/19) “emergency expenses resulting from the bombing” Salaries and expenses of the housing department. |
| `workplaces` | 7,000 | people | [Oklahoma Historical Society, encyclopedia](https://www.okhistory.org/publications/enc/entry?entry=OK026) “seven thousand people lost their workplace” |
| `output_worker` | 61,000 | USD a year | **Our judgement.** About US output per worker in 1995. |
| `weeks_closed` | 5 | weeks | **Our judgement.** The area around the federal building stayed closed until it was pulled down on 23 May 1995, 34 days after the bomb. Some firms moved sooner, some never came back. |
| `inpatients` | 82 | patients | Count of the injured, as in the record (no link kept) No link recorded. |
| `outpatients` | 519 | patients | Count of the injured, as in the record (no link kept) No link recorded. |
| `stay_cost` | 12,000 | USD a patient | **Our judgement.** About twice the average US hospital stay of 1995, because these were blast injuries. |
| `visit_cost` | 400 | USD a patient | **Our judgement.** An emergency room visit with stitches or an X-ray. |
| `counselling` | 5,345,892 | USD | [Oklahoma City National Memorial and Museum, Recovery: the financial impact](https://memorialmuseum.com/wp-content/uploads/2019/09/okcnm-recovery-the-financial-impact.pdf) Four grants for Project Heartland: $754,053, $4,092,909, $234,930 and $264,000. It helped 8,868 people. |
| `business_sum` | 41,057,692 | USD | `workplaces * output_worker / 52 * weeks_closed`  |
| `care_sum` | 6,537,492 | USD | `inpatients * stay_cost + outpatients * visit_cost + counselling`  |
| `response_sum` | 145,535,085 | USD | `investigation_trials + defence_mcveigh + defence_nichols + defence_state + fema_paid + demolition + new_offices + building_operations + housing_department`  |

Standard values from `data/cost_model.toml`: `range_estimate_high` = 1.7, `range_estimate_low` = 0.6, `range_reported_high` = 1.25, `range_reported_low` = 0.8.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Buildings, contents and public works | Nothing is taken off for age. | The insured part was paid on the insured basis, and the age of the rest is not published. |  |  |
| Buildings, contents and public works | Money paid is added up. The study total of $652 million is only used for the high case. | The study was made one month after the bomb to support a request for aid. By December insurers had paid much less than first expected. | Take the study's figures, as in the high case. *Disputed:* yes | +$441M |
| Private lost business | Half is a loss to society. | Other places took part of the trade. |  |  |
| the whole record | The Insurance Commissioner's $1 billion is not used. | The newspaper itself called it nonscientific. |  |  |
| Rescue, investigation and relocation | Trials and the lawyers of the accused are counted as response. | They are costs to the state that the bomb caused. There is no separate row for them. |  |  |

## Lives and injuries

Deaths: 168 / 168 / 168 (low / central / high). Oklahoma Department of Civil Emergency Management.

Serious injuries: 82 / 82 / 850 (low / central / high). 82 admitted to hospital; 850 injured in all (National Park Service).

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The Insurance Commissioner's $1B was described by the paper itself as nonscientific.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Peat Marwick, as reported by The Oklahoman](https://www.oklahoman.com/story/news/1995/07/02/bomb-relief/62386052007/) | total_economic | USD 652,000,000 (1995) | $225M federal costs plus $427M for state, local government and private sector. Prepared to support an aid request, so likely generous. |
| [Swiss Re, via Insurance Information Institute table](https://www-legacy.iii.org/table-archive/21423) | insured | USD 223,000,000 (2021) | Insured property loss only, in 2021 dollars (about $125M at the time). The federal building was not insured. |
