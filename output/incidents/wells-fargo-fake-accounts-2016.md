# Wells Fargo fake accounts

`wells-fargo-fake-accounts-2016` · misconduct_legal · started 2002 · confidence low

Staff under sales targets opened millions of accounts without customers' permission.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $37.3M | $112M | $373M |
| Loss to society | $37.3M | $112M | $373M |
| Loss to those harmed, lives and injuries priced | $37.3M | $112M | $373M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Legal cost of the penalty: legal_admin | 37.3 | 112.0 | 373.2 | 1 | assumed |
| 2 | Fees and credit damage for customers: victim_financial_loss | not measured | not measured | not measured | 0 |  |

### 1. Legal cost of the penalty

Rule of this data set for fines and settlements: 3 percent (1 to 10 percent) of the $3.0B penalty for lawyers, investigations and administration. The fine itself is a transfer and is not counted.

| | Formula | Gives | Stored, USD of 2020 |
|---|---|---|---|
| low | `penalty*legal_other_low` | 30,000,000 | 30,000,000 |
| central | `penalty*legal_other_central` | 90,000,000 | 90,000,000 |
| high | `penalty*legal_other_high` | 300,000,000 | 300,000,000 |

To 2025 US dollars: multiply by 1.2439 (US consumer prices).

### 2. Fees and credit damage for customers

Fees on accounts that customers did not want, and higher borrowing cost from worse credit records. The fees were small and partly refunded; no total for the credit damage was found.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `penalty` | 3,000,000,000 | USD | [US Department of Justice, February 2020](https://www.justice.gov/opa/pr/wells-fargo-agrees-pay-3-billion-resolve-criminal-and-civil-investigations-sales-practices) “Wells Fargo Agrees to Pay $3 Billion” |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Fees and credit damage for customers | Leave blank the harm to customers | The fees were small and partly refunded. No total for the credit damage was found. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No direct deaths in the sources read. Suicides linked to the losses were not researched.

Serious injuries: 0 / 0 / 0 (low / central / high). 0 because the kind of event rules it out: business misconduct with no physical harm.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Direct losses to customers were small fees; no figure was read.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [US Department of Justice](https://www.justice.gov/opa/pr/wells-fargo-agrees-pay-3-billion-resolve-criminal-and-civil-investigations-sales-practices) | fine_penalty | USD 3,000,000,000 (2020) | Penalty. A transfer. |
