# FAA nationwide ground stop after router installation

`faa-ground-stop-2026` · software_it · started 2026-11-13 · confidence medium

A router installation error triggered a nationwide ground stop and about 12,000 cancellations that day.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $416M | $622M | $1.29B |
| Loss to society | $416M | $622M | $1.29B |
| Loss to those harmed, lives and injuries priced | $416M | $622M | $1.29B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Airlines' lost profit: business_interruption | 357.6 | 477.5 | 931.8 | 1 | calculated |
| 2 | Passengers' own spending: other_loss | 58.0 | 145.0 | 362.5 | 1 | adjusted |
| 3 | Passengers' time, shown beside: time_loss (beside the loss, not added) | 1,034.3 | 1,730.2 | 2,938.5 | 1 | adjusted |

### 1. Airlines' lost profit

Airlines' lost profit before tax. Bernstein puts the four largest carriers at $345 million (range $270 million to $430 million); central scales that to all US carriers, because the four fly 70 percent of domestic passenger miles (Bureau of Transportation Statistics). Low and high are Raymond James. All airlines were grounded, so the share is 1.

| | Formula | Gives | Stored, USD of 2026 |
|---|---|---|---|
| low | `raymond_low` | 370,000,000 | 370,000,000 |
| central | `bernstein_four / four_share` | 493,562,232 | 494,000,000 |
| high | `raymond_high` | 964,000,000 | 964,000,000 |

To 2025 US dollars: multiply by 0.9666 (US consumer prices).

### 2. Passengers' own spending

Passengers' own spending on hotels, meals and rides. Anderson Economic Group counts it together with their time. Our split: about 12,000 cancelled flights with 100 passengers each, half of them spending about $250. The last three are assumed. Low and high are the standard range for an allowance.

| | Formula | Gives | Stored, USD of 2026 |
|---|---|---|---|
| low | `spending * range_allowance_low` | 60,000,000 | 60,000,000 |
| central | `spending` | 150,000,000 | 150,000,000 |
| high | `spending * range_allowance_high` | 375,000,000 | 375,000,000 |

To 2025 US dollars: multiply by 0.9666 (US consumer prices).

### 3. Passengers' time, shown beside

Passengers' time and given-up trips: Anderson Economic Group's total of $1,936.5 million less the $150 million of spending above. Shown beside the loss. Low and high are the standard range for an estimate.

| | Formula | Gives | Stored, USD of 2026 |
|---|---|---|---|
| low | `(aeg_total - spending) * range_estimate_low` | 1,071,919,459 | 1,070,000,000 |
| central | `aeg_total - spending` | 1,786,532,432 | 1,790,000,000 |
| high | `(aeg_total - spending) * range_estimate_high` | 3,037,105,134 | 3,040,000,000 |

To 2025 US dollars: multiply by 0.9666 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `raymond_low` | 370,000,000 | USD | [Raymond James via Apex Globe Media](https://apexglobemedia.com/us-tech-outages-november-cost-estimates/) “$370 million to $964 million” |
| `raymond_high` | 964,000,000 | USD | [Raymond James via Apex Globe Media](https://apexglobemedia.com/us-tech-outages-november-cost-estimates/) “$370 million to $964 million” |
| `bernstein_four` | 345,000,000 | USD | [Bernstein, via Apex Globe Media](https://apexglobemedia.com/us-tech-outages-november-cost-estimates/) “a pretax earnings hit of about $345 million” American, Delta, United and Southwest. 80 percent range $270 million to $430 million. |
| `share_spending` | 0.5 | share | **Our judgement.** Assumed. The others were at home or stayed with friends. |
| `spend_each` | 250 | USD | **Our judgement.** Assumed: one hotel night, meals and two rides. |
| `four_share` | 0.699 | share of domestic passenger miles | [Bureau of Transportation Statistics, via DWU Consulting, August 2025 to July 2026](https://dwuconsulting.com/dwu-ai/us-airline-industry-overview#outlook) “flew 69.9% of U.S. domestic revenue passenger miles from August 2025 through July 2026” |
| `cancelled` | 12,000 | flights | Press counts at the time, as in the record (no link kept) No link recorded. Flights cancelled on the day of the ground stop. |
| `per_flight` | 100 | passengers a flight | **Our judgement.** About the average for US airlines, regional aircraft included. |
| `aeg_total` | 1,936,532,432 | USD | [Anderson Economic Group](https://www.andersoneconomicgroup.com/analysis-nationwide-ground-stop-cost-travelers-nearly-2-billion/) “Total $1,936,532,432” Passenger losses, 13 to 16 November: delayed $378 million, rebooked $1,319 million, trip given up $240 million. |
| `spending` | 150,000,000 | USD | `cancelled * per_flight * share_spending * spend_each` Hotels, meals and rides of passengers whose flight was cancelled. |

Standard values from `data/cost_model.toml`: `range_allowance_high` = 2.5, `range_allowance_low` = 0.4, `range_estimate_high` = 1.7, `range_estimate_low` = 0.6.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Airlines' lost profit | The figure for four carriers is scaled to all US carriers. | All airlines were grounded. | Use the four carriers only. | −$144M |
| Passengers' own spending | Only passengers' own spending is counted. Their time is shown beside the loss. | The rules put passengers' time in time_loss. | Count the whole Anderson total. | +$1.73B |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in sources opened.

Serious injuries: 0 / 0 / 0 (low / central / high). None reported in sources opened.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Passengers' time, about $1.7 billion, is shown beside the loss. FAA modernisation funding requests are mitigation or policy spending, not loss.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Anderson Economic Group via DailyFly](https://www.dailyfly.com/2026/12/01/faa-chief-identifies-cause-of-november-nationwide-ground-stop/) | other | USD 1,940,000,000 (2026) | Passenger losses Nov 13-16; excludes airlines |
| [Raymond James via Apex Globe Media](https://apexglobemedia.com/us-tech-outages-november-cost-estimates/) | business_interruption | USD 370,000,000 to 964,000,000 (2026) | Airline pretax impact |
