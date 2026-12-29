# Flash Airlines Flight 604

`flash-airlines-604-2004` · transport · started 2004-01-03 · confidence low

A chartered Boeing 737-300 rolled out of control after a night take-off and fell into the sea. Egypt and the US and French investigators disagreed on the cause.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $22.5M | $42.2M | $95.8M |
| Loss to society | $22.5M | $42.2M | $95.8M |
| Loss to those harmed, lives and injuries priced | $331M | $788M | $2.19B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Aircraft destroyed: property_damage | 11.8 | 19.8 | 33.6 | 1 | adjusted |
| 2 | Search, recovery and investigation: response_cleanup | 10.1 | 19.8 | 47.2 | 1 | calculated |
| 3 | Payments to families: death_injury_compensation (beside the loss, not added) | 53.0 | 88.3 | 150.2 | 0 | assumed |
| 4 | Lawyers and administration: legal_admin | 0.5 | 2.6 | 15.0 | 1 | calculated |

### 1. Aircraft destroyed

Aircraft at market value: this type was worth $15.3 million at 5 years and $12.2 million at 10 (Aircraft Value Analysis Company, October 2003); this one was 11, and the straight line gives $11.6 million. No insured value was found. Low and high are the standard range for an estimate (0.6 and 1.7 times).

| | Formula | Gives | Stored, USD of 2004 |
|---|---|---|---|
| low | `(value_10_years - (value_5_years - value_10_years) * (age - 10) / 5) * range_estimate_low` | 6,948,000 | 6,950,000 |
| central | `value_10_years - (value_5_years - value_10_years) * (age - 10) / 5` | 11,580,000 | 11,600,000 |
| high | `(value_10_years - (value_5_years - value_10_years) * (age - 10) / 5) * range_estimate_high` | 19,686,000 | 19,700,000 |

To 2025 US dollars: multiply by 1.7045 (US consumer prices).

### 2. Search, recovery and investigation

Accident investigation at the FAA average for a major accident, $3.5M in 2004 prices; low takes 0.6 times, high the older FAA figure, $9.0M. For rescue, identification and return of the dead we allow $10,000 a person in 2020 prices, $1.1M here (low 0.4, high 2.5 times). Underwater recovery cost $1M (French investigation bureau). A month at sea by French Navy and chartered ships is our allowance, $6M.

| | Formula | Gives | Stored, USD of 2004 |
|---|---|---|---|
| low | `faa_major_2023 * cpi(2023, 2004) * range_estimate_low + people_on_board * cost_per_person_2020 * cpi(2020, 2004) * range_allowance_low + underwater + sea_days * ship_day * range_allowance_low` | 5,921,120 | 5,920,000 |
| central | `faa_major_2023 * cpi(2023, 2004) + people_on_board * cost_per_person_2020 * cpi(2020, 2004) + underwater + sea_days * ship_day` | 11,561,906 | 11,600,000 |
| high | `faa_older_2002 * cpi(2002, 2004) + people_on_board * cost_per_person_2020 * cpi(2020, 2004) * range_allowance_high + underwater + sea_days * ship_day * range_allowance_high` | 27,675,221 | 27,700,000 |

To 2025 US dollars: multiply by 1.7045 (US consumer prices).

### 3. Payments to families

The insurer pledged $350,000 for each of 148 people. What was paid in the end is not public. Low and high are the standard range for an estimate (0.6 and 1.7 times).

| | Formula | Gives | Stored, USD of 2004 |
|---|---|---|---|
| low | `(pledge_each * dead) * range_estimate_low` | 31,080,000 | 31,100,000 |
| central | `pledge_each * dead` | 51,800,000 | 51,800,000 |
| high | `(pledge_each * dead) * range_estimate_high` | 88,060,000 | 88,100,000 |

To 2025 US dollars: multiply by 1.7045 (US consumer prices).

### 4. Lawyers and administration

Lawyers and administration: 3 percent (1 to 10) of the payments to victims, the rate for settlements outside US injury suits.

| | Formula | Gives | Stored, USD of 2004 |
|---|---|---|---|
| low | `payments_low * legal_other_low` | 310,800 | 311,000 |
| central | `payments_central * legal_other_central` | 1,554,000 | 1,554,000 |
| high | `payments_high * legal_other_high` | 8,806,000 | 8,810,000 |

