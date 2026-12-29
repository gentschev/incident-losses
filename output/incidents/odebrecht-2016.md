# Odebrecht and Braskem bribery

`odebrecht-2016` · misconduct_legal · started 2001 · confidence low

A construction group ran a department to pay bribes for contracts.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $1.1B | $4.62B | $15.5B |
| Loss to society | $46.9M | $141M | $469M |
| Loss to those harmed, lives and injuries priced | $1.1B | $4.62B | $15.5B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | What public buyers overpaid: victim_financial_loss | 1,057.0 | 4,474.9 | 15,023.6 | 0 | adjusted |
| 2 | Lawyers and investigations: legal_admin | 46.9 | 140.8 | 469.5 | 1 | assumed |

### 1. What public buyers overpaid

Central: bribes and the profits from them (US court papers), standing in for what public buyers overpaid. Low: the bribes alone. High: half of the $22 billion by which 193 projects went over a normal 5% cost rise (Campos and others, 2021; our judgement). Repayments due over 22 years are not deducted.

| | Formula | Gives | Stored, USD of 2016 |
|---|---|---|---|
| low | `bribes` | 788,000,000 | 788,000,000 |
| central | `bribes_and_profits` | 3,336,000,000 | 3,336,000,000 |
| high | `half * (cost_after - (1 + normal_rise) * cost_before)` | 11,173,900,000 | 11,200,000,000 |

To 2025 US dollars: multiply by 1.3414 (US consumer prices).

### 2. Lawyers and investigations

Assumption, not measured: lawyers, investigations and administration at 1%, 3% and 10% of penalties. The penalty itself is a transfer and is not counted.

| | Formula | Gives | Stored, USD of 2016 |
|---|---|---|---|
| low | `legal_other_low * penalties` | 35,000,000 | 35,000,000 |
| central | `legal_other_central * penalties` | 105,000,000 | 105,000,000 |
| high | `legal_other_high * penalties` | 350,000,000 | 350,000,000 |

To 2025 US dollars: multiply by 1.3414 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `bribes_and_profits` | 3,336,000,000 | USD | [US Attorney, Eastern District of New York, 2016](https://www.justice.gov/usao-edny/pr/odebrecht-and-braskem-plead-guilty-and-agree-pay-least-35-billion-global-criminal) “corrupt payments and/or profits totaling approximately $3.336 billion” Bribes and the profits gained from them. |
| `bribes` | 788,000,000 | USD | [US Department of Justice, 2016](https://www.justice.gov/opa/pr/odebrecht-and-braskem-plead-guilty-and-agree-pay-least-35-billion-global-penalties-resolve) “Odebrecht paid approximately $788 million in bribes to government officials, their representatives and political parties” |
| `cost_before` | 106,384,000,000 | USD | [Campos, Engel, Fischer and Galetovic, Journal of Economic Perspectives, 2021](https://pubs.aeaweb.org/doi/pdf/10.1257/jep.35.2.171) “Total (2001–2016) \| 637 \| 2,898 \| 193 \| 134 \| 106,384 \| 134,051” Cost of 193 projects as first agreed. |
| `cost_after` | 134,051,000,000 | USD | [Campos, Engel, Fischer and Galetovic, Journal of Economic Perspectives, 2021](https://pubs.aeaweb.org/doi/pdf/10.1257/jep.35.2.171) “Total (2001–2016) \| 637 \| 2,898 \| 193 \| 134 \| 106,384 \| 134,051” Cost of the same projects after contracts were changed. |
| `normal_rise` | 0.05 | share of cost | **Our judgement.** A cost rise that is usual without corruption. |
| `half` | 0.5 | share | **Our judgement.** Half of the cost rise above normal is put down to corruption, because part of it paid for extra work. |
| `penalties` | 3,500,000,000 | USD | [US Department of Justice, 2016](https://www.justice.gov/opa/pr/odebrecht-and-braskem-plead-guilty-and-agree-pay-least-35-billion-global-penalties-resolve) “agreed to pay a combined total penalty of at least $3.5 billion” As agreed in December 2016. |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| What public buyers overpaid | Bribes and the profits from them stand for what public buyers overpaid. | They are the figures in the US court papers. What buyers overpaid has not been measured. | Count half of the abnormal cost rise. *Disputed:* A reviewer would say that profit from bribes is the company's gain, and that buyers may have lost much more. | +$10.5B |
| What public buyers overpaid | Repayments due over 22 years are not taken off. | No reason on record. |  |  |
| What public buyers overpaid | Nothing in this row counts as a loss to society. | What buyers overpaid, the company and the officials gained. |  |  |
| the whole record | The penalty is not counted. | It is a transfer. |  |  |
| the whole record | The overlap with the Petrobras record is left in both records. | Do not add the two records without a deduction. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No direct deaths in the sources read. Suicides linked to the losses were not researched.

Serious injuries: 0 / 0 / 0 (low / central / high). Zero by type of event: a loss of money with no accident or violence. Illness from stress was not researched.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Partly overlaps with Petrobras, so do not add the two without a deduction.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [US Attorney, Eastern District of New York](https://www.justice.gov/usao-edny/pr/odebrecht-and-braskem-plead-guilty-and-agree-pay-least-35-billion-global-criminal) | other | USD 3,336,000,000 (2016) | Bribes plus profits gained from them. |
| [US Department of Justice](https://www.justice.gov/opa/pr/odebrecht-and-braskem-plead-guilty-and-agree-pay-least-35-billion-global-penalties-resolve) | fine_penalty | USD 3,500,000,000 (2016) | Penalties as agreed in December 2016; later changes were not checked. |
| [Campos, Engel, Fischer and Galetovic, Journal of Economic Perspectives](https://pubs.aeaweb.org/doi/pdf/10.1257/jep.35.2.171) | other | USD 27,667,000,000 (2016) | Rise in the cost of 193 projects after contracts were changed, from $106,384 to $134,051 million; the difference is ours. Part of it paid for extra work. |
