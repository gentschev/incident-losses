# Robodebt automated debt recovery (Australia)

`robodebt-2015` · software_it · started 2015-07 · confidence medium

An income-averaging system raised unlawful welfare debts against hundreds of thousands of people.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $413M | $689M | $898M |
| Loss to society | $413M | $596M | $805M |
| Loss to those harmed, lives and injuries priced | $413M | $689M | $898M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Running and unwinding the scheme: other_loss | 404.1 | 550.3 | 759.7 | 1 | calculated |
| 2 | Second settlement: lawyers and running costs: legal_admin | 8.4 | 45.8 | 45.8 | 1 | calculated |
| 3 | First settlement, for wrongly held money: victim_financial_loss | 0.0 | 92.5 | 92.5 | 0 | calculated |
| 4 | Second settlement, for harm: death_injury_compensation (beside the loss, not added) | 295.8 | 295.8 | 295.8 | 0 | adopted |

### 1. Running and unwinding the scheme

Cost of running, defending and unwinding the scheme. The Royal Commission puts all costs at A$971 million, without refunds. Taking off the A$112 million settlement, but keeping its A$8 million of lawyers' fees, leaves A$868 million. 381,000 of the 526,000 people given debts were refunded, so central counts 72 percent of it as spent on unlawful debts. High counts all of it. Low takes off the A$406 million the scheme is estimated to have saved, as the Commission does for its net cost. Central does not, because those are lower payments to recipients.

| | Formula | Gives | Stored, AUD of 2019 |
|---|---|---|---|
| low | `(total_cost - settlement_1 + settlement_1_lawyers) - savings` | 461,609,000 | 461,609,000 |
| central | `(total_cost - settlement_1 + settlement_1_lawyers) * refunded_people / debt_people` | 628,581,188 | 628,581,188 |
| high | `(total_cost - settlement_1 + settlement_1_lawyers)` | 867,805,000 | 867,805,000 |

To 2025 US dollars: divide by 1.439 AUD for a dollar, then multiply by 1.2593 (US consumer prices).

### 2. Second settlement: lawyers and running costs

Up to A$13.5 million for lawyers and up to A$60 million to run the second settlement (Federal Court of Australia, June 2026). Low is the lawyers alone.

| | Formula | Gives | Stored, AUD of 2026 |
|---|---|---|---|
| low | `lawyers_2` | 13,500,000 | 13,500,000 |
| central | `lawyers_2 + running_2` | 73,500,000 | 73,500,000 |
| high | `lawyers_2 + running_2` | 73,500,000 | 73,500,000 |

To 2025 US dollars: divide by 1.552 AUD for a dollar, then multiply by 0.9666 (US consumer prices).

### 3. First settlement, for wrongly held money

First settlement of A$112 million less A$8.4 million for lawyers. It stands for interest on money wrongly held. A$746 million of wrongly collected debts was refunded and is not a remaining loss.

| | Formula | Gives | Stored, AUD of 2021 |
|---|---|---|---|
| low | `none_low` | 0 | 0 |
| central | `settlement_1 - settlement_1_lawyers` | 103,586,000 | 103,600,000 |
| high | `settlement_1 - settlement_1_lawyers` | 103,586,000 | 103,600,000 |

To 2025 US dollars: divide by 1.331 AUD for a dollar, then multiply by 1.1881 (US consumer prices).

### 4. Second settlement, for harm

Second settlement, A$475 million for the harm the scheme caused people. Recorded beside the loss.

| | Formula | Gives | Stored, AUD of 2026 |
|---|---|---|---|
| low | `settlement_2` | 475,000,000 | 475,000,000 |
| central | `settlement_2` | 475,000,000 | 475,000,000 |
| high | `settlement_2` | 475,000,000 | 475,000,000 |