To 2025 US dollars: multiply by 1.7045 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `value_10_years` | 12,200,000 | USD | [Aircraft Value Analysis Company, 737-300, 2003](https://aviationstrategy.aero/newsletter/Nov-2003/4/Jet-values-and-lease-rates) “737-300 (LGW) \| 15.3 \| 12.2” Market value of a ten-year-old aircraft of this type; this one was built in 1992. |
| `payments_low` | 31,080,000 | USD | `(pledge_each * dead) * range_estimate_low` Payments, low case. |
| `pledge_each` | 350,000 | USD a person | [Al-Sharq Insurance, reported by News24, 2004](https://www.news24.com/350-000-per-crash-family-20040108) “pledged on Thursday to pay $350 000 dollars in compensation to each of the families of the 148 people” |
| `dead` | 148 | people | [Same News24 report](https://www.news24.com/350-000-per-crash-family-20040108) “families of the 148 people” |
| `payments_high` | 88,060,000 | USD | `(pledge_each * dead) * range_estimate_high` Payments, high case. |
| `value_5_years` | 15,300,000 | USD | [Aircraft Value Analysis Company, 737-300, 2003](https://aviationstrategy.aero/newsletter/Nov-2003/4/Jet-values-and-lease-rates) “737-300 (LGW) \| 15.3 \| 12.2” Market value at five years. |
| `age` | 11 | years | **Our judgement.** Built in 1992. |
| `faa_major_2023` | 5,616,743 | USD 2023 | [FAA benefit-cost guidance, accident investigation costs](https://www.faa.gov/regulations_policies/policy_guidance/benefit_cost/econ-value-section-8-accident-investigation-costs.pdf) “Major ... Total Public and Private Sector Accident Investigation Cost ($2023) $5,616,743” Average public and private cost of investigating a major accident. |
| `faa_older_2002` | 8,546,900 | USD 2002 | [Older FAA values, report by GRA, 2007](http://large.stanford.edu/courses/2025/ph240/ameglio1/docs/gra-oct07.pdf) Average cost of investigating a major accident in an earlier guide of the FAA. Used in the high case. |
| `people_on_board` | 148 | people | **Our judgement.** All on board and, where the crash killed people on the ground, those too. |
| `cost_per_person_2020` | 10,000 | USD 2020 a person | **Our judgement.** Allowance. Rescue, identification and return of the dead. The Dutch state spent about ten times that for each victim of flight MH17, which is an extreme case. |
| `underwater` | 1,000,000 | USD | French investigation bureau, as given in the basis (no link kept) Underwater recovery. |
| `sea_days` | 30 | days | **Our judgement.** About a month at sea. |
| `ship_day` | 200,000 | USD a day | **Our judgement.** Allowance. Two or three navy and chartered ships. The surface search for Air France 447 cost about fifteen times as much in all, with ships and aircraft of three states. |
| `payments_central` | 51,800,000 | USD | `pledge_each * dead` Payments, central case. |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01, `range_allowance_high` = 2.5, `range_allowance_low` = 0.4, `range_estimate_high` = 1.7, `range_estimate_low` = 0.6.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Aircraft destroyed | Market value is read off a straight line through the values at five and ten years. | The same method as in the other crash records. The $550M insurance limit is not a loss and is not used. |  |  |

## Lives and injuries

Deaths: 148 / 148 / 148 (low / central / high). All aboard: 135 passengers and 13 crew (final report).

Serious injuries: 0 / 0 / 0 (low / central / high). No survivors.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Drawn at position 16 of 46 passenger airliner crashes with 100 or more deaths since 2000 in EM-DAT. A published $550M is the insurance limit, not a loss.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [French investigation bureau working group](https://bea.aero/fileadmin/uploads/tx_elyextendttnews/flight.data.recovery.working.group.final.report_03.pdf) | response_cleanup | USD 1,000,000 (2004) | Underwater recovery only, from a table of past operations; the row reads 1 in the cost column. Leaves out the navies. |
| [Aircraft Value Analysis Company, 737-300](https://aviationstrategy.aero/newsletter/Nov-2003/4/Jet-values-and-lease-rates) | direct_damage | USD 12,200,000 (2003) | Market value of a ten-year-old aircraft of this type; this one was built in 1992. |
| [Al-Sharq Insurance, News24](https://www.news24.com/350-000-per-crash-family-20040108) | settlement_compensation | USD 51,800,000 (2004) | Our multiplication: $350,000 pledged for each of 148 people. |
