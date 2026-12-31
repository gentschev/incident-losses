# Change Healthcare ransomware

`change-healthcare-2024` · cyber · started 2024-02-21 · confidence medium

Ransomware took down a UnitedHealth unit that handles 15 billion health transactions a year, worth about $1.5 trillion in claims. Pharmacies and hospitals could not bill for weeks and data on about 190 million people were taken.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $3.36B | $5.63B | $10.7B |
| Loss to society | $2.38B | $3.63B | $6.38B |
| Loss to those harmed, lives and injuries priced | $3.36B | $5.63B | $10.7B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | UnitedHealth's direct response cost: response_cleanup | 1,395.8 | 1,621.6 | 2,032.1 | 1 | calculated |
| 2 | UnitedHealth's lost revenue: business_interruption | 712.3 | 889.8 | 889.8 | 0.5 | adopted |
| 3 | Losses at hospitals, doctors, pharmacies: other_loss | 1,252.1 | 3,120.0 | 7,800.0 | 0.5 | calculated |

### 1. UnitedHealth's direct response cost

UnitedHealth booked $2,223 million of direct response cost for 2024. About $640 million of it was extra medical claims paid because care reviews were suspended, which is a transfer, and is taken off. Low also takes off the cost of $9 billion of free loans, about half a year at 5 percent. High adds a quarter, the standard for booked costs. Includes notices to about 190 million people.

| | Formula | Gives | Stored, USD of 2024 |
|---|---|---|---|
| low | `direct_response - extra_claims - loans * loan_years * loan_rate` | 1,358,000,000 | 1,360,000,000 |
| central | `direct_response - extra_claims` | 1,583,000,000 | 1,580,000,000 |
| high | `(direct_response - extra_claims) * range_reported_high` | 1,978,750,000 | 1,980,000,000 |

To 2025 US dollars: multiply by 1.0263 (US consumer prices).

### 2. UnitedHealth's lost revenue

UnitedHealth's own figure for lost revenue while it kept its costs (10-K, fiscal 2024). Low takes off a fifth, the standard for reported amounts, because part would have been lost anyway. Clients moved to rival clearinghouses in part, so the share is 0.5.

| | Formula | Gives | Stored, USD of 2024 |
|---|---|---|---|
| low | `lost_revenue * range_reported_low` | 693,600,000 | 694,000,000 |
| central | `lost_revenue` | 867,000,000 | 867,000,000 |
| high | `lost_revenue` | 867,000,000 | 867,000,000 |

To 2025 US dollars: multiply by 1.0263 (US consumer prices).

### 3. Losses at hospitals, doctors, pharmacies

Hospitals, doctors and pharmacies. Nobody measured this loss. About $375 billion of claims pass through in a quarter (US Office of Financial Research); four weeks of standstill held up about $115 billion. Three parts are counted. Care never paid: one percent of the stuck claims, $1.2 billion. Waiting: a month of interest at 8.5 percent on what free loans and advances did not cover, $0.7 billion. Extra paperwork: half of the normal cost of collecting, which is about 2 percent of revenue, $1.2 billion. The one percent and the half are our assumptions. Low and high are the standard range for an amount that rests on our own assumption (0.4 and 2.5 times). Care never paid is money that insurers kept, and paperwork is a real cost, so the share for society is half. Doubtful loans of $799 million are not added because they move this same loss to UnitedHealth.

| | Formula | Gives | Stored, USD of 2024 |
|---|---|---|---|
| low | `(unpaid_care + waiting_cost + extra_staff) * range_allowance_low` | 1,215,316,391 | 1,220,000,000 |
| central | `unpaid_care + waiting_cost + extra_staff` | 3,038,290,977 | 3,040,000,000 |
| high | `(unpaid_care + waiting_cost + extra_staff) * range_allowance_high` | 7,595,727,442 | 7,600,000,000 |

