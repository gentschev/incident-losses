# Codelco copper futures loss

`codelco-davila-1993` · financial_market · started 1993 · confidence medium

A trader at Chile's state copper company entered some orders in his computer wrongly, then lost far more trying to win the money back.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $461M | $461M | $461M |
| Loss to society | $0 | $0 | $0 |
| Loss to those harmed, lives and injuries priced | $461M | $461M | $461M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Trading loss of the company: victim_financial_loss | 460.9 | 460.9 | 460.9 | 0 | adopted |

### 1. Trading loss of the company

The company's loss. The other side of the trades gained it, so it is a transfer at the level of society.

| | Formula | Gives | Stored, USD of 1993 |
|---|---|---|---|
| low | `trading_loss` | 206,800,000 | 206,800,000 |
| central | `trading_loss` | 206,800,000 | 206,800,000 |
| high | `trading_loss` | 206,800,000 | 206,800,000 |

To 2025 US dollars: multiply by 2.2286 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `trading_loss` | 206,800,000 | USD | [International Monetary Fund, Derivatives and Supervisory Issues, 1994](https://www.elibrary.imf.org/display/book/9781451942118/ch003.xml) “it had suffered losses of $206.8 million on copper futures trading in 1993” |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Trading loss of the company | None of it is a loss to society. | The other side of the trades gained it. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No direct deaths in the sources read. Suicides linked to the losses were not researched.

Serious injuries: 0 / 0 / 0 (low / central / high). 0 because the kind of event rules it out: a money loss with no physical harm.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The first error cost about $30-40 million according to the same source. Other accounts describe bribery; not checked.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [IMF, Derivatives and Supervisory Issues](https://www.elibrary.imf.org/display/book/9781451942118/ch003.xml) | victim_financial_loss | USD 206,800,000 (1993) | Loss announced by the company in January 1994. |
