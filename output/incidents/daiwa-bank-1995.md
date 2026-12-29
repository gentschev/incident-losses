# Daiwa Bank New York bond trading loss

`daiwa-bank-1995` · financial_market · started 1995-09 · confidence high

A trader hid losses on US Treasury bonds for 11 years by selling customers' securities and forging statements.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $2.32B | $2.32B | $2.32B |
| Loss to society | $0 | $0 | $0 |
| Loss to those harmed, lives and injuries priced | $2.32B | $2.32B | $2.32B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Bond trading loss of the bank: victim_financial_loss | 2,324.0 | 2,324.0 | 2,324.0 | 0 | adopted |

### 1. Bond trading loss of the bank

The bank's loss. The other side of the trades gained it, so it is a transfer at the level of society.

| | Formula | Gives | Stored, USD of 1995 |
|---|---|---|---|
| low | `trading_loss` | 1,100,000,000 | 1,100,000,000 |
| central | `trading_loss` | 1,100,000,000 | 1,100,000,000 |
| high | `trading_loss` | 1,100,000,000 | 1,100,000,000 |

To 2025 US dollars: multiply by 2.1127 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `trading_loss` | 1,100,000,000 | USD | [Federal Reserve order, 2 October 1995](https://www.federalreserve.gov/supervisionreg/files/19951002.pdf) “over an 11-year period, he lost approximately $1.1 billion” Loss built up over 11 years. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Bond trading loss of the bank | Book the whole 11-year loss at 1995 prices | The loss was one hidden total that came out in 1995. No yearly split was read. | Spread the loss over 1984 to 1995 and price each year | not worked out |
| the whole record | No legal cost is recorded, although the bank paid a large criminal fine in the United States | No source for the fine was read, so the usual 3 percent for legal work could not be applied. | Add 3 percent of the fine, as in the Sumitomo and UBS records | not worked out |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No direct deaths in the sources read. Suicides linked to the losses were not researched.

Serious injuries: 0 / 0 / 0 (low / central / high). 0 because the kind of event rules it out: a money loss with no physical harm.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The US criminal fine is not recorded because no source was read.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Federal Reserve order](https://www.federalreserve.gov/supervisionreg/files/19951002.pdf) | victim_financial_loss | USD 1,100,000,000 (1995) | Loss over 11 years. |
