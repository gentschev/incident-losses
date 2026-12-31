# Anthropic authors copyright settlement

`anthropic-bartz-settlement-2025` · ai_automation · started 2025-09 · confidence medium

Anthropic agreed to pay $1.5B to rights holders over pirated books used in building a training library.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $47.9M | $122M | $150M |
| Loss to society | $47.9M | $122M | $150M |
| Loss to those harmed, lives and injuries priced | $47.9M | $122M | $150M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Harm to rights holders left unpaid: victim_financial_loss | 0.0 | 0.0 | 0.0 | 0 | calculated |
| 2 | Court costs of the settlement: legal_admin | 47.9 | 122.4 | 150.0 | 1 | calculated |

### 1. Harm to rights holders left unpaid

Rights holders were paid $1.5 billion, about $3,000 for each of 482,460 works, more than any published price of the copies. Nothing remains unpaid.

| | Formula | Gives | Stored, USD of 2025 |
|---|---|---|---|
| low | `0` | 0 | 0 |
| central | `0` | 0 | 0 |
| high | `0` | 0 | 0 |

To 2025 US dollars: multiply by 1.0000 (US consumer prices).

### 2. Court costs of the settlement

Court order of 20 July 2026: fees of class counsel $101.6 million, expenses $2.6 million and a reserve of $18.2 million for administration. Low uses the lawyers' hours at normal rates, $27.1 million, instead of the fee. High is 10 percent of the settlement. The defendant's own lawyers are not known.

| | Formula | Gives | Stored, USD of 2025 |
|---|---|---|---|
| low | `hours_at_normal_rates + expenses + admin_reserve` | 47,900,000 | 47,900,000 |
| central | `class_fees + expenses + admin_reserve` | 122,400,000 | 122,400,000 |
| high | `legal_other_high * fund` | 150,000,000 | 150,000,000 |

To 2025 US dollars: multiply by 1.0000 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `fund` | 1,500,000,000 | USD | [US District Court order](https://law.justia.com/cases/federal/district-courts/california/candce/4:2024cv05417/434709/680/) “The non-reversionary Settlement Fund of $1.5 billion” Non-reversionary settlement fund. |
| `class_fees` | 101,600,000 | USD | [US District Court, final approval order (Dkt. 680), via Datapacts](https://datapacts.com/cases/bartz-anthropic) “Attorneys' fees \| USD 101,561,111” Fee award to class counsel. Under appeal. |
| `expenses` | 2,600,000 | USD | [US District Court order of 20 July 2026](https://law.justia.com/cases/federal/district-courts/california/candce/4:2024cv05417/434709/680/) Expenses of class counsel. |
| `admin_reserve` | 18,200,000 | USD | [US District Court order of 20 July 2026](https://law.justia.com/cases/federal/district-courts/california/candce/4:2024cv05417/434709/680/) Reserve for administration. |
| `hours_at_normal_rates` | 27,100,000 | USD | [US District Court order of 20 July 2026](https://law.justia.com/cases/federal/district-courts/california/candce/4:2024cv05417/434709/680/) The lawyers' hours at normal rates (lodestar). |

Standard values from `data/cost_model.toml`: `legal_other_high` = 0.1.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Harm to rights holders left unpaid | Nothing is counted for the books themselves. | Rights holders were paid about $3,000 a work, more than any published price of the copies. | Count the settlement as compensation for harm. | +$1.38B |
| Court costs of the settlement | The fee actually awarded is the central case. The defendant's own lawyers are left out. | Their cost is not known. | Use the lawyers' hours at normal rates. *Disputed:* A reviewer would use one method for real legal costs across all cases, including those about AI. | −$74.5M |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in sources opened.

Serious injuries: 0 / 0 / 0 (low / central / high). None reported in sources opened.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The settlement itself is a payment for past copying. Only lawyers and administration count as a loss. Report separately from incident losses.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [US District Court order](https://law.justia.com/cases/federal/district-courts/california/candce/4:2024cv05417/434709/680/) | settlement_compensation | USD 1,500,000,000 (2025) | Non-reversionary fund; transfer |
| [US District Court, final approval order (Dkt. 680), via Datapacts](https://datapacts.com/cases/bartz-anthropic) | settlement_compensation | USD 101,561,111 (2026) | Fee award to class counsel, paid out of the $1.5 billion fund. Under appeal by lawyers left out of the award. |
