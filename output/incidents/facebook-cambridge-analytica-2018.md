# Facebook and Cambridge Analytica

`facebook-cambridge-analytica-2018` · misconduct_legal · started 2018-03 · confidence low

An app collected data on tens of millions of Facebook users, which a political consultancy then used.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $63M | $189M | $630M |
| Loss to society | $63M | $189M | $630M |
| Loss to those harmed, lives and injuries priced | $63M | $189M | $630M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Legal cost of the penalty: legal_admin | 63.0 | 188.9 | 629.6 | 1 | assumed |
| 2 | Harm to users: victim_financial_loss | not measured | not measured | not measured | 0 |  |

### 1. Legal cost of the penalty

Rule of this data set for fines and settlements: 3 percent (1 to 10 percent) of the $5B penalty for lawyers, investigations and administration. The fine itself is a transfer and is not counted.

| | Formula | Gives | Stored, USD of 2019 |
|---|---|---|---|
| low | `penalty*legal_other_low` | 50,000,000 | 50,000,000 |
| central | `penalty*legal_other_central` | 150,000,000 | 150,000,000 |
| high | `penalty*legal_other_high` | 500,000,000 | 500,000,000 |

To 2025 US dollars: multiply by 1.2593 (US consumer prices).

### 2. Harm to users

Harm to users whose data were taken. No measure exists.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `penalty` | 5,000,000,000 | USD | [US Federal Trade Commission, July 2019](https://www.ftc.gov/business-guidance/blog/2019/07/ftcs-5-billion-facebook-settlement-record-breaking-history-making) “The $5 billion civil penalty is the largest ever imposed on a company anywhere for violating consumers’ privacy” |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Legal cost of the penalty | Use 3 percent of the penalty and leave out the later class action | The class action settlement was not checked. | Add legal cost for the class action *Disputed:* A reviewer would use one consistent method for real legal costs in all cases. | not worked out |
| the whole record | Leave out the fall in Facebook's share price | It is a change in the value put on future profit. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No direct deaths in the sources read. Suicides linked to the losses were not researched.

Serious injuries: 0 / 0 / 0 (low / central / high). 0 because the kind of event rules it out: business misconduct with no physical harm.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

No measure of harm to users exists. The later class-action settlement was not checked. The fall in Facebook's share price is a revaluation. Dated by when it was found or collapsed; the conduct began in 2014.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [US Federal Trade Commission](https://www.ftc.gov/business-guidance/blog/2019/07/ftcs-5-billion-facebook-settlement-record-breaking-history-making) | fine_penalty | USD 5,000,000,000 (2019) | Penalty. A transfer to the Treasury. |
