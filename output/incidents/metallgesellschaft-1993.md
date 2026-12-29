# Metallgesellschaft oil futures loss

`metallgesellschaft-1993` · financial_market · started 1993-11 · confidence medium

A US subsidiary hedged long-term fuel contracts with short-term futures and ran out of cash when oil prices fell.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $1.08B | $3.1B | $3.1B |
| Loss to society | $0 | $0 | $0 |
| Loss to those harmed, lives and injuries priced | $1.08B | $3.1B | $3.1B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Trading loss of the company: victim_financial_loss | 1,078.4 | 3,100.3 | 3,100.3 | 0 | calculated |

### 1. Trading loss of the company

The company's loss: DM 800M already lost plus at least DM 1.5bn expected (International Monetary Fund). Low is the first part alone. The other side of the trades gained it, so it is a transfer at the level of society.

| | Formula | Gives | Stored, DEM of 1993 |
|---|---|---|---|
| low | `loss_booked` | 800,000,000 | 800,000,000 |
| central | `loss_booked + loss_expected` | 2,300,000,000 | 2,300,000,000 |
| high | `loss_booked + loss_expected` | 2,300,000,000 | 2,300,000,000 |

To 2025 US dollars: divide by 1.653 DEM for a dollar, then multiply by 2.2286 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `loss_booked` | 800,000,000 | DEM | [International Monetary Fund, Derivatives and Supervisory Issues, 1994](https://www.elibrary.imf.org/display/book/9781451942118/ch003.xml) “these losses had reached DM 800 million and further losses of at least DM 1.5 billion were expected” |
| `loss_expected` | 1,500,000,000 | DEM | [International Monetary Fund, Derivatives and Supervisory Issues, 1994](https://www.elibrary.imf.org/display/book/9781451942118/ch003.xml) “these losses had reached DM 800 million and further losses of at least DM 1.5 billion were expected” A minimum. |
| `loss_other_source` | 1,000,000,000 | USD | [Mello and Parsons](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6104) “more than $1 billion in losses from trading in oil futures” A minimum. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Trading loss of the company | The gain on the long contracts with customers is not taken off. | No figure was found. Economists disagree on whether the hedge was wrong or was closed at the worst time. |  |  |
| Trading loss of the company | The figure of the Monetary Fund is used. | It gives two parts. The other source gives only a minimum. | Use the other source. | −$872M |
| Trading loss of the company | None of it is a loss to society. | The other side of the trades gained it. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No direct deaths in the sources read. Suicides linked to the losses were not researched.

Serious injuries: 0 / 0 / 0 (low / central / high). 0 because the kind of event rules it out: a money loss with no physical harm.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Economists still disagree on whether the hedge was wrong or was closed at the worst time. The physical contracts gained value as oil fell, so the net economic loss is smaller.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [IMF, Derivatives and Supervisory Issues](https://www.elibrary.imf.org/display/book/9781451942118/ch003.xml) | victim_financial_loss | DEM 2,300,000,000 (1993) | DM 800 million already lost plus at least DM 1.5 billion expected; the sum is ours. |
| [Mello and Parsons](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6104) | victim_financial_loss | USD 1,000,000,000 (1993) | More than $1 billion; a minimum. |
