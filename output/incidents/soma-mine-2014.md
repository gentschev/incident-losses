# Soma coal mine fire

`soma-mine-2014` · industrial · started 2014-05-13 · confidence low

An underground fire filled a coal mine with carbon monoxide.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $45.9M | $106M | $396M |
| Loss to society | $36.8M | $88M | $306M |
| Loss to those harmed, lives and injuries priced | $700M | $1.69B | $4.91B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Lost margin on coal: business_interruption | 18.0 | 36.7 | 179.0 | 0.5 | calculated |
| 2 | Loss of the mine: property_damage | 20.4 | 51.0 | 170.3 | 1 | calculated |
| 3 | Rescue, sealing and court costs: response_cleanup | 7.5 | 18.6 | 46.6 | 1 | assumed |
| 4 | Compensation to families: death_injury_compensation (beside the loss, not added) | 0.0 | 7.6 | 10.5 | 0 | adopted |

### 1. Lost margin on coal

2013 output of 3.57M tons at the contract price of 27.45 lira = 98M lira of sales for one year lost, at the 60 percent default margin for mining = 59M lira. Low is six months. High is two years for this mine and two others closed, about 6M tons a year at 40 lira, at the same margin. Share 0.5: other mines and imports could supply part.

| | Formula | Gives | Stored, TRY of 2014 |
|---|---|---|---|
| low | `output_2013*coal_price*margin_mining*0.5` | 29,369,765 | 29,000,000 |
| central | `output_2013*coal_price*margin_mining` | 58,739,530 | 59,000,000 |
| high | `years_closed_high*output_three_mines*coal_price_high*margin_mining` | 288,000,000 | 288,000,000 |

To 2025 US dollars: divide by 2.189 TRY for a dollar, then multiply by 1.3599 (US consumer prices).

### 2. Loss of the mine

The operator put another underground mine of 2M tons a year, near Zonguldak, at $200M, or $100 per yearly ton (Mining Technology, 2014). At that price Eynez, with 2.5M tons, would cost $250M = 547M lira new. Central is 15 percent of that, because the contract of 15M tons was nearly used up. High is 50 percent. Both shares are our assumptions. Low is the standard range for an assumption.

| | Formula | Gives | Stored, TRY of 2014 |
|---|---|---|---|
| low | `new_mine_cost/new_mine_output*eynez_capacity*fx("TRY",2014)*life_left*range_allowance_low` | 32,828,136 | 32,800,000 |
| central | `new_mine_cost/new_mine_output*eynez_capacity*fx("TRY",2014)*life_left` | 82,070,341 | 82,100,000 |
| high | `new_mine_cost/new_mine_output*eynez_capacity*fx("TRY",2014)*life_left_high` | 273,567,802 | 274,000,000 |

To 2025 US dollars: divide by 2.189 TRY for a dollar, then multiply by 1.3599 (US consumer prices).

### 3. Rescue, sealing and court costs

Allowance of 30M lira for about four days of rescue, fire control, sealing of the mine, investigation and court costs. No total was found. It is about a fifth of the response to the Upper Big Branch explosion in this data set, because wages in Turkey were about a fifth of those in the US. The state company reports about 51M lira of court and guarantee costs beside compensation, over many years. Low and high are the standard range for an assumption.

| | Formula | Gives | Stored, TRY of 2014 |
|---|---|---|---|
| low | `response_allowance*range_allowance_low` | 12,000,000 | 12,000,000 |
| central | `response_allowance` | 30,000,000 | 30,000,000 |
| high | `response_allowance*range_allowance_high` | 75,000,000 | 75,000,000 |

To 2025 US dollars: divide by 2.189 TRY for a dollar, then multiply by 1.3599 (US consumer prices).

### 4. Compensation to families

Compensation paid so far, in mixed price years. High is the state coal company's claim on the operator for compensation and costs. The lira's fall makes the dollar value too low.

| | Formula | Gives | Stored, TRY of 2026 |
|---|---|---|---|
| low | `0` | 0 | 0 |
| central | `compensation_paid` | 309,442,000 | 309,442,000 |
| high | `state_claim` | 428,600,000 | 428,600,000 |

