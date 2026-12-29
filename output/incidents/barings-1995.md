# Barings Bank collapse

`barings-1995` · financial_market · started 1995-02-26 · confidence high

A trader hid losing futures positions in a secret account until they bankrupted the bank.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $2.73B | $2.76B | $2.76B |
| Loss to society | $0 | $0 | $0 |
| Loss to those harmed, lives and injuries priced | $2.73B | $2.76B | $2.76B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Trading loss of the bank: victim_financial_loss | 2,734.0 | 2,757.3 | 2,757.3 | 0 | adopted |

### 1. Trading loss of the bank

The bank's loss as found by the Bank of England inquiry, 827M pounds (The Independent, 1995). Low is the UK government's figure of more than 820M. The other side of the trades gained the money, so it is a transfer at the level of society. The cost of the administration was not looked up.

| | Formula | Gives | Stored, GBP of 1995 |
|---|---|---|---|
| low | `loss_low` | 820,000,000 | 820,000,000 |
| central | `loss_inquiry` | 827,000,000 | 827,000,000 |
| high | `loss_inquiry` | 827,000,000 | 827,000,000 |

To 2025 US dollars: divide by 0.6337 GBP for a dollar, then multiply by 2.1127 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `loss_low` | 820,000,000 | GBP | [UK government publication, January 2018 update](https://assets.publishing.service.gov.uk/media/5a82d0d0ed915d74e3403b6e/Jan_2018_update.pdf) “losses of over £820 million” Rounded figure of the UK government for the same loss. |
| `loss_inquiry` | 827,000,000 | GBP | [The Independent, 1995, on the Bank of England inquiry report](https://www.independent.co.uk/news/bank-of-england-offloads-blame-for-barings-collapse-1592093.html) “ran up losses totalling pounds 827m” |
| `loss_dollars` | 1,300,000,000 | USD | [Federal Reserve working paper 2023-003](https://www.federalreserve.gov/econres/feds/files/2023003pap.pdf) “$1.3 billion loss” Used only for the alternative. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Trading loss of the bank | Use the total in the official inquiry | It is the finding of the Bank of England report. The Federal Reserve paper gives the same loss in dollars, $1.3 billion. | Take $1.3 billion and convert it | −$10.8M |
| the whole record | Leave out the cost of the administration | The basis says it was not looked up. | Add the fees of the administrators as a loss to society | not worked out |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No direct deaths in the sources read. Suicides linked to the losses were not researched.

Serious injuries: 0 / 0 / 0 (low / central / high). 0 because the kind of event rules it out: a money loss with no physical harm.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [The Independent, on the Bank of England report](https://www.independent.co.uk/news/bank-of-england-offloads-blame-for-barings-collapse-1592093.html) | victim_financial_loss | GBP 827,000,000 (1995) | Trading loss from the official inquiry. |
| [Federal Reserve working paper 2023-003](https://www.federalreserve.gov/econres/feds/files/2023003pap.pdf) | victim_financial_loss | USD 1,300,000,000 (1995) | Same loss in dollars. |
