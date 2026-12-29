# March 1989 geomagnetic storm (Hydro-Quebec)

`geomagnetic-storm-1989` · power_infrastructure · started 1989-03-13 · confidence low

A geomagnetic storm tripped Hydro-Quebec; 6 million without power for about nine hours.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $248M | $468M | $1.15B |
| Loss to society | $248M | $468M | $1.15B |
| Loss to those harmed, lives and injuries priced | $248M | $468M | $1.15B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Damaged equipment: property_damage | 29.0 | 29.0 | 55.3 | 1 | adopted |
| 2 | Customers' losses: output_loss | 219.3 | 438.7 | 1,096.7 | 1 | assumed |

### 1. Damaged equipment

Hydro-Quebec's net cost of C$13.2 million (Natural Resources Canada). High adds an allowance of C$12 million for a large transformer ruined in the United States.

| | Formula | Gives | Stored, CAD of 1989 |
|---|---|---|---|
| low | `hydro_net_cost` | 13,200,000 | 13,200,000 |
| central | `hydro_net_cost` | 13,200,000 | 13,200,000 |
| high | `hydro_net_cost + us_transformers` | 25,200,000 | 25,200,000 |

To 2025 US dollars: divide by 1.184 CAD for a dollar, then multiply by 2.5970 (US consumer prices).

### 2. Customers' losses

Customers' losses. 'Storms from the Sun' (National Academies, 2002) says only hundreds of millions of dollars. Central reads that as two hundred million and low as one hundred million. High is the standard range for an allowance. No measured fall in output was found.

| | Formula | Gives | Stored, CAD of 1989 |
|---|---|---|---|
| low | `customers_floor` | 100,000,000 | 100,000,000 |
| central | `customers_central` | 200,000,000 | 200,000,000 |
| high | `customers_central * range_allowance_high` | 500,000,000 | 500,000,000 |

To 2025 US dollars: divide by 1.184 CAD for a dollar, then multiply by 2.5970 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `hydro_net_cost` | 13,200,000 | CAD | [Natural Resources Canada](https://www.spaceweather.gc.ca/tech/index-en.php) “net cost of about $13.2 million; damaged equipment” |
| `customers_central` | 200,000,000 | CAD | **Our judgement.** Our reading of the phrase 'hundreds of millions of dollars' in Storms from the Sun (National Academies, 2002): two hundred million is the smallest plural. |
| `us_transformers` | 12,000,000 | CAD | **Our judgement.** Allowance. The storm ruined one large transformer at the Salem nuclear plant in New Jersey. A unit of that size costs in the order of US$10 million. |
| `customers_floor` | 100,000,000 | CAD | **Our judgement.** The least that the phrase 'hundreds of millions of dollars' can mean. |

Standard values from `data/cost_model.toml`: `range_allowance_high` = 2.5.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Customers' losses | A reading of one phrase stands for the loss. | No measured fall in output was found. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). none reported

Serious injuries: not known (low / central / high). not sourced

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

A widely cited paper states C$13.2 bn, a thousandfold error. Later $1.2B+ hardening is mitigation.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Natural Resources Canada](https://www.spaceweather.gc.ca/tech/index-en.php) | direct_damage | CAD 13,200,000 (1989) | Hydro-Quebec net cost. |
