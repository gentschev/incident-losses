# Jaguar Land Rover cyberattack

`jaguar-land-rover-2025` · cyber · started 2025-08-31 · confidence medium

The carmaker shut its systems and stopped all production for more than five weeks. Thousands of suppliers lost orders.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $1.36B | $2.06B | $2.87B |
| Loss to society | $811M | $1.2B | $1.61B |
| Loss to those harmed, lives and injuries priced | $1.36B | $2.06B | $2.87B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Lost profit at the carmaker: business_interruption | 725.5 | 1,087.6 | 1,599.8 | 0.5 | calculated |
| 2 | Response and recovery costs: response_cleanup | 258.1 | 342.3 | 342.3 | 1 | adopted |
| 3 | Suppliers, dealers and local businesses: business_interruption | 380.5 | 632.0 | 929.6 | 0.5 | calculated |

### 1. Lost profit at the carmaker

The Cyber Monitoring Centre puts a week without UK production at £108 million of lost profit and unrecovered fixed cost. The company says production stopped for five weeks, restarted on 8 October and was normal in mid-November. Five weeks of full stop and 5.3 weeks at half speed give £826 million. Low assumes a third was built and sold later. High uses the slower recovery to early January that the Centre assumed. Plants outside the United Kingdom are not counted. Buyers could choose other makes or wait, so the share is 0.5.

| | Formula | Gives | Stored, GBP of 2025 |
|---|---|---|---|
| low | `weeks_lost * weekly_loss * (1 - built_later)` | 550,800,000 | 551,000,000 |
| central | `weeks_lost * weekly_loss` | 826,200,000 | 826,000,000 |
| high | `centre_weeks_lost * weekly_loss` | 1,215,000,000 | 1,215,000,000 |

To 2025 US dollars: divide by 0.7595 GBP for a dollar, then multiply by 1.0000 (US consumer prices).

### 2. Response and recovery costs

Costs of the cyber incident stated by the company: £196 million in the quarter to September 2025 and £64 million in the quarter to December 2025.

| | Formula | Gives | Stored, GBP of 2025 |
|---|---|---|---|
| low | `costs_q2` | 196,000,000 | 196,000,000 |
| central | `costs_q2 + costs_q3` | 260,000,000 | 260,000,000 |
| high | `costs_q2 + costs_q3` | 260,000,000 | 260,000,000 |

To 2025 US dollars: divide by 0.7595 GBP for a dollar, then multiply by 1.0000 (US consumer prices).

### 3. Suppliers, dealers and local businesses

Suppliers, dealers and local businesses. The Cyber Monitoring Centre puts the loss of all UK firms at £1.9 billion and more than 5,000 organisations, but does not split it. Taken off are the carmaker at £108 million a week on the output path that the Centre assumed, with the cars made up later, and the response costs. That leaves £706 million (high). Production was normal about seven weeks sooner than the Centre assumed, so only 68 percent of the output was lost; central is scaled down by that, to £480 million. Low also assumes that the later catch-up is not in the £1.9 billion. Same share as the maker. Check: the society part of the three rows is about £910 million; national statistics show car making took 0.17 points, about £425 million, off UK output in September alone.

| | Formula | Gives | Stored, GBP of 2025 |
|---|---|---|---|
| low | `(centre_total - centre_weeks_lost * weekly_loss - costs_q2 - costs_q3) * weeks_lost / centre_weeks_lost` | 289,000,000 | 289,000,000 |
| central | `(centre_total - (centre_weeks_lost - centre_catch_up) * weekly_loss - costs_q2 - costs_q3) * weeks_lost / centre_weeks_lost` | 479,944,000 | 480,000,000 |
| high | `centre_total - (centre_weeks_lost - centre_catch_up) * weekly_loss - costs_q2 - costs_q3` | 705,800,000 | 706,000,000 |

