# Canada Phoenix federal pay system failure

`phoenix-pay-2016` · software_it · started 2016-02 · confidence medium

A new federal payroll system produced pay errors for a large share of public servants for a decade.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $1.57B | $1.95B | $2.17B |
| Loss to society | $1.57B | $1.95B | $2.17B |
| Loss to those harmed, lives and injuries priced | $1.57B | $1.95B | $2.17B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Cost above normal payroll running: response_cleanup | 1,573.6 | 1,952.6 | 2,174.4 | 1 | calculated |

### 1. Cost above normal payroll running

The department (2026) reports C$3.51 billion spent from 2016 to March 2025 to run, improve and stabilise the system, and C$980.7 million for the two fiscal years to March 2027. Normal running was planned at C$160 million a year (Treasury Board, 2018): C$1.44 billion for nine years and C$320 million for two. The excess is C$2.73 billion. Low is the C$2.2 billion of unplanned cost to 2023 (Senate committee, 2018). High adds the C$309 million spent to develop the system.

| | Formula | Gives | Stored, CAD of 2025 |
|---|---|---|---|
| low | `unplanned_to_2023` | 2,200,000,000 | 2,200,000,000 |
| central | `spent_to_2025 + next_two_years - planned_yearly * (years_to_2025 + years_after)` | 2,730,700,000 | 2,730,000,000 |
| high | `spent_to_2025 + next_two_years - planned_yearly * (years_to_2025 + years_after) + development_cost` | 3,039,700,000 | 3,040,000,000 |

To 2025 US dollars: divide by 1.398 CAD for a dollar, then multiply by 1.0000 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `spent_to_2025` | 3,510,000,000 | CAD | [Public Services and Procurement Canada, February 2026](https://www.facebook.com/CanadianHeritageHub/posts/pspc-shares-data-on-overpaid-employees-private-contracts-pay-centre-staffingfebr/772766962551711) “between 2016 and March 2025, the government invested $3.51 billion to run, improve and stabilize the system, and reduce the backlog of pay issues” |
| `next_two_years` | 980,700,000 | CAD | [CBC citing Public Services and Procurement Canada](https://www.cbc.ca/news/canada/ottawa/here-s-what-a-decade-of-the-phoenix-pay-crisis-looks-like-in-numbers-9.7095395) “allocated about $980.7 million toward running Phoenix” Allocation for 2025-26 and 2026-27. |
| `planned_yearly` | 160,000,000 | CAD | [Treasury Board of Canada Secretariat, response to the Auditor General](https://www.canada.ca/en/treasury-board-secretariat/corporate/reports/tbs-response-oag-report-phoenix-pay-problems.html) “Estimated annual operating costs for pay administration across all departments include planned costs of $160.0 million and unplanned costs of $326.6 million.” |
| `years_to_2025` | 9 | years | **Our judgement.** Fiscal years from 2016 to March 2025. |
| `years_after` | 2 | years | **Our judgement.** The two fiscal years to March 2027. |
| `unplanned_to_2023` | 2,200,000,000 | CAD | [Standing Senate Committee on National Finance, 2018](https://sencanada.ca/content/sen/committee/421/NFFN/Reports/NFFN_Phoenix_Report_32_WEB_e.pdf) “total unplanned costs to operate and stabilize the Phoenix pay system are estimated to be approximately $2.2 billion” 2016-17 to 2022-23. |
| `development_cost` | 309,000,000 | CAD | [CBC citing Public Services and Procurement Canada](https://www.cbc.ca/news/canada/ottawa/here-s-what-a-decade-of-the-phoenix-pay-crisis-looks-like-in-numbers-9.7095395) “That includes the initial development cost of $309 million.” |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Cost above normal payroll running | Normal running is taken out at the planned C$160 million a year. | A working payroll would have cost this anyway. | Take nothing out. | +$1.26B |
| Cost above normal payroll running | Development cost is only in the high case. | The replacement and the original system are spending that would have happened. | Include it centrally. | +$221M |
| Cost above normal payroll running | Money allocated to March 2027 is counted, although not yet spent. | No reason on record. | Count only spending to March 2025. | −$473M |
| the whole record | Overpayments of C$3.6 billion are left out. | They are transfers. |  |  |
| the whole record | The C$4.8 billion internal cost is not used as it is. | It includes development and the normal cost of running a payroll. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in sources opened.

Serious injuries: 0 / 0 / 0 (low / central / high). None reported in sources opened.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Overpayments ($3.6B) are transfers. Replacement system is mitigation.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [CBC citing Public Services and Procurement Canada](https://www.cbc.ca/news/canada/ottawa/here-s-what-a-decade-of-the-phoenix-pay-crisis-looks-like-in-numbers-9.7095395) | response_cleanup | CAD 4,800,000,000 (2025) | Internal cost including development and running |
| [Public Services and Procurement Canada, February 2026](https://www.facebook.com/CanadianHeritageHub/posts/pspc-shares-data-on-overpaid-employees-private-contracts-pay-centre-staffingfebr/772766962551711) | response_cleanup | CAD 3,510,000,000 (2025) | Spending from 2016 to March 2025. Includes the normal cost of running a payroll. |
| [Treasury Board of Canada Secretariat, response to the Auditor General](https://www.canada.ca/en/treasury-board-secretariat/corporate/reports/tbs-response-oag-report-phoenix-pay-problems.html) | other | CAD 160,000,000 (2018) | Planned yearly cost of running pay administration. Used as the normal cost to subtract. It is not a loss. |
