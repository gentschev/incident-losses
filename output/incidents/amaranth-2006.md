# Amaranth Advisors natural gas loss

`amaranth-2006` · financial_market · started 2006-09 · confidence medium

A hedge fund lost most of its assets in weeks on oversized natural gas futures positions.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $7.89B | $9.34B | $10.5B |
| Loss to society | $0 | $0 | $0 |
| Loss to those harmed, lives and injuries priced | $7.89B | $9.34B | $10.5B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Loss of the investors: victim_financial_loss | 7,892.4 | 9,342.5 | 10,540.2 | 0 | adopted |

### 1. Loss of the investors

Investors' loss. Low is the fall in net asset value from 31 August to 21 September 2006 in records obtained by the US Senate ($4.942B). Central is the loss to 22 September in Chincarini's first paper. High is $6.6B by the end of September (Till, EDHEC, 2007, citing Bloomberg), which includes the later sale of other assets. The other side of the trades gained it, so it is a transfer at the level of society.

| | Formula | Gives | Stored, USD of 2006 |
|---|---|---|---|
| low | `loss_21_september` | 4,942,000,000 | 4,942,000,000 |
| central | `loss_22_september` | 5,850,000,000 | 5,850,000,000 |
| high | `loss_30_september` | 6,600,000,000 | 6,600,000,000 |

To 2025 US dollars: multiply by 1.5970 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `loss_21_september` | 4,942,000,000 | USD | [Chincarini, A Case Study on Risk Management](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=1304859) “Amaranth had lost roughly $4.942 billion over a 3-week period” 31 August to 21 September 2006, from records obtained by the US Senate. |
| `loss_22_september` | 5,850,000,000 | USD | [Chincarini, The Amaranth Debacle](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=952607) “Amaranth had lost roughly $5.85B or two thirds of its assets” To 22 September 2006. |
| `loss_30_september` | 6,600,000,000 | USD | [Till, EDHEC Risk and Asset Management Research Centre, 2007, citing Bloomberg](https://www.premiacap.com/publications/EDHEC_Amaranth_Collapse.pdf) “By the end of September 2006, these losses amounted to $6.6-billion” Includes the later sale of other assets. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Loss of the investors | The loss to 22 September is central and not the $6.6B of the press. | The press figure includes the later sale of other assets. | Use the press figure. | +$1.2B |
| Loss of the investors | None of it is a loss to society. | The other side of the trades gained it. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No direct deaths in the sources read. Suicides linked to the losses were not researched.

Serious injuries: 0 / 0 / 0 (low / central / high). 0 because the kind of event rules it out: a money loss with no physical harm.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The press figure of $6.6 billion is for the end of September 2006 and is used as the high value. The central value stops on 22 September.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Chincarini, The Amaranth Debacle](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=952607) | victim_financial_loss | USD 5,850,000,000 (2006) | Fund loss to 22 September 2006. |
| [Chincarini, A Case Study on Risk Management](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=1304859) | victim_financial_loss | USD 4,942,000,000 (2006) | Loss over three weeks, from records the Senate obtained by subpoena. |
| [Till, EDHEC Risk and Asset Management Research Centre, citing Bloomberg](https://www.premiacap.com/publications/EDHEC_Amaranth_Collapse.pdf) | victim_financial_loss | USD 6,600,000,000 (2006) | Loss by the end of September 2006, including sale of other assets. |
