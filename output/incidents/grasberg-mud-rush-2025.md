# Grasberg block cave mud rush

`grasberg-mud-rush-2025` · industrial · started 2025-09-08 · confidence low

Wet material flooded the underground mine, killing seven and halting much of production into 2026.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $4.18B | $6.7B | $11.3B |
| Loss to society | $2.76B | $4.22B | $6.75B |
| Loss to those harmed, lives and injuries priced | $4.19B | $6.73B | $11.4B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Copper and gold sold later: business_interruption | 2,822.5 | 4,949.0 | 9,134.4 | 0.5 | calculated |
| 2 | Idle mine, recovery and restoration: other_loss | 1,353.2 | 1,748.6 | 2,184.5 | 1 | calculated |

### 1. Copper and gold sold later

Lost sales of the Indonesian company, all owners together. Plan before the accident: 445M pounds of copper and 345,000 ounces of gold in the fourth quarter of 2025, then 1.7bn pounds and 1.6M ounces in 2026. Produced or expected: 49M pounds and 61,000 ounces in that quarter, then about 0.8bn pounds and 0.70M ounces in 2026. The gap is about 1.30bn pounds and 1.18M ounces. At $5.33 to $6.25 a pound and $4,078 to $4,500 an ounce it is worth about $12.9B. Margin 73 percent, from the company's own unit revenue and site costs in January to September 2025, gives $9.5B. The ore stays in the ground. The licence runs to 2041 and an extension is agreed in principle, so this metal can be sold about 16 years later. At 5 percent a year, 54 percent of the margin is lost by waiting. Low uses the 60 percent default margin for mining and 3 percent a year. High assumes nothing is recovered. Losses after 2026 are not counted. Share 0.5: other mines could supply part.

| | Formula | Gives | Stored, USD of 2026 |
|---|---|---|---|
| low | `lost_sales * margin_mining * waiting(wait_rate_low, years_until_sold)` | 2,924,563,400 | 2,920,000,000 |
| central | `lost_sales * margin * waiting(wait_rate, years_until_sold)` | 5,122,845,620 | 5,120,000,000 |
| high | `lost_sales * margin` | 9,453,689,879 | 9,450,000,000 |

To 2025 US dollars: multiply by 0.9666 (US consumer prices).

### 2. Idle mine, recovery and restoration

Costs that went on without output, plus recovery and restoration: $625M in 2025 (annual report; the $743M given there includes $118M of depreciation), $934M in January to September 2026, and about $250M expected in the last quarter. They are outside the company's unit costs, so they do not repeat the margin row. Low is the $1.4B of the twelve months to September 2026. High is 1.25 times the central amount.

| | Formula | Gives | Stored, USD of 2026 |
|---|---|---|---|
| low | `cost_12_months` | 1,400,000,000 | 1,400,000,000 |
| central | `idle_2025 + idle_2026_9m + idle_2026_q4` | 1,809,000,000 | 1,809,000,000 |
| high | `(idle_2025 + idle_2026_9m + idle_2026_q4) * range_reported_high` | 2,261,250,000 | 2,260,000,000 |

