# Michigan MiDAS unemployment fraud false accusations

`midas-michigan-2013` · software_it · started 2013-10 · confidence low

An auto-adjudication system wrongly accused about 40,000 people of unemployment fraud.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $15.4M | $20.1M | $30.4M |
| Loss to society | $6.9M | $7.43M | $9.28M |
| Loss to those harmed, lives and injuries priced | $15.4M | $20.1M | $30.4M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Seized money never paid back: victim_financial_loss | 8.5 | 12.7 | 21.1 | 0 | calculated |
| 2 | Lawyers and settlement costs: legal_admin | 6.9 | 7.4 | 9.3 | 1 | calculated |
| 3 | Lost homes, cars and jobs: other_loss | not measured | not measured | not measured | not known |  |

### 1. Seized money never paid back

8,205 people were in the class and 3,206 registered and got back at least all that was taken in the period, $1,609 each on average. The other 4,999 at the same average give $8.0 million not repaid. $4.0 million of hardship awards stands for costs such as bankruptcy and repossession. High is the whole settlement. The refunds of up to $21 million from 2017 and the settlement's repayments are not a remaining loss.

| | Formula | Gives | Stored, USD of 2023 |
|---|---|---|---|
| low | `(class_size - registered) * paid_economic / registered` | 8,045,323 | 8,000,000 |
| central | `(class_size - registered) * paid_economic / registered + hardship` | 12,045,323 | 12,000,000 |
| high | `settlement` | 20,000,000 | 20,000,000 |

To 2025 US dollars: multiply by 1.0566 (US consumer prices).

### 2. Lawyers and settlement costs

Class lawyers' fee and costs of about $6.5 million and $0.5 million to run the settlement. Low leaves out the running cost. The state's own defence cost and its review of past cases are not published. High is the standard range for booked costs and leaves some room for them.

| | Formula | Gives | Stored, USD of 2023 |
|---|---|---|---|
| low | `class_fee + class_costs` | 6,527,112 | 6,530,000 |
| central | `class_fee + class_costs + running_settlement` | 7,027,112 | 7,030,000 |
| high | `range_reported_high * (class_fee + class_costs + running_settlement)` | 8,783,890 | 8,780,000 |

To 2025 US dollars: multiply by 1.0566 (US consumer prices).

### 3. Lost homes, cars and jobs

Lost homes, repossessed cars, bankruptcies and lost jobs beyond the hardship awards. Reported by claimants and by the University of Michigan, but not measured.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `class_size` | 8,205 | people | [Class lawyers in the Bauserman case, motion for final approval, 2023](https://uiaclassaction.com/wp-content/uploads/2023/12/Bauserman-Final-Approval-Brief-FINAL-1.pdf) “identified 8,205 known class members and received 3,206 registrations” |
| `registered` | 3,206 | people | [Class lawyers in the Bauserman case, motion for final approval, 2023](https://uiaclassaction.com/wp-content/uploads/2023/12/Bauserman-Final-Approval-Brief-FINAL-1.pdf) “identified 8,205 known class members and received 3,206 registrations” |
| `paid_economic` | 5,159,693 | USD | [Class lawyers in the Bauserman case, motion for final approval, 2023](https://uiaclassaction.com/wp-content/uploads/2023/12/Bauserman-Final-Approval-Brief-FINAL-1.pdf) “The total amount of economic awards will be at least $5,159,693.27.” $1,609 each. |
| `hardship` | 4,000,000 | USD | [Class lawyers in the Bauserman case, motion for final approval, 2023](https://uiaclassaction.com/wp-content/uploads/2023/12/Bauserman-Final-Approval-Brief-FINAL-1.pdf) “The total amount of the hardship awards is $4,000,000.” 968 people. |
| `settlement` | 20,000,000 | USD | [Michigan Attorney General, October 2022](https://www.michigan.gov/ag/news/press-releases/2022/10/20/som-settlement-reached-in-class-action-lawsuit-alleging-false-accusations-of-unemployment-fraud) “$20 million settlement” |
| `running_settlement` | 500,000 | USD | [Class lawyers in the Bauserman case, motion for final approval, 2023](https://uiaclassaction.com/wp-content/uploads/2023/12/Bauserman-Final-Approval-Brief-FINAL-1.pdf) “a set-aside of $500,000 to fund the administration of the settlement” |
| `class_fee` | 6,487,112 | USD | [Motion for final approval, December 2023](https://uiaclassaction.com/wp-content/uploads/2023/12/Bauserman-Final-Approval-Brief-FINAL-1.pdf) “attorney fees in the amount of $6,487,111.88” Without the interest that was also asked for. |
| `class_costs` | 40,000 | USD | [Motion for final approval, December 2023](https://uiaclassaction.com/wp-content/uploads/2023/12/Bauserman-Final-Approval-Brief-FINAL-1.pdf) About 40,000 dollars of costs. |

Standard values from `data/cost_model.toml`: `range_reported_high` = 1.25.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Seized money never paid back | People who did not register are given the same average loss as those who did. | Their losses are not published. | Leave them out and count the hardship awards alone. | −$8.45M |

## Lives and injuries

Deaths: not known (low / central / high). Deaths have been publicly linked or alleged; no count verified.

Serious injuries: not known (low / central / high). Not established.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Refunded money is not counted. What remains is money never paid back, hardship awards and legal cost. Lost homes, jobs and bankruptcies are not measured, so the total is too low.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Michigan Attorney General](https://www.michigan.gov/ag/news/press-releases/2022/10/20/som-settlement-reached-in-class-action-lawsuit-alleging-false-accusations-of-unemployment-fraud) | settlement_compensation | USD 20,000,000 (2022) | Class settlement; repayments of seized money separate |
| [Bauserman class counsel, motion for final approval](https://uiaclassaction.com/wp-content/uploads/2023/12/Bauserman-Final-Approval-Brief-FINAL-1.pdf) | victim_financial_loss | USD 5,159,693 (2023) | Payments to 3,206 registered of 8,205 known class members |