To 2025 US dollars: divide by 1.552 AUD for a dollar, then multiply by 0.9666 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `total_cost` | 971,391,000 | AUD | [Royal Commission into the Robodebt Scheme, report, 2023](https://robodebt.royalcommission.gov.au/system/files/2023-09/rrc-accessible-full-report.PDF) “The Commonwealth incurred estimated total costs of $971.391 million” All agencies, 2014-15 to 2023-24. Without refunds. |
| `settlement_1` | 112,000,000 | AUD | [Royal Commission into the Robodebt Scheme, report, 2023](https://robodebt.royalcommission.gov.au/system/files/2023-09/rrc-accessible-full-report.PDF) “The Scheme’s costs include the settlement of $112 million approved by the Federal Court” |
| `settlement_1_lawyers` | 8,414,000 | AUD | Working notes on the first settlement of 2021 (no link kept) Legal costs inside the 112 million. No page with this figure was found again. |
| `savings` | 406,196,000 | AUD | [Royal Commission into the Robodebt Scheme, report, 2023](https://robodebt.royalcommission.gov.au/system/files/2023-09/rrc-accessible-full-report.PDF) “offset by the estimated savings of $406.196 million” Lower benefits paid because of the scheme. |
| `refunded_people` | 381,000 | people | [Royal Commission into the Robodebt Scheme, report, 2023](https://robodebt.royalcommission.gov.au/system/files/2023-09/rrc-accessible-full-report.PDF) “reimbursement of $746 million to some 381,000 affected individuals” |
| `debt_people` | 526,000 | people | [Royal Commission into the Robodebt Scheme, report, 2023](https://robodebt.royalcommission.gov.au/system/files/2023-09/rrc-accessible-full-report.PDF) “approximately 794,000 debts were raised under the Scheme across approximately 526,000 recipients” |
| `lawyers_2` | 13,500,000 | AUD | [Federal Court of Australia, 2026](https://www.judgments.fedcourt.gov.au/judgments/Judgments/fca/single/2026/2026fca1029) “an amount not exceeding $13.5 million in respect of the legal costs and disbursements” |
| `running_2` | 60,000,000 | AUD | [Federal Court of Australia, 2026](https://www.judgments.fedcourt.gov.au/judgments/Judgments/fca/single/2026/2026fca1029) “an amount not exceeding $60 million for the costs and disbursements of administering the settlement distribution scheme” |
| `settlement_2` | 475,000,000 | AUD | [Federal Court of Australia, 2026](https://www.judgments.fedcourt.gov.au/judgments/Judgments/fca/single/2026/2026fca1029) “an amount not exceeding $475 million to be distributed to the applicants” |
| `none_low` | 0 | AUD | **Our judgement.** The low case takes the first settlement as payment for harm and not for lost money. The basis gives no reason. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Running and unwinding the scheme | 72 percent of the cost counts as spent on unlawful debts. | 381,000 of the 526,000 people given debts were refunded. | Count all of it. | +$209M |
| Running and unwinding the scheme | The savings of the scheme are not taken off. | They are lower payments to people on benefits and not a gain. | Take them off, as the Royal Commission does. | −$258M |

## Lives and injuries

Deaths: not known (low / central / high). Deaths have been publicly linked or alleged; no count verified.

Serious injuries: not known (low / central / high). Not established.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Refunds of A$746 million are not counted. The A$475 million settlement of 2026 pays for harm to people and is recorded beside the loss. Deaths have been publicly linked but no count was verified here.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Federal Court of Australia](https://www.judgments.fedcourt.gov.au/judgments/Judgments/fca/single/2026/2026fca1029) | settlement_compensation | AUD 548,500,000 (2026) | 2025 settlement; A$112M earlier settlement is additional |
| [Royal Commission](https://robodebt.royalcommission.gov.au/system/files/2023-09/rrc-accessible-full-report.PDF) | other | AUD 565,195,000 (2020) | Net cost of the scheme to government |
| [Royal Commission, total cost of the scheme](https://robodebt.royalcommission.gov.au/system/files/2023-09/rrc-accessible-full-report.PDF) | response_cleanup | AUD 971,391,000 (2019) | All agencies, 2014-15 to 2023-24; excludes refunds; includes the A$112 million settlement |
| [Royal Commission, refunds](https://robodebt.royalcommission.gov.au/system/files/2023-09/rrc-accessible-full-report.PDF) | other | AUD 746,000,000 (2020) | Wrongly collected and refunded |