To 2025 US dollars: multiply by 1.0263 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `direct_response` | 2,223,000,000 | USD | [UnitedHealth Group 8-K, fourth quarter 2024](https://www.sec.gov/Archives/edgar/data/731766/000073176625000022/a2024q4exhibit991.htm) “Total direct response costs - cyberattack ... $2,223” Direct response costs for 2024. |
| `extra_claims` | 640,000,000 | USD | [UnitedHealth Group 10-K, fiscal 2024](https://www.sec.gov/Archives/edgar/data/731766/000073176625000063/unh-20241231.htm) “medical costs related to the temporary suspension of some care management activities were approximately $640 million” Extra claims paid; a transfer. |
| `lost_revenue` | 867,000,000 | USD | [UnitedHealth Group 10-K, fiscal 2024](https://www.sec.gov/Archives/edgar/data/731766/000073176625000063/unh-20241231.htm) “business disruption impacts of $867 million for the year ended December 31, 2024, reflecting lost revenue” |
| `claims_quarter` | 375,000,000,000 | USD | [US Office of Financial Research, brief 24-05](https://www.financialresearch.gov/briefs/files/OFRBrief-24-05-change-healthcare-cyberattack.pdf) Claims that Change Healthcare passes on in a quarter. |
| `weeks_stopped` | 4 | weeks | **Our judgement.** From 21 February to the return of the claims software in the second half of March 2024. Check: hospitals and doctors on the Kodiak platform sent 37 percent fewer claims than normal in the first weeks, about the share of all US claims that Change handles. |
| `weeks_in_quarter` | 13 | weeks | **Our judgement.** Calendar. |
| `never_paid` | 0.01 | share | **Our judgement.** Allowance. Claims that were filed too late or never. Hospitals lose about 2.5 percent of revenue to final denials in a normal year (Kodiak), and 27 percent of doctors surveyed two months later had claims denied for late filing. One more percent is assumed for the claims that were stuck. |
| `delay_years` | 0.0833 | years | **Our judgement.** One month. Claims waited up to four weeks to be sent, and then in a queue. |
| `interest` | 0.085 | a year | **Our judgement.** US prime rate in 2024. |
| `loans` | 9,000,000,000 | USD | [UnitedHealth Group 10-K, fiscal 2024](https://www.sec.gov/Archives/edgar/data/731766/000073176625000063/unh-20241231.htm) “we provided interest-free loans of more than $9 billion through December 31, 2024” Free loans to providers. Their cost is inside the first row. |
| `advances` | 3,200,000,000 | USD | [US Office of Financial Research, brief 24-05](https://www.financialresearch.gov/briefs/files/OFRBrief-24-05-change-healthcare-cyberattack.pdf) Advance payments by the federal Medicare programme. |
| `collect_cost` | 0.02 | share of claims | [FinThrive, on the benchmark of the Healthcare Financial Management Association](https://finthrive.com/blog/cost-to-collect-vendor-consolidation?hs_amp=true) “HFMA's best-practice benchmark is 2% of net patient revenue” Normal cost of billing and collecting. Many hospitals pay more. |
| `extra_work` | 0.5 | share | **Our judgement.** Allowance. Stuck claims had to be sent again by another route or on paper, checked and chased. Half of the normal cost of collecting is added. 85 percent of doctors surveyed had to add staff time. |
| `loan_years` | 0.5 | years | **Our judgement.** Loans were paid out from March and mostly due from autumn 2024. |
| `loan_rate` | 0.05 | a year | **Our judgement.** What the money would have earned in 2024. |
| `claims_stuck` | 115,384,615,385 | USD | `claims_quarter / weeks_in_quarter * weeks_stopped` Claims held up. |
| `unpaid_care` | 1,153,846,154 | USD | `claims_stuck * never_paid` Care never paid. |
| `waiting_cost` | 730,598,669 | USD | `(claims_stuck - loans - advances) * delay_years * interest` Interest on money that came a month late. |
| `extra_staff` | 1,153,846,154 | USD | `claims_stuck * collect_cost * extra_work` Extra paperwork. |

Standard values from `data/cost_model.toml`: `range_allowance_high` = 2.5, `range_allowance_low` = 0.4, `range_reported_high` = 1.25, `range_reported_low` = 0.8.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| UnitedHealth's direct response cost | Extra medical claims are taken out. | Care reviews were suspended, so those claims are a transfer to providers and patients. | Count all direct response cost. | +$657M |
| UnitedHealth's lost revenue | Lost revenue counts as lost profit, with half a loss to society. | The company kept its costs. Clients moved to rival clearinghouses in part. |  |  |
| Losses at hospitals, doctors, pharmacies | The loss is built from the claims held up, with assumed shares. | Nobody measured it. In surveys 94 percent of hospitals reported financial harm. | Count only the waiting cost, the part that rests least on assumptions. | −$2.37B |
| Losses at hospitals, doctors, pharmacies | Half is a loss to society. | Unpaid care is money insurers kept; paperwork and borrowing are real costs. The split is not known. | *Disputed:* A reviewer would say unpaid care is treated as a resource loss in part here and as a pure transfer in the Ascension record, and should be separated. | not worked out |
| the whole record | Loans to providers and doubtful loans of $799 million are left out. | A loan is not a loss, and the doubtful part moves the same loss to UnitedHealth. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in the sources read.

Serious injuries: 0 / 0 / 0 (low / central / high). No serious injuries reported in the sources read.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Harm to patients from delayed drugs and approvals is not measured. No deaths have been attributed in the sources read, but 74 percent of hospitals reported direct effects on care. Many summaries wrongly add the loans to the loss.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [UnitedHealth Group 8-K, fourth quarter 2024](https://www.sec.gov/Archives/edgar/data/731766/000073176625000022/a2024q4exhibit991.htm) | total_economic | USD 3,090,000,000 (2024) | UnitedHealth's own cost: $2,223 million of direct response and $867 million of lost revenue. The first includes about $640 million of extra medical claims paid because reviews were suspended, which is a transfer to providers and patients. Excludes losses at providers. |
| [Kodiak Solutions, via American Hospital Association testimony](https://docs.house.gov/meetings/IF/IF14/20240416/117150/HHRG-118-IF14-Wstate-RiggiJ-20240416-U1.pdf) | other | USD 6,300,000,000 (2024) | Delay in claims sent by Kodiak's clients in the first weeks. Most was billed later. It is a cash-flow gap and not a loss. |
| [UnitedHealth Group 10-K, fiscal 2024 (emergency loans)](https://www.sec.gov/Archives/edgar/data/731766/000073176625000063/unh-20241231.htm) | other | USD 9,000,000,000 (2024) | Interest-free loans to providers. About $6.2 billion was repaid by the end of 2025. In late 2025 the company set aside $799 million for doubtful provider loans and other balances. A loan is not a loss. |
| [Johansmeyer 2026, selected value](https://strategiccompetition.org/index.php/josc/article/download/22/3/93) | total_economic | USD 1,600,000,000 (2024) | Matches an early UnitedHealth forecast from spring 2024 and was not updated. Now about half the company's own final figure. |
