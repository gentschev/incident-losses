# Samsung Galaxy Note 7 battery fires

`samsung-note-7-2016` · product_health · started 2016-08 · confidence medium

Phones caught fire, the replacements did too, and the product was withdrawn within two months of launch.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $6.59B | $8.78B | $12.2B |
| Loss to society | $4.77B | $5.75B | $7.03B |
| Loss to those harmed, lives and injuries priced | $6.59B | $8.78B | $12.2B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Recall and scrapped phones: property_damage | 4,160.2 | 4,738.0 | 5,315.8 | 1 | calculated |
| 2 | Sales lost after the withdrawal: business_interruption | 2,426.8 | 4,044.6 | 6,875.9 | 0.25 | adopted |

### 1. Recall and scrapped phones

Two parts, both in won. The first recall in September 2016, which analysts put at 1 to 2 trillion won; the middle is used (Associated Press). And the cut of 2.6 trillion won in Samsung's own profit forecast for the third quarter, made when the phone was withdrawn in October (Reuters). The Associated Press says that the cut did not include the first recall. The cut holds refunds, scrapped phones and parts, and also the profit on sales lost in that quarter, so those lost sales are not added again below. Low and high use the two ends of the analysts' range.

| | Formula | Gives | Stored, KRW of 2016 |
|---|---|---|---|
| low | `recall_low + guidance_cut` | 3,600,000,000,000 | 3,600,000,000,000 |
| central | `mean(recall_low, recall_high) + guidance_cut` | 4,100,000,000,000 | 4,100,000,000,000 |
| high | `recall_high + guidance_cut` | 4,600,000,000,000 | 4,600,000,000,000 |

To 2025 US dollars: divide by 1,161 KRW for a dollar, then multiply by 1.3414 (US consumer prices).

### 2. Sales lost after the withdrawal

Samsung's own forecast of the profit it would lose in the next two quarters because the phone was gone: about 2.5 trillion won in October to December 2016 and about 1 trillion in January to March 2017. Buyers could take another phone at once, so a quarter is a loss to society. Low and high are the standard range for a published estimate, because Samsung never reported what the loss came to.

| | Formula | Gives | Stored, KRW of 2016 |
|---|---|---|---|
| low | `range_estimate_low * forecast_won` | 2,100,000,000,000 | 2,100,000,000,000 |
| central | `forecast_won` | 3,500,000,000,000 | 3,500,000,000,000 |
| high | `range_estimate_high * forecast_won` | 5,950,000,000,000 | 5,950,000,000,000 |

To 2025 US dollars: divide by 1,161 KRW for a dollar, then multiply by 1.3414 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `recall_low` | 1,000,000,000,000 | KRW | [Associated Press, 14 October 2016](https://apnews.com/article/bfe62bb5d9bc4b2ea76106ed381e3bc5) “That did not include the cost of Samsung's first recall, which analysts estimated at 1 trillion won to 2 trillion won.” First recall, September 2016. Lower end. |
| `recall_high` | 2,000,000,000,000 | KRW | [Associated Press, 14 October 2016](https://apnews.com/article/bfe62bb5d9bc4b2ea76106ed381e3bc5) “That did not include the cost of Samsung's first recall, which analysts estimated at 1 trillion won to 2 trillion won.” Upper end. |
| `guidance_cut` | 2,600,000,000,000 | KRW | [Reuters, in Fortune, 12 October 2016](https://fortune.com/2016/10/12/samsung-results-after-note-7) “the 2.6 trillion won ($2.3 billion) guidance cut reflects the sales and earning impact it currently expects” Cut in the profit forecast for the third quarter, from 7.8 to 5.2 trillion won. |
| `forecast_won` | 3,500,000,000,000 | KRW | [Samsung, October 2016](https://news.samsung.com/global/samsung-electronics-estimates-mid-3-trillion-won-negative-impact-for-q4-2016-and-q1-2017-due-to-galaxy-note7-discontinuation) “Samsung Electronics Estimates Mid-3 Trillion Won Negative Impact for Q4 2016 and Q1 2017” Mid-3 trillion, entered as 3.5 trillion. |

Standard values from `data/cost_model.toml`: `range_estimate_high` = 1.7, `range_estimate_low` = 0.6.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Recall and scrapped phones | The first recall is added to the cut in the profit forecast. | The Associated Press says that the cut did not include it. | Count the cut alone. *Disputed:* A reviewer would say that a fund manager told Reuters that the first forecast already held about 1 trillion won for the recall. The sum would then be 3.6 trillion won, the low amount. | −$1.73B |
| Recall and scrapped phones | All of this row counts as a loss to society. | Most of it is phones and parts that were scrapped, shipping and refunds for destroyed phones. | *Disputed:* A reviewer would say that part of the cut is profit on sales that went to other makers. The split is not published. | not worked out |
| Sales lost after the withdrawal | A quarter of the lost sales is a loss to society. | Buyers could take another phone at once. |  |  |
| Sales lost after the withdrawal | Samsung's own forecast is used. | No later measurement was found. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). none reported in the sources read

Serious injuries: not known (low / central / high). not sourced

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Reuters, via Business Standard](https://www.business-standard.com/article/reuters/samsung-flags-5-3-billion-profit-hit-from-note-7-failure-116101400119_1.html) | business_interruption | USD 5,300,000,000 (2016) | Forecast hit to operating profit over three quarters. Includes lost sales that went to rivals, a transfer |
| [Samsung forecast of lost profit](https://news.samsung.com/global/samsung-electronics-estimates-mid-3-trillion-won-negative-impact-for-q4-2016-and-q1-2017-due-to-galaxy-note7-discontinuation) | business_interruption | KRW 3,500,000,000,000 (2016) | Effect on operating profit, October 2016 to March 2017; "mid-3 trillion" read as 3.5 |
