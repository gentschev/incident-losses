# Puerto Rico blackout after Hurricane Maria (outage share only)

`puerto-rico-maria-outage-2017` · power_infrastructure · started 2017-09-20 · confidence low

About 3.4 billion customer-hours lost, the second-largest blackout on record at the time.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $4.65B | $9.3B | $34.9B |
| Loss to society | $4.65B | $9.3B | $34.9B |
| Loss to those harmed, lives and injuries priced | $4.76B | $10.8B | $47.4B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Lost output of firms and public services: output_loss | 2,153.9 | 4,307.8 | 29,872.8 | 1 | assumed |
| 2 | Inconvenience of households: time_loss (beside the loss, not added) | 784.6 | 2,192.4 | 2,192.4 | 1 | assumed |
| 3 | Generators, fuel, spoiled food and moving out: other_loss | not measured | not measured | not measured | 1 |  |
| 4 | Emergency repair of the grid: response_cleanup | 2,500.1 | 4,987.3 | 5,000.2 | 1 | adjusted |

### 1. Lost output of firms and public services

Firms and public services. Real gross national product fell 4.7 percent in fiscal 2018 (Oversight Board 2019). On a product of $68.0B that year (Puerto Rico Planning Board 2018) the fall is $3.36B. Part of it came from storm damage, and relief spending hid another part; we let the two cancel. Low is half of the fall. High is the $29B of Lawrence Berkeley National Laboratory (2025) for a 30-day outage of the whole island, in 2018 prices and without its household part.

| | Formula | Gives | Stored, USD of 2018 |
|---|---|---|---|
| low | `output_fall * 0.5` | 1,678,010,965 | 1,680,000,000 |
| central | `output_fall` | 3,356,021,931 | 3,360,000,000 |
| high | `survey_30_days * cpi(2023, 2018) - households * pay_30_days * cpi(2023, 2018)` | 23,287,357,041 | 23,300,000,000 |

To 2025 US dollars: multiply by 1.2821 (US consumer prices).

### 2. Inconvenience of households

Households: 1.24 million went without power for 84 days on average. In a survey they would pay about $600 to avoid 30 days without power (Lawrence Berkeley National Laboratory 2025), which is $494 in 2018 prices or about $16 a day. The answers mostly express inconvenience, so this is shown beside the loss. Low is the survey's own figure for 30 days.

| | Formula | Gives | Stored, USD of 2018 |
|---|---|---|---|
| low | `households * pay_30_days * cpi(2023, 2018)` | 611,741,094 | 612,000,000 |
| central | `households * days_out * pay_30_days * cpi(2023, 2018) / 30` | 1,712,875,064 | 1,710,000,000 |
| high | `households * days_out * pay_30_days * cpi(2023, 2018) / 30` | 1,712,875,064 | 1,710,000,000 |

To 2025 US dollars: multiply by 1.2821 (US consumer prices).

### 3. Generators, fuel, spoiled food and moving out

What households spent on generators, fuel, spoiled food and staying elsewhere. No figure was read.

### 4. Emergency repair of the grid

Federal money to restore electricity service, mostly temporary repairs: about $3.9B for the hurricanes Irma and Maria (Government Accountability Office 2019). A list of the federal payments up to June 2018 puts 99.8 percent under Maria (Congressional Research Service), which leaves $3.89B. A grid that kept working would not have needed it. Low takes half, because a strong grid would also have been damaged by this storm (our assumption). High is the whole sum. The later programme to modernise the grid is an upgrade and is left out.

| | Formula | Gives | Stored, USD of 2018 |
|---|---|---|---|
| low | `repair_federal * share_maria * repair_low_share` | 1,945,504,739 | 1,950,000,000 |
| central | `repair_federal * share_maria` | 3,891,009,477 | 3,890,000,000 |
| high | `repair_federal` | 3,900,000,000 | 3,900,000,000 |

