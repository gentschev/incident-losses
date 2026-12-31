# Southwest Airlines holiday meltdown

`southwest-meltdown-2022` · software_it · started 2022-12-21 · confidence medium

Winter weather followed by crew-scheduling breakdown cancelled over 16,700 flights.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $1.09B | $1.23B | $1.3B |
| Loss to society | $751M | $858M | $894M |
| Loss to those harmed, lives and injuries priced | $1.09B | $1.23B | $1.3B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Lost revenue: business_interruption | 678.7 | 736.0 | 808.6 | 0.5 | calculated |
| 2 | Added expense: response_cleanup | 411.4 | 489.5 | 489.5 | 1 | calculated |
| 3 | Time lost by passengers: time_loss (beside the loss, not added) | 859.6 | 1,719.1 | 3,439.5 | 1 | assumed |

### 1. Lost revenue

Southwest's own estimate of revenue lost: $410 million in the fourth quarter of 2022 and $325 million in the first quarter of 2023. Fuel and other savings are already netted in the expense line below, so no margin is applied. 2,649 of 16,647 flights, 16 percent, were cancelled on 21 to 23 December, which the company puts down to the storm. Central takes that share off the first figure. Low takes it off both and high off neither. Other airlines could carry only part of the passengers in the holiday week, so we take half as a loss to society.

| | Formula | Gives | Stored, USD of 2022 |
|---|---|---|---|
| low | `(revenue_q4 + revenue_q1) * (1 - (storm_flights / all_flights))` | 618,041,088 | 617,000,000 |
| central | `revenue_q4 * (1 - (storm_flights / all_flights)) + revenue_q1` | 669,757,614 | 669,000,000 |
| high | `revenue_q4 + revenue_q1` | 735,000,000 | 735,000,000 |

To 2025 US dollars: multiply by 1.1001 (US consumer prices).

### 2. Added expense

Southwest's own estimate of added expense, $390 million and then $55 million, net of fuel and profit-sharing savings. It paid passengers' hotels and other travel, extra crew pay and goodwill points. The value of the points is not published. Low takes off the storm's 16 percent.

| | Formula | Gives | Stored, USD of 2022 |
|---|---|---|---|
| low | `(expense_q4 + expense_q1) * (1 - (storm_flights / all_flights))` | 374,188,142 | 374,000,000 |
| central | `expense_q4 + expense_q1` | 445,000,000 | 445,000,000 |
| high | `expense_q4 + expense_q1` | 445,000,000 | 445,000,000 |

To 2025 US dollars: multiply by 1.1001 (US consumer prices).

### 3. Time lost by passengers

More than 2 million passengers (US Department of Transportation) times an assumed 16 waking hours lost each times $43.20 an hour, the department's value for personal travel that competes with flying. Low assumes 8 hours and high 32. Recorded beside the loss.

| | Formula | Gives | Stored, USD of 2020 |
|---|---|---|---|
| low | `passengers * hours_low * value_hour` | 691,200,000 | 691,000,000 |
| central | `passengers * hours * value_hour` | 1,382,400,000 | 1,382,000,000 |
| high | `passengers * hours_high * value_hour` | 2,764,800,000 | 2,765,000,000 |