To 2025 US dollars: divide by 0.7595 GBP for a dollar, then multiply by 1.0000 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `weekly_loss` | 108,000,000 | GBP a week | [Cyber Monitoring Centre, October 2025](https://cybermonitoringcentre.com/2025/10/22/cyber-monitoring-centre-statement-on-the-jaguar-land-rovercyber-incident-october-2025/) “each week resulting in a modelled loss to JLR’s UK manufacturing operations of £108 million” Lost profit and fixed costs, UK manufacturing. |
| `weeks_stop` | 5 | weeks | [Jaguar Land Rover annual report 2026](https://www.jlr.com/annual-report-2026) “Production was paused for five weeks before restarting on 8 October and returning to normal levels in mid‑November” Full stop. |
| `weeks_half` | 5.3 | weeks | [Jaguar Land Rover annual report 2026](https://www.jlr.com/annual-report-2026) “returning to normal levels in mid‑November” 37 days from 8 October to 14 November 2025. |
| `half` | 0.5 | share of full output lost | **Our judgement.** A straight line from nothing to full output loses half on average. The Centre makes the same assumption. |
| `built_later` | 0.333333 | share | **Our judgement.** Low assumes a third was built and sold later. |
| `costs_q2` | 196,000,000 | GBP | [Jaguar Land Rover, second quarter results](https://media.jlr.com/corporate/news/2025/11/jlr-performance-impacted-challenging-quarter) “Exceptional items of £238m in the quarter reflect cyber related costs of £196m” Quarter to September 2025. |
| `costs_q3` | 64,000,000 | GBP | [JLR, third quarter fiscal 2026 results](https://www.jlr.com/news/2026/02/jlr-q3-performance-impacted-previously-indicated-challenges) “Exceptional items of £74m in the quarter includes £64m of costs related to the cyber incident.” Quarter to December 2025. |
| `centre_total` | 1,900,000,000 | GBP | [Cyber Monitoring Centre, October 2025](https://cybermonitoringcentre.com/2025/10/22/cyber-monitoring-centre-statement-on-the-jaguar-land-rovercyber-incident-october-2025/) “The CMC modelled loss for the event is £1.9 billion” Carmaker, suppliers, dealers and other firms in the United Kingdom. |
| `centre_weeks_half` | 12.5 | weeks | [Cyber Monitoring Centre, October 2025](https://cybermonitoringcentre.com/2025/10/22/cyber-monitoring-centre-statement-on-the-jaguar-land-rovercyber-incident-october-2025/) “a straight-line recovery from 8 October when the return to limited production was announced, to early January 2026” Recovery that the Centre assumed. |
| `centre_catch_up` | 2.6 | weeks of output | [Cyber Monitoring Centre, October 2025](https://cybermonitoringcentre.com/2025/10/22/cyber-monitoring-centre-statement-on-the-jaguar-land-rovercyber-incident-october-2025/) “a period of three months where JLR is able to increase production to 120% of pre-event capacity” 13 weeks at 20 percent above normal. |
| `weeks_lost` | 7.65 | weeks of output | `weeks_stop + weeks_half * half` What happened. |
| `centre_weeks_lost` | 11.25 | weeks of output | `weeks_stop + centre_weeks_half * half` What the Centre assumed, before cars made up later. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Lost profit at the carmaker | The Centre's weekly loss is applied to the observed length of the stop, not its £1.9 billion total. | Production was normal about seven weeks sooner than the Centre assumed, and the total was not updated. | *Disputed:* A reviewer would say this record is not independent of the Centre figure it is compared with, because it uses that model. | not worked out |
| Lost profit at the carmaker | The central case does not deduct cars built and sold later from the harmed total. | Deferral and rivals' gains are put in the society share. | Take off a third, as in the low case. | −$363M |
| Lost profit at the carmaker | Half is a loss to society. | Buyers could choose other makes or wait. |  |  |
| Suppliers, dealers and local businesses | Losses beyond the carmaker are added. | The Cyber Monitoring Centre counts more than 5,000 organisations. Their part is what the Centre's total leaves, scaled to the output really lost. | Count the carmaker only. *Disputed:* A reviewer would use one supply-chain method across records, because some add customers and suppliers and others do not. | −$632M |
| the whole record | Loans and early payments to suppliers are left out. | They are not a loss. |  |  |
| the whole record | The fall in the company's full-year profit is not used. | It also reflects US tariffs and model changes. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in the sources read.

Serious injuries: 0 / 0 / 0 (low / central / high). No serious injuries reported in the sources read.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Our central figure is about four fifths of the published £1.9 billion, because production was normal about seven weeks sooner than the Cyber Monitoring Centre assumed. Loans and early payments to suppliers are not a loss. The full-year profit fall at the company also reflects US tariffs and model changes.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Cyber Monitoring Centre](https://cybermonitoringcentre.com/2025/10/22/cyber-monitoring-centre-statement-on-the-jaguar-land-rovercyber-incident-october-2025/) | total_economic | GBP 1,900,000,000 (2025) | UK only. Lost profit and fixed costs at the carmaker, suppliers and dealers. A forecast made on 17 October assuming full production in early January 2026. Production was back to normal by mid-November and the figure was not updated. |
| [Jaguar Land Rover, second quarter results](https://media.jlr.com/corporate/news/2025/11/jlr-performance-impacted-challenging-quarter) | response_cleanup | GBP 196,000,000 (2025) | Direct costs booked as exceptional in one quarter. Excludes lost production. |
| [JLR, third quarter fiscal 2026 results](https://www.jlr.com/news/2026/02/jlr-q3-performance-impacted-previously-indicated-challenges) | response_cleanup | GBP 64,000,000 (2025) | Second quarter of incident costs, booked as exceptional items. Adds to the £196 million of the quarter before. |
