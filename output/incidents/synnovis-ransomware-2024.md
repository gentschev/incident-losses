# Synnovis pathology ransomware

`synnovis-ransomware-2024` · cyber · started 2024-06-03 · confidence medium

Ransomware stopped blood testing for major London hospitals. More than 10,000 appointments and 1,700 operations were postponed and one patient death was partly attributed to the attack.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $38.6M | $53.7M | $80.8M |
| Loss to society | $38.6M | $53.7M | $80.8M |
| Loss to those harmed, lives and injuries priced | $38.9M | $59.6M | $114M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Laboratory company's response costs: response_cleanup | 21.9 | 27.4 | 34.2 | 1 | adopted |
| 2 | Laboratory activity affected: business_interruption | 12.3 | 15.3 | 19.2 | 1 | adopted |
| 3 | Postponed hospital care: health_care | 4.4 | 11.0 | 27.4 | 1 | calculated |

### 1. Laboratory company's response costs

Pay £5.6 million, other running costs £5.8 million, IT rebuild £6.3 million and other £3.2 million, from the accounts. Low and high are the standard range for booked costs (0.8 and 1.25 times).

| | Formula | Gives | Stored, GBP of 2024 |
|---|---|---|---|
| low | `(pay + nonpay + it_build + other) * range_reported_low` | 16,720,000 | 16,700,000 |
| central | `pay + nonpay + it_build + other` | 20,900,000 | 20,900,000 |
| high | `(pay + nonpay + it_build + other) * range_reported_high` | 26,125,000 | 26,100,000 |

To 2025 US dollars: divide by 0.7824 GBP for a dollar, then multiply by 1.0263 (US consumer prices).

### 2. Laboratory activity affected

Activity affected by the attack, from the accounts. Low and high are the standard range for booked costs (0.8 and 1.25 times). Hospitals had to postpone the tests, so nobody replaced this work at once and the share is 1.

| | Formula | Gives | Stored, GBP of 2024 |
|---|---|---|---|
| low | `(activity) * range_reported_low` | 9,360,000 | 9,360,000 |
| central | `activity` | 11,700,000 | 11,700,000 |
| high | `(activity) * range_reported_high` | 14,625,000 | 14,600,000 |

To 2025 US dollars: divide by 0.7824 GBP for a dollar, then multiply by 1.0263 (US consumer prices).

### 3. Postponed hospital care

Hospitals: 10,152 appointments and 1,710 procedures postponed, at assumed costs of about £150 and £4,000 each. Low and high are the standard range for an amount that rests on our own assumption (0.4 and 2.5 times). Most were done later, but the staff and rooms of the day were lost.

| | Formula | Gives | Stored, GBP of 2024 |
|---|---|---|---|
| low | `(appointments * appointment_cost + procedures * procedure_cost) * range_allowance_low` | 3,345,120 | 3,350,000 |
| central | `appointments * appointment_cost + procedures * procedure_cost` | 8,362,800 | 8,360,000 |
| high | `(appointments * appointment_cost + procedures * procedure_cost) * range_allowance_high` | 20,907,000 | 20,900,000 |

To 2025 US dollars: divide by 0.7824 GBP for a dollar, then multiply by 1.0263 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `pay` | 5,600,000 | GBP | [Synnovis accounts, via Digital Health](https://www.digitalhealth.net/2025/01/cyber-attack-cost-synnovis-estimated-32-7m-in-2024/) Pay costs, 2024. |
| `nonpay` | 5,800,000 | GBP | [Synnovis accounts, via Digital Health](https://www.digitalhealth.net/2025/01/cyber-attack-cost-synnovis-estimated-32-7m-in-2024/) Other running costs. |
| `it_build` | 6,300,000 | GBP | [Synnovis accounts, via Digital Health](https://www.digitalhealth.net/2025/01/cyber-attack-cost-synnovis-estimated-32-7m-in-2024/) IT rebuild. |
| `other` | 3,200,000 | GBP | [Synnovis accounts, via Digital Health](https://www.digitalhealth.net/2025/01/cyber-attack-cost-synnovis-estimated-32-7m-in-2024/) Other operational costs. |
| `activity` | 11,700,000 | GBP | [Synnovis accounts, via Digital Health](https://www.digitalhealth.net/2025/01/cyber-attack-cost-synnovis-estimated-32-7m-in-2024/) Cyber affected activity. |
| `appointments` | 10,152 | appointments | NHS England figures, in the press coverage kept with the record (no link kept) “10,152 acute outpatient appointments and 1,710 elective procedures postponed” |
| `procedures` | 1,710 | procedures | NHS England figures, in the press coverage kept with the record (no link kept) “10,152 acute outpatient appointments and 1,710 elective procedures postponed” |
| `appointment_cost` | 150 | GBP | **Our judgement.** Assumed. About what the health service pays for an outpatient visit. |
| `procedure_cost` | 4,000 | GBP | **Our judgement.** Assumed. About what the health service pays for a planned operation with a short stay. |

Standard values from `data/cost_model.toml`: `range_allowance_high` = 2.5, `range_allowance_low` = 0.4, `range_reported_high` = 1.25, `range_reported_low` = 0.8.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Laboratory activity affected | All of it is a loss to society. | Hospitals had to postpone the tests, so nobody replaced this work at once. |  |  |

## Lives and injuries

Deaths: 0 / 1 / 1 (low / central / high). King's College Hospital said one patient died partly because of a long wait for a blood test result. The attack was one of several contributing factors.

Serious injuries: 2 / 2 / 13 (low / central / high). Local health board: 2 cases of severe harm and 11 of moderate harm.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The death and injuries are likely to outweigh the financial loss once lives are valued.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Synnovis accounts, via Digital Health](https://www.digitalhealth.net/2025/01/cyber-attack-cost-synnovis-estimated-32-7m-in-2024/) | total_economic | GBP 32,700,000 (2024) | Cost to the laboratory company only. Excludes costs at the hospitals and harm to patients. |