To 2025 US dollars: divide by 39.45 TRY for a dollar, then multiply by 0.9666 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `output_2013` | 3,566,456 | tons | [Turkish Ombudsman, Soma report, December 2014](https://paylasim.ombudsman.gov.tr/dokuman/documentuploads/soma%20rapor%2030122014/files/basic-html/page144.html) “2013 1.500.000,00 3.566.456,76” |
| `coal_price` | 27.45 | TRY a ton | [Wikipedia, Soma mine disaster](https://en.wikipedia.org/wiki/Soma_mine_disaster) “at 27.45 lira per ton” Price in the contract of 2009. Not raised for inflation to 2014. |
| `years_closed_high` | 2 | years | **Our judgement.** High value: two years without output. Our assumption, without a source. |
| `output_three_mines` | 6,000,000 | tons a year | **Our judgement.** High value: this mine and two others that were closed, about 6 million tons a year. Our assumption, without a source. |
| `coal_price_high` | 40 | TRY a ton | **Our judgement.** High value: 40 lira a ton. Our assumption, without a source. |
| `eynez_capacity` | 2,500,000 | tons a year | [Mining Technology, Eynez coal mine](https://www.mining-technology.com/projects/eynez-coal-mine-soma-manisa) “has a production capacity of 2.5 million tonnes per annum” |
| `life_left_high` | 0.5 | share | **Our judgement.** High value: half of the cost of a new mine. Our assumption, without a source. |
| `compensation_paid` | 309,442,000 | TRY | [Medyascope, 13 May 2026](https://medyascope.tv/2026/05/13/soma-maden-faciasinin-12-yili-aileler-hala-adalet-bekliyor/) “309 milyon 442 bin lira maddi ve manevi tazminat ödendi” Figure of the energy ministry, paid over 12 years in 682 court cases, in mixed prices. |
| `state_claim` | 428,600,000 | TRY | [Turkish Coal Enterprises, via Cumhuriyet](https://www.cumhuriyet.com.tr/turkiye/sirketler-tki-yi-zarara-ugratti-fatura-devlete-kaldi-2565544) “güncel tutar 377.2 milyon TL” 377.2 million of compensation plus about 51.4 million of court and guarantee costs. |
| `new_mine_cost` | 200,000,000 | USD | [Mining Technology, Eynez coal mine, May 2014](https://www.mining-technology.com/projects/eynez-coal-mine-soma-manisa) “initially produce two million tonnes of coal annually. The company estimates the development cost of the coal field to reach $200m” For another underground mine that the operator planned near Zonguldak. That one is for hard coal, Soma is lignite. |
| `new_mine_output` | 2,000,000 | tons a year | [Mining Technology, Eynez coal mine, May 2014](https://www.mining-technology.com/projects/eynez-coal-mine-soma-manisa) “initially produce two million tonnes of coal annually. The company estimates the development cost of the coal field to reach $200m” Output of the planned mine near Zonguldak. |
| `life_left` | 0.15 | share | **Our judgement.** Part of the value of a new mine that was left. The contract of 15 million tons from 2009 was nearly used up at 2.5 to 3.6 million tons a year. |
| `response_allowance` | 30,000,000 | TRY | **Our judgement.** Allowance. Four days of rescue, fire control, sealing of the mine, investigation and courts. About $14 million, a fifth of the response to Upper Big Branch in this data set, because wages in Turkey were about a fifth of those in the US. |

Standard values from `data/cost_model.toml`: `margin_mining` = 0.6, `range_allowance_high` = 2.5, `range_allowance_low` = 0.4.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Lost margin on coal | Use the contract price of 2009 | It is the price the state company paid the operator. The basis does not say why it was not raised to 2014. | Use the 40 lira of the high value | +$16.7M |
| Loss of the mine | Value the mine at a share of the cost of a new one | The contract of 15 million tons was nearly used up, so little of its life was left. No book value was found. | Use half, as in the high value | +$119M |
| Rescue, sealing and court costs | Scale the response to Upper Big Branch by wages | No cost of the rescue was found. The other mine disaster in the data set has company figures. | Leave the row without an amount | not worked out |

## Lives and injuries

Deaths: 301 / 301 / 301 (low / central / high). official

Serious injuries: 162 / 162 / 162 (low / central / high). injured

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Unit prices used in the build-up: https://en.wikipedia.org/wiki/Soma_mine_disaster, https://www.mining-technology.com/projects/eynez-coal-mine-soma-manisa.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Medyascope](https://medyascope.tv/2026/05/13/soma-maden-faciasinin-12-yili-aileler-hala-adalet-bekliyor/) | settlement_compensation | TRY 309,442,000 (2026) | Compensation paid so far; mixed price years; quote is from research notes, verify on next pass |
| [Cumhuriyet (TKI)](https://www.cumhuriyet.com.tr/turkiye/sirketler-tki-yi-zarara-ugratti-fatura-devlete-kaldi-2565544) | settlement_compensation | TRY 377,200,000 (2026) | State coal company's claim on the operator for compensation it paid; the high figure adds court and guarantee costs. Mixed price years; price year assumed. |