To 2025 US dollars: multiply by 1.2439 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `revenue_q4` | 410,000,000 | USD | [Southwest annual report 2022](https://www.sec.gov/Archives/edgar/data/92380/000009238023000010/luv-20221231.htm) “the loss of Operating revenue associated with the flight cancellations that is estimated to be approximately $410 million” |
| `revenue_q1` | 325,000,000 | USD | [Southwest first quarter 2023 results](https://investors.southwest.com/news-events/press-releases/detail/160/southwest-airlines-reports-first-quarter-2023-results) “a negative revenue impact of approximately $325 million” |
| `expense_q4` | 390,000,000 | USD | [Southwest annual report 2022](https://www.sec.gov/Archives/edgar/data/92380/000009238023000010/luv-20221231.htm) “a net increase of approximately $390 million in operating expenses” Net of savings on fuel and profit sharing. |
| `expense_q1` | 55,000,000 | USD | [Southwest first quarter 2023 results](https://investors.southwest.com/news-events/press-releases/detail/160/southwest-airlines-reports-first-quarter-2023-results) “negative financial impact of approximately $380 million pre-tax” 380 million less 325 million of revenue. |
| `storm_flights` | 2,649 | flights | [Wikipedia, table of cancellations by day](https://en.wikipedia.org/wiki/2022_Southwest_Airlines_scheduling_crisis) “December 21, 2022 \| 178” 178 on 21 December, 1,026 on 22 December and 1,445 on 23 December. |
| `all_flights` | 16,647 | flights | [Wikipedia, table of cancellations by day](https://en.wikipedia.org/wiki/2022_Southwest_Airlines_scheduling_crisis) Sum of the ten days from 21 to 30 December. Southwest itself says more than 16,700. |
| `passengers` | 2,000,000 | passengers | [US Department of Transportation, consent order, December 2023](https://www.transportation.gov/sites/dot.gov/files/2023-12/Southwest%20Order%202023-12-11.pdf) “cancelled or significantly delayed over 16,900 flights impacting over two million passengers” |
| `value_hour` | 43.2 | USD an hour, 2020 | [US Department of Transportation, benefit cost analysis guidance 2022](https://www.transportation.gov/sites/dot.gov/files/2022-03/Benefit%20Cost%20Analysis%20Guidance%202022%20Update.pdf) “competitive with air travel should be valued at $43.20 per hour for personal travel” |
| `hours` | 16 | hours a passenger | **Our judgement.** Waking hours lost. Our assumption, about one day. Nobody has measured it. |
| `hours_low` | 8 | hours a passenger | **Our judgement.** Low case. Our assumption. |
| `hours_high` | 32 | hours a passenger | **Our judgement.** High case. Our assumption. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Lost revenue | Lost revenue is counted in full, without a margin. | Savings on fuel and other costs are already taken off in the expense line. | Apply the airline margin. | −$442M |
| Lost revenue | Revenue lost on the three storm days is left out. | Southwest told the US Senate that a weather event turned into a crew scheduling event by 24 December. | Leave it in. *Disputed:* A reviewer would say that later cancellations also came partly from the storm. | +$71.8M |
| Lost revenue | Half of the lost revenue is a loss to society. | Other airlines could carry only part of the passengers in the holiday week. |  |  |
| Time lost by passengers | Recorded beside the loss. | Lost time is not a loss of money. | Add it at half the hours. | +$860M |
| the whole record | What passengers paid and Southwest did not repay is left out. | No amount is known. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in sources opened.

Serious injuries: 0 / 0 / 0 (low / central / high). None reported in sources opened.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Weather triggered it. Lost revenue from flights cancelled on the three storm days is left out of the central figure. Passengers' time is recorded beside the loss and rests on an assumed number of hours. Their costs that Southwest did not repay are not known.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Southwest 10-K](https://www.sec.gov/Archives/edgar/data/92380/000009238023000010/luv-20221231.htm) | business_interruption | USD 800,000,000 (2022) | Q4 pretax impact: lost revenue and added expense |
| [US DOT](https://www.transportation.gov/briefing-room/dot-penalizes-southwest-airlines-140-million-2022-holiday-meltdown) | fine_penalty | USD 140,000,000 (2023) | Penalty, excluded |
| [Southwest first quarter 2023 results](https://investors.southwest.com/news-events/press-releases/detail/160/southwest-airlines-reports-first-quarter-2023-results) | business_interruption | USD 380,000,000 (2023) | Before tax; $325 million of revenue and $55 million of expense; adds to the $800 million of the quarter before |
| [Southwest fourth quarter 2022 results, revenue part](https://investors.southwest.com/news-events/press-releases/detail/184/southwest-airlines-reports-fourth-quarter-and-full-year-2022-results) | business_interruption | USD 410,000,000 (2022) | Part of the $800 million |
| [US DOT consent order, refunds and reimbursements](https://www.transportation.gov/sites/dot.gov/files/2023-12/Southwest%20Order%202023-12-11.pdf) | settlement_compensation | USD 600,000,000 (2022) | Paid by Southwest to passengers; overlaps with its revenue and expense effects |
