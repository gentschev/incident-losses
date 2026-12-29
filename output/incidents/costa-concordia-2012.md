# Costa Concordia wreck

`costa-concordia-2012` · transport · started 2012-01-13 · confidence medium

Captain's deviation grounded the ship; wreck removal became very costly.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $2.12B | $2.65B | $3.26B |
| Loss to society | $2.03B | $2.56B | $3.1B |
| Loss to those harmed, lives and injuries priced | $2.2B | $2.84B | $3.95B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Ship written off: property_damage | 577.7 | 722.1 | 903.0 | 1 | adopted |
| 2 | Wreck removal: response_cleanup | 1,305.5 | 1,631.9 | 1,890.3 | 1 | adopted |
| 3 | Lost use of the ship: business_interruption | 119.2 | 126.2 | 214.5 | 0.25 | adopted |
| 4 | Other liability costs: other_loss | 120.2 | 174.1 | 255.7 | 1 | calculated |
| 5 | Payments to passengers, crew and families: death_injury_compensation (beside the loss, not added) | 108.4 | 151.8 | 189.7 | 0 | adopted |

### 1. Ship written off

Carnival wrote off the ship at its book value of $515 million, which is after depreciation. It was insured for 405 million euros, about $513 million. Low and high are the standard range for booked costs (0.8 and 1.25 times).

| | Formula | Gives | Stored, USD of 2012 |
|---|---|---|---|
| low | `(book_value) * range_reported_low` | 412,000,000 | 412,000,000 |
| central | `book_value` | 515,000,000 | 515,000,000 |
| high | `(book_value) * range_reported_high` | 643,750,000 | 644,000,000 |

To 2025 US dollars: multiply by 1.4022 (US consumer prices).

### 2. Wreck removal

Wreck removal, estimated at $1.2 billion (Maritime Executive, 2014). Low takes off a fifth, the standard for reported costs. High is the highest total of the liability insurers, $1.5 billion, less what was paid to people, as if nothing else had been left. The $2 billion often quoted includes the ship.

| | Formula | Gives | Stored, USD of 2014 |
|---|---|---|---|
| low | `wreck_removal * range_reported_low` | 960,000,000 | 960,000,000 |
| central | `wreck_removal` | 1,200,000,000 | 1,200,000,000 |
| high | `pi_loss_high - paid_people_eur / fx("EUR", 2014)` | 1,388,405,934 | 1,390,000,000 |

To 2025 US dollars: multiply by 1.3599 (US consumer prices).

### 3. Lost use of the ship

Carnival's estimate of $85-95M for loss of use of the ship in 2012; central is the middle. High is the standard for an estimate, 1.7 times, because a replacement came only later and the estimate ends with 2012. Passengers could book other cruises at once, so the share is 0.25.

| | Formula | Gives | Stored, USD of 2012 |
|---|---|---|---|
| low | `loss_of_use_low` | 85,000,000 | 85,000,000 |
| central | `loss_of_use_mid` | 90,000,000 | 90,000,000 |
| high | `loss_of_use_mid * range_estimate_high` | 153,000,000 | 153,000,000 |

To 2025 US dollars: multiply by 1.4022 (US consumer prices).

### 4. Other liability costs

Liability insurers' total of $1.44bn less wreck removal of $1.2bn = $240M, less about $112M (EUR 84M) paid to passengers, crew and families = $128M. It covers baggage, pollution, port works and lawyers. The split is not published. Low and high use the lowest and the highest total that insurers gave, $1.4bn and $1.5bn.

| | Formula | Gives | Stored, USD of 2014 |
|---|---|---|---|
| low | `pi_loss_low - wreck_removal - paid_people_eur / fx("EUR", 2014)` | 88,405,934 | 88,400,000 |
| central | `pi_loss - wreck_removal - paid_people_eur / fx("EUR", 2014)` | 128,405,934 | 128,000,000 |
| high | `pi_loss_high - wreck_removal - paid_people_eur / fx("EUR", 2014)` | 188,405,934 | 188,000,000 |

To 2025 US dollars: multiply by 1.3599 (US consumer prices).

### 5. Payments to passengers, crew and families

EUR 84M paid to passengers, crew and relatives of the dead, as Costa told the court. It includes some refunds and luggage, so low is EUR 60M. High adds a quarter, the standard for reported amounts, for later court awards.

| | Formula | Gives | Stored, EUR of 2014 |
|---|---|---|---|
| low | `payments_low_eur` | 60,000,000 | 60,000,000 |
| central | `paid_people_eur` | 84,000,000 | 84,000,000 |
| high | `paid_people_eur * range_reported_high` | 105,000,000 | 105,000,000 |