To 2025 US dollars: multiply by 1.2821 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `gnp_2018` | 68,048,700,000 | USD a year | [Puerto Rico Planning Board, Economic Report to the Governor 2018](https://jp.pr.gov/wp-content/uploads/2021/09/Informe-Economico-al-Gobernador-2018.pdf) “the Gross Product, which totaled $ 68,048.7 million at current prices” Fiscal year 2018. |
| `gnp_fall` | 0.047 | share a year | [Financial Oversight and Management Board for Puerto Rico, testimony of May 2019](https://www.congress.gov/116/meeting/house/109372/witnesses/HHRG-116-II00-Wstate-JareskoN-20190502-SD019.pdf) “a real decline to GNP of 4.7% in FY2018” The Planning Board report gives the same rate. |
| `output_fall` | 3,356,021,931 | USD | `gnp_2018 / (1 - gnp_fall) - gnp_2018` Output of the year before in the prices of 2018, less output of 2018. |
| `survey_30_days` | 29,000,000,000 | USD | [Lawrence Berkeley National Laboratory 2025](https://eta-publications.lbl.gov/sites/default/files/2025-03/economic_impacts_outages_pr_final_with_cover.pdf) “$1, $5 and $29 billion during one-, 14-, and 30-day” 2023 prices. An outage of the whole island for 30 days, from a survey. |
| `households` | 1,237,180 | households | [US Census Bureau, survey of 2012 to 2016, in the Puerto Rico Disaster Recovery Action Plan](https://www.cleanegroup.org/wp-content/uploads/PR-Disaster-Recovery-Action-Plan.pdf) “Households, 2012-2016 117,716,237 1,237,180” 1.24 million. |
| `pay_30_days` | 600 | USD a household | [Lawrence Berkeley National Laboratory 2025](https://eta-publications.lbl.gov/sites/default/files/2025-03/economic_impacts_outages_pr_final_with_cover.pdf) “median WTP to avoid a hypothetical outage was $15, $200 and $600 for one-, 14-, and 30-day” What households say they would pay to avoid 30 days without power. About $20 a day. |
| `days_out` | 84 | days | [Study of deaths after Hurricane Maria, via ScienceDaily, May 2018](https://www.sciencedaily.com/releases/2018/05/180531084249.htm) “84 days without electricity” Average of the households asked. |
| `repair_federal` | 3,900,000,000 | USD | [US Government Accountability Office, GAO-20-141](https://files.gao.gov/reports/GAO-20-141/index.html) “provided about $3.9 billion to help restore electricity service” Hurricanes Irma and Maria together. Mostly temporary repairs. |
| `repair_low_share` | 0.5 | share | **Our judgement.** A strong grid would also have been damaged by this storm. |
| `fema_all` | 3,191,111,623 | USD | [Congressional Research Service, R45263, table A-1](https://www.everycrsreport.com/reports/R45263.html) “3,191,111,623” Federal money for power in Puerto Rico up to June 2018, by disaster declaration. |
| `fema_irma` | 7,356,349 | USD | [Congressional Research Service, R45263, table A-1](https://www.everycrsreport.com/reports/R45263.html) “7,200,255” Our sum of the four lines that are not under the declaration for Maria. |
| `share_maria` | 0.997695 | share | `1 - fema_irma / fema_all` 99.8 percent. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Lost output of firms and public services | The whole fall of output in fiscal 2018 stands for the effect of the outage. | Part of the fall came from storm damage, and relief spending hid another part. We let the two cancel, because no study measures the outage alone. | Take half of the fall. | −$2.15B |
| Lost output of firms and public services | The $29B survey estimate is used only in the high case. | It is several times the whole measured fall in output. | Use it as the central value. | +$25.6B |
| Inconvenience of households | The survey value of households is shown beside the loss and is not in the total. | The answers mostly express inconvenience, as for other blackouts. | Add it to the loss. *Disputed:* A reviewer would say that a value of household time should not be mixed with money lost. The row was moved for that reason. | not worked out |
| Emergency repair of the grid | The repair counts in full. | A grid that kept working would not have needed it. | Take half, because the storm would also have damaged a strong grid. | −$2.49B |
| Emergency repair of the grid | The later programme to modernise the grid is left out. | It is an upgrade. |  |  |
| Emergency repair of the grid | Almost all of the $3.9B is put down to Maria. | The federal payments are listed by disaster declaration, and only $7.4M of $3.19B is not under Maria. Damage from Irma that Maria made worse cannot be told apart. | Take the whole sum. | +$11.5M |

## Lives and injuries

Deaths: 166 / 990 / 2975 (low / central / high). Excess deaths after the storm were about 2,975 (George Washington University, for the government). A household survey (Kishore and others 2018) put one third of excess deaths down to delayed or interrupted care, which central applies to the 2,975. Low is deaths that families linked directly to the lack of electricity. High is all excess deaths. Not all interrupted care came from the outage.

Serious injuries: not known (low / central / high). not sourced

Priced at 10 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Rhodium Group counts 3.4 billion customer-hours lost (https://rhg.com/research/puerto-rico-hurricane-maria-worlds-second-largest-blackout/). The comparison is the same storm with a working grid. No study measures this. The central value combines the fall in output and the cost of emergency repair. A survey value for the inconvenience of households, about $2.7B in 2025 prices, is shown beside the loss, as for other blackouts. The survey estimate of $29B for a 30-day outage is not used for the central case because it is several times the whole measured fall in output.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [LBNL](https://eta-publications.lbl.gov/sites/default/files/2025-03/economic_impacts_outages_pr_final_with_cover.pdf) | direct_damage | USD 29,000,000,000 (2023) | Survey-based direct cost of hypothetical territory-wide outages; 30-day case shown. |
| [US Government Accountability Office, GAO-20-141](https://files.gao.gov/reports/GAO-20-141/index.html) | response_cleanup | USD 3,900,000,000 (2018) | Federal money to restore electricity, mostly temporary repairs. |
