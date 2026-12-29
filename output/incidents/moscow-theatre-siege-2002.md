# Moscow theatre siege

`moscow-theatre-siege-2002` · terrorism_cbrn · started 2002-10-23 · confidence low

Attackers took more than 900 hostages; security forces pumped in an anaesthetic gas that caused nearly all the hostage deaths.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $4.67M | $11.7M | $29.2M |
| Loss to society | $4.67M | $11.7M | $29.2M |
| Loss to those harmed, lives and injuries priced | $374M | $902M | $2.77B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Treating poisoned hostages: health_care | 0.7 | 1.7 | 4.4 | 1 | assumed |
| 2 | Theatre refurbishment: property_damage | 2.0 | 4.9 | 12.3 | 1 | assumed |
| 3 | Security operation: response_cleanup | 2.0 | 5.0 | 12.5 | 1 | assumed |

### 1. Treating poisoned hostages

Treatment of the poisoned hostages. Allowance: 650 people for ten days at $150 a day. No figure was found. Low and high are the standard range for an allowance.

| | Formula | Gives | Stored, USD of 2002 |
|---|---|---|---|
| low | `care_sum * range_allowance_low` | 390,000 | 390,000 |
| central | `care_sum` | 975,000 | 975,000 |
| high | `care_sum * range_allowance_high` | 2,437,500 | 2,440,000 |

To 2025 US dollars: multiply by 1.7898 (US consumer prices).

### 2. Theatre refurbishment

Theatre refurbishment. Allowance: a hall of about 1,100 seats at $2,500 a seat. No figure was found. Low and high are the standard range for an allowance.

| | Formula | Gives | Stored, USD of 2002 |
|---|---|---|---|
| low | `seats * seat_cost * range_allowance_low` | 1,100,000 | 1,100,000 |
| central | `seats * seat_cost` | 2,750,000 | 2,750,000 |
| high | `seats * seat_cost * range_allowance_high` | 6,875,000 | 6,880,000 |

To 2025 US dollars: multiply by 1.7898 (US consumer prices).

### 3. Security operation

Security operation and inquiry. Allowance: 2,000 people for four days at $100, and $2M for identifying the dead and the criminal case. No figure was found. Low and high are the standard range for an allowance.

| | Formula | Gives | Stored, USD of 2002 |
|---|---|---|---|
| low | `operation_sum * range_allowance_low` | 1,120,000 | 1,120,000 |
| central | `operation_sum` | 2,800,000 | 2,800,000 |
| high | `operation_sum * range_allowance_high` | 7,000,000 | 7,000,000 |

To 2025 US dollars: multiply by 1.7898 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `treated` | 650 | people | **Our judgement.** Allowance. Most of the more than 900 hostages were taken to hospital. |
| `treated_days` | 10 | days | **Our judgement.** Allowance. Many left within days, some stayed for weeks. |
| `hospital_day` | 150 | USD a day | **Our judgement.** Allowance. Russian hospital costs of 2002, intensive care included. |
| `seats` | 1,100 | seats | **Our judgement.** About the size of the hall. |
| `seat_cost` | 2,500 | USD a seat | **Our judgement.** Allowance. New seats, stage, sound and interior after the fighting. |
| `forces` | 2,000 | people | **Our judgement.** Allowance. Police, soldiers and special forces around the theatre. |
| `force_days` | 4 | days | **Our judgement.** The siege lasted from 23 to 26 October. |
| `force_cost` | 100 | USD a day | **Our judgement.** Allowance. Pay, transport and equipment at Russian costs. |
| `inquiry` | 2,000,000 | USD | **Our judgement.** Allowance. Identifying the dead and the criminal case, which ran for years. |
| `care_sum` | 975,000 | USD | `treated * treated_days * hospital_day`  |
| `operation_sum` | 2,800,000 | USD | `forces * force_days * force_cost + inquiry`  |

Standard values from `data/cost_model.toml`: `range_allowance_high` = 2.5, `range_allowance_low` = 0.4.

## Judgement calls

None recorded beyond the general rules.

## Lives and injuries

Deaths: 125 / 125 / not known (low / central / high). 125 hostages (European Court of Human Rights). Victims' groups claim more; not opened.

Serious injuries: not known / 650 / not known (low / central / high). Nearly 650 freed hostages were still in hospital after the siege (BBC, October 2002).

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

No published economic total was found.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [European Court of Human Rights, Finogenov and others v. Russia](https://hudoc.echr.coe.int/app/conversion/pdf/?filename=003-3787637-4335744.pdf&id=003-3787637-4335744&library=ECHR) | settlement_compensation | EUR 1,254,000 (2011) | Award to 64 applicants for suffering, not a measure of loss. |