To 2025 US dollars: multiply by 0.9666 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `lb_plan_q4` | 445,000,000 | pounds of copper | [Freeport-McMoRan update of 24 September 2025](https://www.sec.gov/Archives/edgar/data/831259/000083125925000042/fcx_250924-ptfixupdate.htm) “previously estimated sales of 445 million pounds of copper and 345,000 ounces of gold” |
| `oz_plan_q4` | 345,000 | ounces of gold | [Freeport-McMoRan update of 24 September 2025](https://www.sec.gov/Archives/edgar/data/831259/000083125925000042/fcx_250924-ptfixupdate.htm) |
| `lb_plan_2026` | 1,700,000,000 | pounds of copper | [Freeport-McMoRan update of 24 September 2025](https://www.sec.gov/Archives/edgar/data/831259/000083125925000042/fcx_250924-ptfixupdate.htm) “previous production estimates for 2026 approximated 1.7 billion pounds of copper and 1.6 million ounces of gold” |
| `oz_plan_2026` | 1,600,000 | ounces of gold | [Freeport-McMoRan update of 24 September 2025](https://www.sec.gov/Archives/edgar/data/831259/000083125925000042/fcx_250924-ptfixupdate.htm) |
| `lb_made_q4` | 49,000,000 | pounds of copper | [Freeport-McMoRan results for the fourth quarter of 2025](https://www.sec.gov/Archives/edgar/data/831259/000083125926000006/a4q2025exhibit991.htm) “Production \| 49 \| \| 429” Produced. Sales were 112 million, because stock was sold off; stock sold now cannot be sold later. |
| `oz_made_q4` | 61,000 | ounces of gold | [Freeport-McMoRan results for the fourth quarter of 2025](https://www.sec.gov/Archives/edgar/data/831259/000083125926000006/a4q2025exhibit991.htm) “Production \| 61 \| \| 428” |
| `lb_expected_2026` | 800,000,000 | pounds of copper | [Freeport-McMoRan results for the third quarter of 2026](https://www.sec.gov/Archives/edgar/data/831259/000083125926000045/a3q2026exhibit991.htm) “Consolidated sales volumes from PTFI are expected to approximate 0.7 billion pounds of copper and 632 thousand ounces of gold” Sales of 0.7 billion plus 100 million produced and still in stock. |
| `oz_expected_2026` | 702,000 | ounces of gold | [Freeport-McMoRan results for the third quarter of 2026](https://www.sec.gov/Archives/edgar/data/831259/000083125926000045/a3q2026exhibit991.htm) “deferrals of approximately 100 million pounds of copper and 70 thousand ounces of gold” 632 thousand sold plus 70 thousand in stock. |
| `price_lb_q4` | 5.33 | USD a pound | [Freeport-McMoRan results for the fourth quarter of 2025](https://www.sec.gov/Archives/edgar/data/831259/000083125926000006/a4q2025exhibit991.htm) “Average realized price per pound $ 5.33” All mines of the group. |
| `price_oz_q4` | 4,078 | USD an ounce | [Freeport-McMoRan results for the fourth quarter of 2025](https://www.sec.gov/Archives/edgar/data/831259/000083125926000006/a4q2025exhibit991.htm) “Average realized price per ounce $ 4,078” |
| `price_lb_2026` | 6.25 | USD a pound | [Freeport-McMoRan results for the third quarter of 2026](https://www.sec.gov/Archives/edgar/data/831259/000083125926000045/a3q2026exhibit991.htm) “Average realized price per pound \| $6.54 \| $4.68 \| $6.25” All mines of the group, January to September 2026. |
| `price_oz_2026` | 4,500 | USD an ounce | **Our judgement.** Rounded. The company realized $4,583 in January to September 2026 and assumes $4,000 for the last quarter. |
| `revenue_per_lb` | 7.58 | USD a pound of copper | [Freeport-McMoRan results for the third quarter of 2026](https://www.sec.gov/Archives/edgar/data/831259/000083125926000045/a3q2026exhibit991.htm) “Average realized price per pound $4.42; By-product credits (3.16)” January to September 2025: copper $4.42 plus gold and silver $3.16. |
| `cost_per_lb` | 2.04 | USD a pound of copper | [Freeport-McMoRan results for the third quarter of 2026](https://www.sec.gov/Archives/edgar/data/831259/000083125926000045/a3q2026exhibit991.htm) “Site production and delivery $1.88; Treatment charges 0.16” January to September 2025. Royalties and export duties are left out: the state loses them. |
| `wait_rate_low` | 0.03 | a year | **Our judgement.** A lower rate than the standard 5 percent. |
| `years_until_sold` | 16 | years | [Freeport-McMoRan annual report 2025](https://www.sec.gov/Archives/edgar/data/831259/000083125926000012/fcx-20251231.htm) “beyond the current expiration in 2041” From 2025 to the end of the licence. The ore not mined now is mined last. |
| `cost_12_months` | 1,400,000,000 | USD | [Freeport-McMoRan results for the third quarter of 2026](https://www.sec.gov/Archives/edgar/data/831259/000083125926000045/a3q2026exhibit991.htm) Idle facility and restoration costs in the twelve months to September 2026. |
| `idle_2025` | 625,000,000 | USD | [Freeport-McMoRan annual report 2025](https://www.sec.gov/Archives/edgar/data/831259/000083125926000012/fcx-20251231.htm) “charges totaling (i) $625 million ($0.52 per pound of copper) for idle facility costs and direct recovery expenses” Without $118M of depreciation. |
| `idle_2026_9m` | 934,000,000 | USD | [Freeport-McMoRan results for the third quarter of 2026](https://www.sec.gov/Archives/edgar/data/831259/000083125926000045/a3q2026exhibit991.htm) January to September 2026, without depreciation. |
| `idle_2026_q4` | 250,000,000 | USD | **Our judgement.** About the $244M of the quarter before. |
| `lost_sales` | 12,934,832,000 | USD | `(lb_plan_q4 - lb_made_q4) * price_lb_q4 + (lb_plan_2026 - lb_expected_2026) * price_lb_2026 + (oz_plan_q4 - oz_made_q4) * price_oz_q4 + (oz_plan_2026 - oz_expected_2026) * price_oz_2026` Copper and gold not produced, at the prices of the time. |
| `margin` | 0.730871 | share of sales | `1 - cost_per_lb / revenue_per_lb`  |

Standard values from `data/cost_model.toml`: `margin_mining` = 0.6, `range_reported_high` = 1.25, `wait_rate` = 0.05.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Copper and gold sold later | Ore that was not mined is sold in 2041, so only the value lost by waiting counts. | It stays in the ground and the mine reopens. The capacity of the mine is full until the licence ends. | Count all of the lost margin, as if the ore were gone. | +$4.19B |
| Copper and gold sold later | Losses after 2026 are not counted. | The company expects normal output in 2027, and nobody has published a shortfall for that year. | Add part of 2027. | not worked out |
| Copper and gold sold later | The 73 percent margin is that of January to September 2025, applied to the higher prices of 2026. | It is the company's own figure for the months before the accident. | Subtract the cost in dollars instead. The margin would then be higher. | +$537M |
| Copper and gold sold later | Half is a loss to society. | Other copper mines could supply part of the metal. |  |  |

## Lives and injuries

Deaths: 7 / 7 / 7 (low / central / high). workers

Serious injuries: not known (low / central / high). not sourced

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Most of the loss is copper and gold not sold in the fourth quarter of 2025 and in 2026. The ore stays in the ground and can be mined later, so only the value lost by waiting is counted. If none of it were ever recovered, the total would be about $11 billion. Output is not expected to be back to normal before 2027 or later, and those losses are not counted.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Freeport-McMoRan 10-Q (SEC)](https://www.sec.gov/Archives/edgar/data/831259/000083125926000036/R13.htm) | insured | USD 700,000,000 (2026) | Insurance settlement |
| [Freeport-McMoRan Q3 2026 release (SEC)](https://www.sec.gov/Archives/edgar/data/831259/000083125926000045/fcx3q26cc_final.htm) | response_cleanup | USD 1,400,000,000 (2026) | Idle facility and restoration costs, 12 months to Sept 2026 |
| [Freeport-McMoRan annual report 2025 (Form 10-K)](https://www.sec.gov/Archives/edgar/data/831259/000083125926000012/fcx-20251231.htm) | response_cleanup | USD 743,000,000 (2025) | Idle facility cost and direct recovery expense, September to December 2025. Lost sales are not included. |
