# Mars Climate Orbiter loss

`mars-climate-orbiter-1999` · software_it · started 1999-09-23 · confidence medium

A metric/imperial mismatch in ground software destroyed the spacecraft.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $242M | $330M | $371M |
| Loss to society | $242M | $330M | $371M |
| Loss to those harmed, lives and injuries priced | $242M | $330M | $371M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Orbiter and half the launch: property_damage | 241.6 | 330.5 | 371.1 | 1 | calculated |

### 1. Orbiter and half the launch

Orbiter $125 million (NASA) plus half of the $91.7 million launch cost of the two-craft project. High adds half of the $42.8 million for operations, part of which was still unspent. The lander, lost later for another reason, is left out.

| | Formula | Gives | Stored, USD of 1999 |
|---|---|---|---|
| low | `orbiter_cost` | 125,000,000 | 125,000,000 |
| central | `orbiter_cost + launch_cost * orbiter_share` | 170,850,000 | 171,000,000 |
| high | `orbiter_cost + launch_cost * orbiter_share + operations_cost * orbiter_share` | 192,250,000 | 192,000,000 |

To 2025 US dollars: multiply by 1.9327 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `orbiter_cost` | 125,000,000 | USD | NASA, as in the basis (no link kept) No link recorded. |
| `launch_cost` | 91,700,000 | USD | [NASA figures, via Mars Probes Wiki](https://nasa-mars.fandom.com/wiki/Mars_Climate_Orbiter) “$193.1 million for spacecraft development, $91.7 million for launching it, and $42.8 million for mission operations” |
| `operations_cost` | 42,800,000 | USD | [NASA figures, via Mars Probes Wiki](https://nasa-mars.fandom.com/wiki/Mars_Climate_Orbiter) “$193.1 million for spacecraft development, $91.7 million for launching it, and $42.8 million for mission operations” |
| `orbiter_share` | 0.5 | share | **Our judgement.** The orbiter was one of two craft in the project. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Orbiter and half the launch | The lander is left out. | It was lost later for another reason. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in sources opened.

Serious injuries: 0 / 0 / 0 (low / central / high). None reported in sources opened.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Guinness World Records](https://guinnessworldrecords.com/world-records/101255-most-expensive-metric-imperial-conversion-error) | other | USD 327,600,000 (1999) | Cost of the orbiter and lander project, so overstates the orbiter |
| [NASA figures, via Mars Probes Wiki](https://nasa-mars.fandom.com/wiki/Mars_Climate_Orbiter) | other | USD 327,600,000 (1999) | Both craft of the project, orbiter and lander. Used only for the launch share of the orbiter. |
