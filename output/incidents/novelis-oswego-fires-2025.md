# Novelis Oswego aluminium mill fires

`novelis-oswego-fires-2025` · industrial · started 2025-09-16 · confidence low

Two fires stopped a hot mill that supplies a large share of US automotive aluminium sheet.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $3.26B | $4.56B | $5.34B |
| Loss to society | $1.83B | $2.53B | $2.96B |
| Loss to those harmed, lives and injuries priced | $3.26B | $4.56B | $5.34B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Costs and lost profit of Novelis: other_loss | 1,324.2 | 1,662.6 | 1,952.5 | 0.65 | calculated |
| 2 | Ford's lost operating profit: business_interruption | 1,933.2 | 2,899.8 | 3,383.1 | 0.5 | calculated |

### 1. Costs and lost profit of Novelis

Costs that Novelis booked for the fires up to September 2026, before insurance: $1.0B in the year to March 2026 and $0.58B in the six months after, plus $133M of lost operating profit. The sum of $1.7B agrees with the company's own estimate of the effect on cash. Two thirds of it, $1.13B, is the extra cost of serving customers with metal from elsewhere: freight, import duty and higher prices. Low is the standard range for a booked cost. High adds two more quarters at the cost of the last one, because costs were still running. Share 0.65: import duty goes to the government and is a transfer. The company does not give its size; we take half of the extra cost as duty, and half of the lost profit as gained by rivals.

| | Formula | Gives | Stored, USD of 2026 |
|---|---|---|---|
| low | `(net_loss_fy2026+insurance_fy2026+net_loss_h1+insurance_h1+lost_profit_fy2026+trade_insurance_q1-profit_effect_q1)*range_reported_low` | 1,372,000,000 | 1,370,000,000 |
| central | `net_loss_fy2026+insurance_fy2026+net_loss_h1+insurance_h1+lost_profit_fy2026+trade_insurance_q1-profit_effect_q1` | 1,715,000,000 | 1,720,000,000 |
| high | `net_loss_fy2026+insurance_fy2026+net_loss_h1+insurance_h1+lost_profit_fy2026+trade_insurance_q1-profit_effect_q1+2*costs_q2` | 2,017,000,000 | 2,020,000,000 |

To 2025 US dollars: multiply by 0.9666 (US consumer prices).

### 2. Ford's lost operating profit

Ford's operating profit: about $2.0B lower in 2025, and about $1.0B lower in 2026. The second figure follows from Ford's statement that the fires would cost it about $1B less in 2026 than in 2025, given in February 2026 after both fires and repeated in October. It is net of trucks built later. Low is 2025 alone. High gives no credit for trucks built later: $2.0B plus the $1.5B of temporary aluminium cost that Ford expected for 2026. Share 0.5: rivals sold trucks to some buyers, and part of the extra cost is import duty, which is a transfer.

| | Formula | Gives | Stored, USD of 2026 |
|---|---|---|---|
| low | `ford_2025` | 2,000,000,000 | 2,000,000,000 |
| central | `ford_2025+(ford_2025-ford_better_2026)` | 3,000,000,000 | 3,000,000,000 |
| high | `ford_2025+ford_cost_2026` | 3,500,000,000 | 3,500,000,000 |