To 2025 US dollars: divide by 0.7527 EUR for a dollar, then multiply by 1.3599 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `book_value` | 515,000,000 | USD | [Carnival first quarter 2012 results, via Maritime Executive](https://maritime-executive.com/article/carnival-corp-reports-first-quarter-results-reflects-on-costa-concordia-expenses) “insurance recoverable of $515 million (€384 million), which offset the write off of the net carrying value” Net carrying value, after depreciation. |
| `wreck_removal` | 1,200,000,000 | USD | [Maritime Executive,](https://maritime-executive.com/magazine/safe-passage) “The follow-on cost to remove the Costa Concordia has been estimated at $1.2 billion. Last year’s annual report” Wreck removal. |
| `loss_of_use_low` | 85,000,000 | USD | [Carnival Corporation, 2012](http://www.prnewswire.com/news-releases/carnival-corporation--plc-required-announcement-on-financial-impact-of-costa-concordia-137402173.html) “the impact to 2012 earnings for loss of use is expected to be approximately $85-$95 million” Loss of use of the ship in 2012. |
| `loss_of_use_mid` | 90,000,000 | USD | [Carnival Corporation, 2012](http://www.prnewswire.com/news-releases/carnival-corporation--plc-required-announcement-on-financial-impact-of-costa-concordia-137402173.html) “the impact to 2012 earnings for loss of use is expected to be approximately $85-$95 million” Loss of use of the ship in 2012. |
| `pi_loss` | 1,440,000,000 | USD | [Artemis, 2014](https://www.artemis.bm/news/costa-concordia-insured-loss-rises-again-close-to-2-billion/) “total protection-and-indemnity (P&I) insured loss to approximately $1.44 billion” P&I $1.44B plus hull about $0.5B. |
| `paid_people_eur` | 84,000,000 | EUR | [Courthouse News Service,](https://www.courthousenews.com/italy-court-awards-costa-concordia-passenger-over-100000) “it had paid out 84 million euros in compensation to passengers, crew and relatives of the 32 dead” Passengers, crew and relatives of the 32 dead. |
| `payments_low_eur` | 60,000,000 | EUR | **Our judgement.** The EUR 84M includes some refunds and luggage, so low is EUR 60M. |
| `pi_loss_high` | 1,500,000,000 | USD | [Director of claims of the Standard Club, the lead liability insurer, 2021](https://www.youtube.com/watch?v=HdHSleOGKgs) “with a p i estimate of 1.5 billion dollars” Liability insurance. He gives about half a billion more for the ship. |
| `pi_loss_low` | 1,400,000,000 | USD | [Same talk, description of the programme](https://www.youtube.com/watch?v=HdHSleOGKgs) “was estimated to cost $1.4 billion” |

Standard values from `data/cost_model.toml`: `range_estimate_high` = 1.7, `range_reported_high` = 1.25, `range_reported_low` = 0.8.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Ship written off | Book value is used, not insured value or the building cost. | It is the value just before the loss, after depreciation. | Use the building cost of about $565M to $570M, which takes nothing off for age. | not worked out |
| Wreck removal | The 2014 estimate of $1.2B is used for removing the wreck. | It fits the $1.4B to $1.5B that liability insurers give in all. Totals of about $2B include the ship. | Use the 1.5 billion euros that the head of Costa named in July 2014, with the damage on the island. | not worked out |
| Lost use of the ship | Carnival's estimate for 2012 is the central case and a quarter of it is a loss to society. | Passengers could book other cruises at once. |  |  |
| Other liability costs | Taken as the liability insurers' total less wreck removal and less payments to people. | The split of the $1.44B is not published. It covers baggage, pollution, port works and lawyers. |  |  |
| the whole record | No separate row for lawyers and courts, and no lost bookings at Carnival or lost tourism. | The liability remainder includes lawyers. The record has no figure for the rest. |  |  |

## Lives and injuries

Deaths: 32 / 32 / 32 (low / central / high). 27 passengers and 5 crew

Serious injuries: 64 / 64 / 157 (low / central / high). 157 people were injured, 64 of them badly (CruiseMapper).

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Artemis](https://www.artemis.bm/news/costa-concordia-insured-loss-rises-again-close-to-2-billion/) | insured | USD 2,000,000,000 (2014) | P&I $1.44B plus hull about $0.5B. |
| [Maritime Executive](https://maritime-executive.com/magazine/safe-passage) | response_cleanup | USD 1,200,000,000 (2014) | Wreck removal. |
| [Carnival Corporation](http://www.prnewswire.com/news-releases/carnival-corporation--plc-required-announcement-on-financial-impact-of-costa-concordia-137402173.html) | business_interruption | USD 90,000,000 (2012) | Loss of use of the ship in 2012. |
| [Courthouse News Service](https://www.courthousenews.com/italy-court-awards-costa-concordia-passenger-over-100000) | settlement_compensation | EUR 84,000,000 (2014) | Passengers, crew and relatives of the 32 dead. |
