# JPMorgan 'London Whale' derivatives loss

`jpmorgan-london-whale-2012` · financial_market · started 2012-04 · confidence high

A hedging desk built a huge credit-derivatives position, mis-marked it, and used a new risk model that understated the danger.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $8.71B | $8.73B | $8.82B |
| Loss to society | $12.7M | $38.1M | $127M |
| Loss to those harmed, lives and injuries priced | $8.71B | $8.73B | $8.82B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Trading loss of the bank: victim_financial_loss | 8,693.8 | 8,693.8 | 8,693.8 | 0 | adopted |
| 2 | Lawyers and investigations: legal_admin | 12.7 | 38.1 | 127.1 | 1 | assumed |

### 1. Trading loss of the bank

The bank's loss. The other side of the trades gained it, so it is a transfer at the level of society.

| | Formula | Gives | Stored, USD of 2012 |
|---|---|---|---|
| low | `trading_loss` | 6,200,000,000 | 6,200,000,000 |
| central | `trading_loss` | 6,200,000,000 | 6,200,000,000 |
| high | `trading_loss` | 6,200,000,000 | 6,200,000,000 |

To 2025 US dollars: multiply by 1.4022 (US consumer prices).

### 2. Lawyers and investigations

Rule of this data set for fines and settlements: 3 percent (1 to 10 percent) of $920M of penalties for lawyers, investigations and administration. The fine itself is a transfer and is not counted.

| | Formula | Gives | Stored, USD of 2013 |
|---|---|---|---|
| low | `penalties * legal_other_low` | 9,200,000 | 9,200,000 |
| central | `penalties * legal_other_central` | 27,600,000 | 27,600,000 |
| high | `penalties * legal_other_high` | 92,000,000 | 92,000,000 |

To 2025 US dollars: multiply by 1.3820 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `trading_loss` | 6,200,000,000 | USD | [US Senate Permanent Subcommittee on Investigations, 2013](https://www.hsgac.senate.gov/subcommittees/investigations/rep/senate-investigations-subcommittee-holds-hearing-and-releases-report-on-jpmorgan-chase-whale-trades) “credit derivative trades that lost at least $6.2 billion” The year 2012. |
| `penalties` | 920,000,000 | USD | [US Securities and Exchange Commission, September 2013](https://www.sec.gov/news/press/2013/2013-187.htm) “JPMorgan will pay a total of approximately $920 million in penalties” Four regulators in the US and the UK. |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Trading loss of the bank | None of it is a loss to society. | The other side of the trades gained it. |  |  |
| Lawyers and investigations | A standard share of the penalties stands for the cost of lawyers. | No figure for the cost was found. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No direct deaths in the sources read. Suicides linked to the losses were not researched.

Serious injuries: 0 / 0 / 0 (low / central / high). 0 because the kind of event rules it out: a money loss with no physical harm.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [US Senate Permanent Subcommittee on Investigations](https://www.hsgac.senate.gov/subcommittees/investigations/rep/senate-investigations-subcommittee-holds-hearing-and-releases-report-on-jpmorgan-chase-whale-trades) | victim_financial_loss | USD 6,200,000,000 (2012) | Trading loss in 2012. |
| [US Securities and Exchange Commission](https://www.sec.gov/news/press/2013/2013-187.htm) | fine_penalty | USD 920,000,000 (2013) | Penalties to four regulators in the US and UK. A transfer. |
