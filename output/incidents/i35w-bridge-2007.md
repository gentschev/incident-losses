# I-35W Mississippi bridge collapse

`i35w-bridge-2007` · power_infrastructure · started 2007-08-01 · confidence high

Undersized gusset plates failed under load.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $190M | $259M | $516M |
| Loss to society | $190M | $259M | $516M |
| Loss to those harmed, lives and injuries priced | $217M | $324M | $700M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Old bridge at value for age: property_damage | 135.7 | 169.2 | 363.3 | 1 | calculated |
| 2 | Lost output in Minnesota: output_loss | 53.8 | 89.7 | 152.5 | 1 | adopted |
| 3 | Drivers' longer trips, shown beside: time_loss (beside the loss, not added) | 44.0 | 77.3 | 248.2 | 1 | calculated |
| 4 | River search, clean-up and investigation: response_cleanup | not measured | not measured | not measured | not known |  |

### 1. Old bridge at value for age

The new bridge cost $234 million. The old one was 40 years old; on a 75-year life (assumed) 35 years were left, or 47 percent, $109 million. Low also takes off for size: the new bridge has ten lanes, the old one had eight. High takes nothing off.

| | Formula | Gives | Stored, USD of 2007 |
|---|---|---|---|
| low | `old_bridge * lanes_old / lanes_new` | 87,360,000 | 87,400,000 |
| central | `old_bridge` | 109,200,000 | 109,000,000 |
| high | `new_bridge_cost` | 234,000,000 | 234,000,000 |

To 2025 US dollars: multiply by 1.5527 (US consumer prices).

### 2. Lost output in Minnesota

Net loss of output in Minnesota: $17 million in 2007 and $43 million in 2008 (state transport and employment departments). Low and high are the standard range for an estimate.

| | Formula | Gives | Stored, USD of 2008 |
|---|---|---|---|
| low | `(output_2007 + output_2008) * range_estimate_low` | 36,000,000 | 36,000,000 |
| central | `output_2007 + output_2008` | 60,000,000 | 60,000,000 |
| high | `(output_2007 + output_2008) * range_estimate_high` | 102,000,000 | 102,000,000 |

To 2025 US dollars: multiply by 1.4953 (US consumer prices).

### 3. Drivers' longer trips, shown beside

Drivers' longer trips over the 414 days until the new bridge opened. Xie and Levinson give $71,000 to $220,000 a day; central is the middle of that range (geometric mean). High is the $400,000 a day of the state transport department. Shown beside the loss.

| | Formula | Gives | Stored, USD of 2008 |
|---|---|---|---|
| low | `daily_cost_low * days_closed` | 29,394,000 | 29,400,000 |
| central | `geomean(daily_cost_low, daily_cost_top) * days_closed` | 51,741,719 | 51,700,000 |
| high | `daily_cost_high * days_closed` | 165,600,000 | 166,000,000 |

To 2025 US dollars: multiply by 1.4953 (US consumer prices).

### 4. River search, clean-up and investigation

River search, clearing the wreck and the federal investigation. No total was found.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `new_bridge_cost` | 234,000,000 | USD | [MnDOT](https://www.dot.state.mn.us/designbuild/i35wbridge/index.html) “Project Number: 2783-120 E.R. MN 07(300) I-35W Bridge website #### Cost - $234 million #### Background - On Aug. 1, 2007,” |
| `design_life` | 75 | years | **Our judgement.** Assumed. |
| `age_years` | 40 | years | [Wikipedia, I-35W Mississippi River bridge](https://en.wikipedia.org/wiki/I-35W_Mississippi_River_bridge) “OpenedNovember 1967CollapsedAugust 1, 2007” Opened in November 1967, fell on 1 August 2007. |
| `output_2007` | 17,000,000 | USD | [Minnesota transport and employment departments, in MnDOT/DEED study (book chapter)](https://doi.org/10.1016/b978-0-12-816240-8.02003-6) “about $17 million in 2007 and $43 million in 2008” |
| `output_2008` | 43,000,000 | USD | [Minnesota transport and employment departments, in MnDOT/DEED study (book chapter)](https://doi.org/10.1016/b978-0-12-816240-8.02003-6) “about $17 million in 2007 and $43 million in 2008” |
| `daily_cost_low` | 71,000 | USD a day | [Xie and Levinson, Transportation Planning and Technology, 2011](https://doi.org/10.1080/03081060.2011.602850) “an economic loss of US$71,000 to US$220,000 a day” |
| `daily_cost_high` | 400,000 | USD a day | [MnDOT/DEED study (book chapter), road-user cost](https://doi.org/10.1016/b978-0-12-816240-8.02003-6) “road-user cost $400,000 a day” |
| `lanes_old` | 8 | lanes | [Wikipedia, I-35W Mississippi River bridge](https://en.wikipedia.org/wiki/I-35W_Mississippi_River_bridge) “was an eight-lane steel truss arch bridge” |
| `lanes_new` | 10 | lanes | [Wikipedia, I-35W Saint Anthony Falls Bridge](https://en.wikipedia.org/wiki/I-35W_Saint_Anthony_Falls_Bridge) “The ten-lane bridge replaced the I-35W Mississippi River bridge” |
| `days_closed` | 414 | days | [Wikipedia, I-35W Saint Anthony Falls Bridge](https://en.wikipedia.org/wiki/I-35W_Saint_Anthony_Falls_Bridge) “The bridge opened September 18, 2008” Our count, from 1 August 2007 to 18 September 2008. |
| `daily_cost_top` | 220,000 | USD a day | [Xie and Levinson, Transportation Planning and Technology, 2011](https://doi.org/10.1080/03081060.2011.602850) “an economic loss of US$71,000 to US$220,000 a day” |
| `old_bridge` | 109,200,000 | USD | `new_bridge_cost * (design_life - age_years) / design_life` New bridge cost times the share of life left in the old bridge. |

Standard values from `data/cost_model.toml`: `range_estimate_high` = 1.7, `range_estimate_low` = 0.6.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Old bridge at value for age | The new bridge cost is cut to the years left in the old one. | The rules value property just before the loss. The 75-year life is assumed. | Count the whole new bridge. | +$194M |

## Lives and injuries

Deaths: 13 / 13 / 13 (low / central / high). Wikipedia list

Serious injuries: not known (low / central / high). 145 people were injured (National Transportation Safety Board). The number in hospital was not found.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Some replacement features are upgrades.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [MnDOT](https://www.dot.state.mn.us/designbuild/i35wbridge/index.html) | direct_damage | USD 234,000,000 (2007) | Replacement contract. |
| [MnDOT/DEED study (book chapter)](https://doi.org/10.1016/b978-0-12-816240-8.02003-6) | gdp_output | USD 60,000,000 (2008) | Net state output loss; road-user cost $400,000 a day. |
