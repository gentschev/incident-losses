# Irish Health Service Executive ransomware

`hse-ireland-ransomware-2021` · cyber · started 2021-05-14 · confidence medium

Conti ransomware shut down the computers of Ireland's whole public health service. Staff worked on paper for weeks and servers were not fully restored until September.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $52M | $68.6M | $106M |
| Loss to society | $52M | $68.6M | $106M |
| Loss to those harmed, lives and injuries priced | $52M | $68.6M | $106M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Response, repair and replacement: response_cleanup | 52.0 | 68.6 | 106.0 | 1 | calculated |

### 1. Response, repair and replacement

State auditor of Ireland: 37 million euros of running cost and 14 million of equipment in 2021, 4.4 million of new office software in 2022 and 2.6 million for lawyers. Central counts half of the equipment and software, because the other half was an upgrade. Low is the running cost of 2021 alone. High counts everything and adds 30 percent, our allowance for voluntary hospitals and staff time, which the auditor says were not costed.

| | Formula | Gives | Stored, EUR of 2021 |
|---|---|---|---|
| low | `running_2021` | 37,000,000 | 37,000,000 |
| central | `running_2021 + lawyers + (equipment_2021 + software_2022) * replaced_share` | 48,800,000 | 48,800,000 |
| high | `(running_2021 + lawyers + equipment_2021 + software_2022) * (1 + not_costed)` | 75,400,000 | 75,400,000 |

To 2025 US dollars: divide by 0.8455 EUR for a dollar, then multiply by 1.1881 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `running_2021` | 37,000,000 | EUR | [Comptroller and Auditor General of Ireland, 2022, chapter 12](https://www.audit.gov.ie/media/15kl0fa2/12-financial-impact-of-cyber-security-attack.pdf) “incurred revenue expenditure of €37 million and capital expenditure of €14 million” Outside experts, hospitals and other running costs, 2021. |
| `equipment_2021` | 14,000,000 | EUR | [Comptroller and Auditor General of Ireland, 2022, chapter 12](https://www.audit.gov.ie/media/15kl0fa2/12-financial-impact-of-cyber-security-attack.pdf) “incurred revenue expenditure of €37 million and capital expenditure of €14 million” Replacement of old devices and monitoring equipment, 2021. |
| `software_2022` | 4,400,000 | EUR | [Comptroller and Auditor General of Ireland, 2022, chapter 12](https://www.audit.gov.ie/media/15kl0fa2/12-financial-impact-of-cyber-security-attack.pdf) “revenue costs incurred of around €4.4 million, mainly relating to Microsoft Office 365, have been expensed in 2022” |
| `lawyers` | 2,600,000 | EUR | [Irish Examiner, September 2022, on the auditor](https://www.irishexaminer.com/news/arid-40973030.html) “There were software costs of around €4.4m and legal costs of €2.6m” To July 2022. |
| `replaced_share` | 0.5 | share | **Our judgement.** Half of the new equipment and software is taken as replacement of what was lost, half as upgrade. The auditor calls the equipment replacement of old devices and purchase of monitoring. |
| `not_costed` | 0.3 | share | **Our judgement.** Allowance. Voluntary hospitals, which give about a quarter of hospital care, and staff time are in none of the figures, says the auditor. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Response, repair and replacement | Part of the new hardware and software is taken out, and the yearly security funding is left out. | They are upgrades or prevention. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in the sources read.

Serious injuries: 0 / 0 / 0 (low / central / high). No serious injuries reported in the sources read.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Harm to patients from cancelled care was not measured by the auditor and is missing here. Planned prevention is about ten times the measured loss.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Irish Times, on the Comptroller and Auditor General's report](https://www.irishtimes.com/health/2022/09/30/cyberattack-on-health-service-has-cost-almost-100m-to-date-comptroller-and-auditor-general-finds/) | total_economic | EUR 100,000,000 (2022) | Adds €51 million in 2021, about €7 million in 2022 and €43 million of extra yearly technology funding. The last part is mostly prevention. |
| [Irish Comptroller and Auditor General (improvement plan)](https://www.audit.gov.ie/media/15kl0fa2/12-financial-impact-of-cyber-security-attack.pdf) | mitigation_post | EUR 657,000,000 (2022) | Consultants' estimate of seven years of security improvements. A plan, not money spent. |
