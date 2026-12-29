# OneCoin

`onecoin-2014` · fraud · started 2014 · confidence medium

A coin with no real blockchain was sold through multi-level marketing.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $3.57B | $4.47B | $5.37B |
| Loss to society | $0 | $0 | $0 |
| Loss to those harmed, lives and injuries priced | $3.57B | $4.47B | $5.37B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Money taken less payouts: victim_financial_loss | 3,568.1 | 4,466.8 | 5,365.6 | 0 | adjusted |
| 2 | Lawyers and administration: legal_admin | not measured | not measured | not measured | 1 |  |

### 1. Money taken less payouts

Over $4 billion was taken in. The scheme's books show costs, mostly commissions to other members, of a third of sales (US complaint, 2019). Low deducts that third. High deducts nothing. Central is the midpoint, because it is not known how many members ended ahead.

| | Formula | Gives | Stored, USD of 2016 |
|---|---|---|---|
| low | `taken * profits / sales` | 2,662,690,128 | 2,660,000,000 |
| central | `mean(taken * profits / sales, taken)` | 3,331,345,064 | 3,330,000,000 |
| high | `taken` | 4,000,000,000 | 4,000,000,000 |

To 2025 US dollars: multiply by 1.3414 (US consumer prices).

### 2. Lawyers and administration

The cost of courts, lawyers and liquidators was not looked up. The other large frauds have such a row, so this total is a little too low beside them.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `taken` | 4,000,000,000 | USD | [US Attorney, Southern District of New York](https://www.justice.gov/usao-sdny/pr/co-founder-multibillion-dollar-cryptocurrency-scheme-onecoin-sentenced-20-years-prison) “more than 3.5 million victims invested in OneCoin and lost more than $4 billion dollars from the scheme” |
| `sales` | 3,353,000,000 | EUR | [US Attorney, Southern District of New York, 2019](https://www.justice.gov/usao-sdny/pr/manhattan-us-attorney-announces-charges-against-leaders-onecoin-multibillion-dollar) “OneCoin Ltd. generated €3.353 billion in sales revenue and earned “profits” of €2.232 billion” Late 2014 to September 2016. |
| `profits` | 2,232,000,000 | EUR | [US Attorney, Southern District of New York, 2019](https://www.justice.gov/usao-sdny/pr/manhattan-us-attorney-announces-charges-against-leaders-onecoin-multibillion-dollar) “OneCoin Ltd. generated €3.353 billion in sales revenue and earned “profits” of €2.232 billion” A third of sales went on commissions and costs. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Money taken less payouts | The central amount is the midpoint between counting all the money taken and taking off a third. | It is not known how many members ended ahead. | Take off the whole third. | −$895M |
| Money taken less payouts | The third that went on costs is treated as commissions paid back to members. | The complaint says that the costs were mostly commissions to other members. The scheme's own books are the only source. |  |  |
| Money taken less payouts | The more than $40 million available for victims in 2026 is not taken off. | No reason on record. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No direct deaths in the sources read. Suicides linked to the losses were not researched.

Serious injuries: 0 / 0 / 0 (low / central / high). Zero by type of event: a loss of money with no accident or violence. Illness from stress was not researched.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

More than $40 million was available for victims in 2026. How much was paid back to members inside the scheme is known only from its own books.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [US Attorney, Southern District of New York](https://www.justice.gov/usao-sdny/pr/co-founder-multibillion-dollar-cryptocurrency-scheme-onecoin-sentenced-20-years-prison) | victim_financial_loss | USD 4,000,000,000 (2016) | Money taken in worldwide. Commissions paid back to recruits are not deducted. |
| [US Attorney, Southern District of New York (sales and profits)](https://www.justice.gov/usao-sdny/pr/manhattan-us-attorney-announces-charges-against-leaders-onecoin-multibillion-dollar) | other | EUR 3,353,000,000 (2016) | Sales from late 2014 to September 2016. 'Profits' of 2.232 billion euros mean that a third went on commissions and costs. |
