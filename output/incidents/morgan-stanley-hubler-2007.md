# Morgan Stanley subprime trading loss

`morgan-stanley-hubler-2007` · financial_market · started 2007-11 · confidence medium

A small proprietary desk shorted risky mortgage securities but paid for it by selling protection on supposedly safe ones, which then collapsed.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $12.1B | $12.1B | $14.6B |
| Loss to society | $0 | $0 | $0 |
| Loss to those harmed, lives and injuries priced | $12.1B | $12.1B | $14.6B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Write-down of the trading desk: victim_financial_loss | 12,111.2 | 12,111.2 | 14,595.5 | 0 | adopted |

### 1. Write-down of the trading desk

The firm's loss. The other side of the trades gained it, so it is a transfer at society's level.

| | Formula | Gives | Stored, USD of 2007 |
|---|---|---|---|
| low | `desk_loss` | 7,800,000,000 | 7,800,000,000 |
| central | `desk_loss` | 7,800,000,000 | 7,800,000,000 |
| high | `all_mortgage_loss` | 9,400,000,000 | 9,400,000,000 |

To 2025 US dollars: multiply by 1.5527 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `desk_loss` | 7,800,000,000 | USD | [Morgan Stanley, results for the fourth quarter of 2007](https://www.morganstanley.com/about-us-ir/shareholder/4q2007.pdf) “$7.8 billion represents writedowns of the Firm’s U.S. subprime trading positions” |
| `all_mortgage_loss` | 9,400,000,000 | USD | [Morgan Stanley, results for the fourth quarter of 2007](https://www.morganstanley.com/about-us-ir/shareholder/4q2007.pdf) “$9.4 billion in mortgage related writedowns” All mortgage write-downs of the quarter. Includes the figure above. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Write-down of the trading desk | The $9B often quoted for this desk is not used. | It appears only in books and weak web pages. |  |  |
| Write-down of the trading desk | None of it is a loss to society. | The other side of the trades gained it. |  |  |
| the whole record | The record is part of the financial crisis and is not added to totals. | The same loss is inside that record. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No direct deaths in the sources read. Suicides linked to the losses were not researched.

Serious injuries: 0 / 0 / 0 (low / central / high). 0 because the kind of event rules it out: a money loss with no physical harm.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

A trading loss inside the global financial crisis record; do not add. The often-quoted $9 billion for this one desk appears only in books and weak web pages; no primary source was found.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Morgan Stanley fourth-quarter 2007 results](https://www.morganstanley.com/about-us-ir/shareholder/4q2007.pdf) | victim_financial_loss | USD 7,800,000,000 (2007) | Write-downs on US subprime trading positions, which management tied to 'a small trading team'. |
| [Morgan Stanley fourth-quarter 2007 results (all mortgage write-downs)](https://www.morganstanley.com/about-us-ir/shareholder/4q2007.pdf) | victim_financial_loss | USD 9,400,000,000 (2007) | All mortgage-related write-downs in the quarter; includes the figure above. |
