# Kyshtym (Mayak) waste tank explosion

`kyshtym-1957` · energy_nuclear · started 1957-09-29 · confidence low

Cooling failure led to a chemical explosion in a high-level waste tank; about 10,700 people were evacuated.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $925M | $1.54B | $2.39B |
| Loss to society | $925M | $1.54B | $2.39B |
| Loss to those harmed, lives and injuries priced | $1.03B | $2.06B | $5.23B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | All losses, one published figure: other_loss | 924.8 | 1,540.9 | 2,395.0 | 1 | adjusted |

### 1. All losses, one published figure

Data set of Wheatley, Sovacool and Sornette: $1,733M, less 103 deaths at $6M each, is $1,115M. How the rest was built up is not shown. High is the published total with the deaths. Low is the standard range for a published estimate.

| | Formula | Gives | Stored, USD of 2013 |
|---|---|---|---|
| low | `(published_total - deaths * price_of_a_life) * range_estimate_low` | 669,240,000 | 669,200,000 |
| central | `published_total - deaths * price_of_a_life` | 1,115,400,000 | 1,115,000,000 |
| high | `published_total` | 1,733,400,000 | 1,733,000,000 |

To 2025 US dollars: multiply by 1.3820 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `published_total` | 1,733,400,000 | USD | [Wheatley, Sovacool and Sornette, data set of nuclear events](https://raw.githubusercontent.com/Vatshayan/Nuclear-Power-Plant-Accident-/master/C_id_35_NuclearPowerAccidents2016%20(1).csv) “"Kyshtym, Chelyabinsk, Soviet Union",1733.4” How it was built is not shown. |
| `deaths` | 103 | people | [Wheatley, Sovacool and Sornette, data set of nuclear events](https://raw.githubusercontent.com/Vatshayan/Nuclear-Power-Plant-Accident-/master/C_id_35_NuclearPowerAccidents2016%20(1).csv) Column for deaths in the same table. |
| `price_of_a_life` | 6,000,000 | USD | [Wheatley, Sovacool and Sornette, data set of nuclear events](https://raw.githubusercontent.com/Vatshayan/Nuclear-Power-Plant-Accident-/master/C_id_35_NuclearPowerAccidents2016%20(1).csv) The authors add this per death. We inferred it from the Chernobyl row of the table: 259,336 less 4,056 deaths at 6 is 235,000, the Belarus figure. |

Standard values from `data/cost_model.toml`: `range_estimate_low` = 0.6.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| All losses, one published figure | A figure without a build-up is used. | It is the only value in money. Soviet accounts are not available. |  |  |
| All losses, one published figure | The price put on deaths is taken out. | Lives are priced apart in this data set. | Keep the published total. | +$854M |

## Lives and injuries

Deaths: 50 / 103 / 200 (low / central / high). Wheatley lists 103; other projections 49-55 cancer deaths among river residents and 'at least 200'

Serious injuries: not known (low / central / high). not sourced

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Only one source gives a value in money, and it does not show how it was built. Soviet accounts are not available. The central value is near $1.5B, but the low value is below $1B.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Sovacool/Wheatley/Sornette nuclear events data set (GitHub mirror)](https://raw.githubusercontent.com/Vatshayan/Nuclear-Power-Plant-Accident-/master/C_id_35_NuclearPowerAccidents2016%20(1).csv) | total_economic | USD 1,733,400,000 (2013) | CSV cost column in millions of 2013 USD; fatalities column 103. The authors add US$6M per fatality (inference checked on Chernobyl: 259,336 minus 4,056 x 6 = 235,000, the Belarus figure) |
