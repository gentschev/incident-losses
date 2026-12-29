# Windscale reactor fire

`windscale-1957` · energy_nuclear · started 1957-10-08 · confidence low

A graphite fire in a military reactor released iodine-131; milk was destroyed over a wide area.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $156M | $219M | $372M |
| Loss to society | $156M | $219M | $372M |
| Loss to those harmed, lives and injuries priced | $156M | $723M | $3.78B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Clean-up and milk destroyed: response_cleanup | 156.4 | 218.9 | 372.1 | 1 | assumed |

### 1. Clean-up and milk destroyed

In August 1999 the Guardian put the cost of removing the fuel and the damaged core at GBP 50M still to be spent. That is low. Central adds an allowance of GBP 20M for the first clean-up and for milk that was poured away, for which no figure was found. High is the standard range.

| | Formula | Gives | Stored, GBP of 1999 |
|---|---|---|---|
| low | `cleanup_remaining` | 50,000,000 | 50,000,000 |
| central | `cleanup_remaining + first_cleanup` | 70,000,000 | 70,000,000 |
| high | `(cleanup_remaining + first_cleanup) * range_estimate_high` | 119,000,000 | 119,000,000 |

To 2025 US dollars: divide by 0.6181 GBP for a dollar, then multiply by 1.9327 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `cleanup_remaining` | 50,000,000 | GBP | [The Guardian, August 1999](https://www.theguardian.com/uk/1999/aug/26/3) “£50m” What was still to be spent in 1999 on removing fuel and the damaged core. |
| `first_cleanup` | 20,000,000 | GBP | **Our judgement.** Allowance. Covers the first clean-up of the site after the fire and the milk of about 500 square kilometres that was poured away for some weeks. Milk was cheap, so most of it is work on the site. Set below the GBP 50M that later remained to be done. |

Standard values from `data/cost_model.toml`: `range_estimate_high` = 1.7.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Clean-up and milk destroyed | The later cost of removing fuel and core counts as clean-up of the fire. | The core could not be taken apart in the normal way because of the fire. What a normal closure would have cost is not known. | Use the published figure alone. | −$62.5M |

## Lives and injuries

Deaths: 0 / 100 / 240 (low / central / high). no acute deaths; about 100 projected cancer deaths (Guardian 1999); high is not separately sourced beyond later projections

Serious injuries: not known (low / central / high). not sourced

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The CSV also has a 'Sellafield 1955' entry of US$4.4B that looks doubtful and is not used.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [The Guardian](https://www.theguardian.com/uk/1999/aug/26/3) | response_cleanup | GBP 50,000,000 (1999) | Remaining cost to defuel and remove the damaged interior |
| [Sovacool/Wheatley/Sornette nuclear events data set (GitHub mirror)](https://raw.githubusercontent.com/Vatshayan/Nuclear-Power-Plant-Accident-/master/C_id_35_NuclearPowerAccidents2016%20(1).csv) | total_economic | USD 89,900,000 (2013) | CSV cost column in millions of 2013 USD; fatalities column 0. The authors add US$6M per fatality (inference checked on Chernobyl: 259,336 minus 4,056 x 6 = 235,000, the Belarus figure) |
