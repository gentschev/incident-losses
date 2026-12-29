# Queensland Health payroll system failure

`queensland-health-payroll-2010` · software_it · started 2010-03 · confidence medium

A new payroll system underpaid and overpaid staff and needed years of manual repair.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $367M | $1.07B | $1.4B |
| Loss to society | $367M | $1.07B | $1.4B |
| Loss to those harmed, lives and injuries priced | $367M | $1.07B | $1.4B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Payroll cost above normal running: response_cleanup | 367.3 | 1,068.6 | 1,395.3 | 1 | calculated |

### 1. Payroll cost above normal running

KPMG (May 2012) put the payroll cost for fiscal years 2010 to 2017 at A$1,253.5 million: running costs A$1,008 million, projects A$220.5 million and systems analysis A$25 million. A normal year is taken as fiscal 2010, nine months of which were under the old system: A$59.2 million of running costs and A$5.5 million of projects. Eight such years cost A$518 million, and the rest, A$736 million, is the excess. Low follows the Health Minister in 2013, who called A$1 billion of the total normal operating cost. High also takes out the three months of fiscal 2010 on the new system, at the cost of the year after, and leaves out projects.

| | Formula | Gives | Stored, AUD of 2012 |
|---|---|---|---|
| low | `kpmg_total - normal_in_total` | 253,500,000 | 253,000,000 |
| central | `kpmg_total - years * normal_year` | 735,900,000 | 736,000,000 |
| high | `kpmg_total - years * normal_year_old` | 960,700,000 | 961,000,000 |

To 2025 US dollars: divide by 0.9658 AUD for a dollar, then multiply by 1.4022 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `kpmg_total` | 1,253,500,000 | AUD | [KPMG Review of the Queensland Health Payroll System, May 2012](https://apps.parliament.qld.gov.au/find?id=5413T3168) “The total cost of the QH Payroll system between FY10 and the end of FY17 is estimated to be $1,253.5m” Operations A$1,008.0 million, projects A$220.5 million, systems analysis A$25.0 million (https://delimiter.com.au/wp-content/uploads/2012/06/KPMG_audit.pdf). |
| `running_2010` | 59,200,000 | AUD a year | [KPMG Review of the Queensland Health Payroll System, May 2012](https://delimiter.com.au/wp-content/uploads/2012/06/KPMG_audit.pdf) “59.2” From the chart: running costs of fiscal 2010. |
| `years` | 8 | years | **Our judgement.** Fiscal years 2010 to 2017. |
| `normal_in_total` | 1,000,000,000 | AUD | [Queensland Health Minister, parliamentary answer 2013](https://apps.parliament.qld.gov.au/find?id=5413T3168) “the $1.253 billion cost that KPMG estimated included $1 billion for normal operating costs over seven years” The answer says seven years; KPMG covers eight. |
| `projects_2010` | 5,500,000 | AUD | [KPMG Review of the Queensland Health Payroll System, May 2012](https://delimiter.com.au/wp-content/uploads/2012/06/KPMG_audit.pdf) From the chart: project costs of fiscal 2010. |
| `running_2011` | 127,000,000 | AUD | [KPMG Review of the Queensland Health Payroll System, May 2012](https://delimiter.com.au/wp-content/uploads/2012/06/KPMG_audit.pdf) From the chart: running costs of fiscal 2011, the first full year of the new system. |
| `months_new` | 3 | months | **Our judgement.** The new system went live in March 2010, so about three months of fiscal 2010 ran on it. |
| `normal_year` | 64,700,000 | AUD a year | `running_2010 + projects_2010` Whole payroll cost of fiscal 2010. |
| `normal_year_old` | 36,600,000 | AUD a year | `(running_2010 - months_new * running_2011 / 12) * 12 / (12 - months_new)` Running cost of the nine months on the old system, for a full year. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Payroll cost above normal running | The whole cost of fiscal 2010 stands for a normal year. | It is the last year mostly under the old system. It includes three costly months of the new one, which makes the excess too small. No growth of normal costs is allowed for, which makes it too large. | Take the Minister's A$1 billion as normal cost. *Disputed:* A reviewer noted that the estimate starts from the same published cost it is compared with. | −$701M |
| Payroll cost above normal running | The often quoted A$1.2 billion is not used as the loss. | It is the whole cost of running the payroll for eight years. | Use the whole cost. | +$751M |
| Payroll cost above normal running | Forecast costs to 2017 are counted. | The payroll was already known to need the extra staff until it was replaced, and KPMG based the forecast on that. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in sources opened.

Serious injuries: 0 / 0 / 0 (low / central / high). None reported in sources opened.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The often quoted A$1.2 billion is the whole cost of running the payroll for eight years, not the cost of the failure. The excess over normal running is about A$780 million, just above $1 billion in 2025 dollars, and depends on what a normal payroll would have cost.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Commission of Inquiry report](https://cabinet.qld.gov.au/documents/2013/aug/health%20payroll%20response/Attachments/Report.pdf) | total_economic | AUD 1,200,000,000 (2012) | Forecast eight-year cost including some operating cost a working system would also incur |
| [KPMG Review of the Queensland Health Payroll System, May 2012](https://apps.parliament.qld.gov.au/find?id=5413T3168) | total_economic | AUD 1,253,500,000 (2012) | Full cost of running and fixing the payroll over eight fiscal years, partly forecast. It includes the cost of a normal payroll. |