To 2025 US dollars: multiply by 0.9666 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `novelis_cash_effect` | 1,700,000,000 | USD | [Moneycontrol, 2026, on Novelis results](https://www.moneycontrol.com/news/business/novelis-books-only-90-million-in-insurance-recoveries-from-oswego-fires-as-of-fy26-against-1-7-billion-impact-13955546.html) “$1.7 billion” The company's own estimate of May 2026 for the effect on cash, before insurance. Includes payments that only shift in time. Used only for the alternative. |
| `net_loss_fy2026` | 925,000,000 | USD | [Novelis, annual report for the year to March 2026 (Form 10-K)](https://www.sec.gov/Archives/edgar/data/1304280/000130428026000019/nvl-20260331.htm) “September and November Oswego fires losses, net of recoveries \| 925” Repairs and clean-up 251, idle staff 115, extra cost to serve customers 590, assets, stock and other 47, less insurance 78. Year to March 2026. |
| `insurance_fy2026` | 78,000,000 | USD | [Novelis, annual report for the year to March 2026 (Form 10-K)](https://www.sec.gov/Archives/edgar/data/1304280/000130428026000019/nvl-20260331.htm) “Property insurance recoveries \| (78)” Added back, because the loss is counted before insurance. |
| `net_loss_h1` | 236,000,000 | USD | [Novelis, report for the quarter to September 2026 (Form 10-Q)](https://www.sec.gov/Archives/edgar/data/1304280/000130428026000042/nvl-20260930.htm) “2025 Oswego fires losses, net of recoveries \| (29) \| 21 \| 236” Six months to September 2026: extra cost to serve customers 542, other costs 37, less insurance 343. |
| `insurance_h1` | 343,000,000 | USD | [Novelis, report for the quarter to September 2026 (Form 10-Q)](https://www.sec.gov/Archives/edgar/data/1304280/000130428026000042/nvl-20260930.htm) “Property and other insurance recoveries(4) \| (180) \| — \| (343)” Six months to September 2026. Added back. |
| `lost_profit_fy2026` | 104,000,000 | USD | [Novelis, results for the year to March 2026](https://www.sec.gov/Archives/edgar/data/1304280/000130428026000016/novelisq4fy26results.htm) “impacted by an estimated negative $104 million from the Oswego fires” Lost operating profit on sheet that was not sold. Not in the costs above. |
| `trade_insurance_q1` | 47,000,000 | USD | [Novelis, report for the quarter to September 2026 (Form 10-Q)](https://www.sec.gov/Archives/edgar/data/1304280/000130428026000042/nvl-20260930.htm) “business interruption insurance recoveries of $39 million and $86 million, respectively” Quarter to June 2026: 86 for six months less 39 for the second quarter. |
| `profit_effect_q1` | 18,000,000 | USD | [Novelis, results for the quarter to June 2026](https://investors.novelis.com/news-events/press-releases/detail/1425/novelis-reports-first-quarter-fiscal-year-2027-results) “The estimated impact from the Oswego fires in Adjusted EBITDA is an $18 million benefit” After the insurance for lost trade. Without it the quarter lost 29 million. |
| `costs_q2` | 151,000,000 | USD a quarter | [Novelis, report for the quarter to September 2026 (Form 10-Q)](https://www.sec.gov/Archives/edgar/data/1304280/000130428026000042/nvl-20260930.htm) “Excess costs to fulfill customer contracts(3) \| 136” Quarter to September 2026: extra cost to serve customers 136, repairs 9, other 6. |
| `ford_2025` | 2,000,000,000 | USD | [Ford, earnings call for the fourth quarter of 2025, February 2026](https://s205.q4cdn.com/882619693/files/doc_financials/2025/q4/Ford-Q4-2025-Earnings-Call-Transcript.pdf) “we had about $2 billion of losses last year” Effect on Ford's operating profit in 2025. |
| `ford_better_2026` | 1,000,000,000 | USD | [Ford, third quarter 2026 earnings call, via GuruFocus](https://www.gurufocus.com/news/9150263/ford-motor-co-f-q3-2026-earnings-call-highlights-raised-guidance-record-software-revenue-and-the-road-to-model-e-breakeven) “which keeps Ford on track for the roughly $1 billion net tailwind by the end of 2026” Fires cost Ford about $1 billion less in 2026 than in 2025, after temporary aluminium costs and trucks built later. First given in February 2026. |
| `ford_cost_2026` | 1,500,000,000 | USD | [Ford, second quarter 2026 earnings call, via Ford Authority](https://fordauthority.com/2026/08/ford-f-series-inventory-below-target-levels-as-aluminum-supplier-reboots) “now expect a full year cost impact of about $1.5 billion” Temporary cost of other aluminium in 2026, before trucks built later. |

Standard values from `data/cost_model.toml`: `range_reported_low` = 0.8.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Ford's lost operating profit | Count the loss of one customer of the mill | Ford published figures. Losses of other customers are not in the record. | Leave out customers, as some other records do *Disputed:* A reviewer would treat losses along the supply chain the same way in every record and check that one shortfall is not counted twice. | not worked out |
| Ford's lost operating profit | Count half as a loss to society | Rivals sold trucks to some buyers, and part of the extra cost is import duty, which is a transfer. The parts are not measured. |  |  |
| Ford's lost operating profit | Use the net effect that Ford gives for 2026 | It is the only figure that takes account of both fires and of the trucks built later. Ford repeated it with ten months of the year known. | Leave the trucks built later out | +$483M |
| Costs and lost profit of Novelis | Add up the booked costs, not the effect on cash | The effect on cash includes payments that only shift in time. The two figures agree within 1 percent. | Use the effect on cash | −$14.5M |
| Costs and lost profit of Novelis | Count about 65 percent as a loss to society | Half of the $1.13 billion of extra supply cost is taken as import duty, and half of the $133 million of lost profit as gained by rivals. US duty on imported aluminium was 50 percent, but the company does not give the amount. | Count all of it *Disputed:* The size of the duty is our assumption. | not worked out |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). none

Serious injuries: 0 / 0 / 0 (low / central / high). none

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Ford's figures are company statements and forecasts of late 2025 to October 2026. Part of its extra cost is import duty on aluminium, which is a transfer.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Moneycontrol](https://www.moneycontrol.com/news/business/novelis-books-only-90-million-in-insurance-recoveries-from-oswego-fires-as-of-fy26-against-1-7-billion-impact-13955546.html) | other | USD 1,700,000,000 (2026) | Company free cash flow impact before insurance; includes working capital timing |
| [CBT News](https://www.cbtnews.com/novelis-to-restart-oswego-hot-mill/) | business_interruption | USD 1,500,000,000 to 2,000,000,000 (2026) | Ford cost of alternative supply |
| [Ford results for 2025, via Value The Markets](https://www.valuethemarkets.com/news/fords-adjusted-ebit-rises-amid-market-share-gains) | business_interruption | USD 2,000,000,000 (2025) | Effect on Ford's operating profit in 2025. |
