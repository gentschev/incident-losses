# Renesas Naka semiconductor fab fire

`renesas-naka-fire-2021` · industrial · started 2021-03-19 · confidence medium

An electrical fire in a plating tool stopped a key automotive chip fab during a global shortage.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $259M | $259M | $369M |
| Loss to society | $259M | $259M | $369M |
| Loss to those harmed, lives and injuries priced | $259M | $259M | $369M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Effect on Renesas' profit: business_interruption | 258.7 | 258.7 | 369.1 | 1 | adopted |
| 2 | Lost margin of car makers: business_interruption | not measured | not measured | not measured | 0.5 |  |

### 1. Effect on Renesas' profit

Renesas put the effect on its operating profit at 23.9bn yen: lost production, scrapped stock and repairs. High takes the building as fully shut for the whole 3.2 months until it was back at its old output: sales of 13bn yen a month at the 60 percent margin that Renesas gives, plus the scrapped stock and repairs inside the 23.9bn. Share 1: in the chip shortage of 2021 nobody else had capacity.

| | Formula | Gives | Stored, JPY of 2021 |
|---|---|---|---|
| low | `renesas_loss` | 23,900,000,000 | 23,900,000,000 |
| central | `renesas_loss` | 23,900,000,000 | 23,900,000,000 |
| high | `months_out*sales_month*profit_share+renesas_loss-lost_trade_part` | 34,060,000,000 | 34,100,000,000 |

To 2025 US dollars: divide by 109.8 JPY for a dollar, then multiply by 1.1881 (US consumer prices).

### 2. Lost margin of car makers

Lost margin of car makers that stopped lines for want of chips. No figure that separates this fire from the general shortage was found.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `renesas_loss` | 23,900,000,000 | JPY | [Renesas, company notice, 2021](https://www.renesas.com/en/about/newsroom/update-8-notice-regarding-semiconductor-manufacturing-factory-naka-factory-fire-details-expected) “Renesas expects a loss of approximately 23.9 billion yen in operating profit” Six months to June 2021: lost production, scrapped stock and repairs. |
| `lost_trade_part` | 14,800,000,000 | JPY | [Renesas, company notice, 14 May 2021](https://www.renesas.com/en/about/newsroom/update-8-notice-regarding-semiconductor-manufacturing-factory-naka-factory-fire-details-expected) “Renesas expects a loss of approximately 14.8 billion yen in Non-GAAP operating profit, due to operation loss” Part of the 23.9 billion that is lost production. The rest is scrapped stock and repairs. |
| `sales_month` | 13,000,000,000 | JPY a month | [Renesas, company notice, 30 March 2021](https://www.renesas.com/en/about/press-room/update-4-notice-regarding-semiconductor-manufacturing-factory-naka-factory-fire) “We therefore revised the figure to approximately 13 billion yen per month” Sales of the building that burned. |
| `profit_share` | 0.6 | share | [Renesas, company notice, 30 March 2021](https://www.renesas.com/en/about/press-room/update-4-notice-regarding-semiconductor-manufacturing-factory-naka-factory-fire) “marginal profit reduction due to decrease in revenue is expected to be approximately 60%” |
| `months_out` | 3.2 | months | [Z2Data, on a notice of Renesas](https://www.z2data.com/insights/factory-fire-renesas-further-strain-on-chip-supplies) “has been back to full production since the evening of June 24” From 19 March to 24 June 2021. Part of the line ran again from 17 April. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Effect on Renesas' profit | Count all of it as a loss to society | In the chip shortage of 2021 nobody else had spare capacity. |  |  |
| Lost margin of car makers | Leave it blank | No figure separates this fire from the general chip shortage. | *Disputed:* A reviewer would treat losses along the supply chain the same way in every record. | not worked out |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). none

Serious injuries: not known (low / central / high). not sourced

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Renesas company notice](https://www.renesas.com/en/about/newsroom/update-8-notice-regarding-semiconductor-manufacturing-factory-naka-factory-fire-details-expected) | total_economic | JPY 23,900,000,000 (2021) | Operating profit effect including lost operation, inventory, repair; supplier only |
