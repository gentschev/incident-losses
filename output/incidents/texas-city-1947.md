# Texas City ammonium nitrate explosions

`texas-city-1947` · industrial · started 1947-04-16 · confidence low

A ship loaded with ammonium nitrate fertiliser exploded, setting off fires and a second ship.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $966M | $1.44B | $1.44B |
| Loss to society | $966M | $1.44B | $1.44B |
| Loss to those harmed, lives and injuries priced | $2.24B | $5.06B | $15.2B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Damage to property: property_damage | 966.2 | 1,442.1 | 1,442.1 | 1 | adopted |
| 2 | Lost output of plant, port and refineries: business_interruption | not measured | not measured | not measured | 0.5 |  |

### 1. Damage to property

Estimate of the time of $100M for property. IChemE gives $1.2B at 2021 prices, which agrees with it. Low is the $67M of the Texas State Historical Association. The US Bureau of Mines wrote in 1948 only that property damage and business loss would exceed $58.8M. The $500M given for 1.5M barrels of burned oil products is not used: it would be more than $300 a barrel.

| | Formula | Gives | Stored, USD of 1947 |
|---|---|---|---|
| low | `property_low` | 67,000,000 | 67,000,000 |
| central | `property_estimate` | 100,000,000 | 100,000,000 |
| high | `property_estimate` | 100,000,000 | 100,000,000 |

To 2025 US dollars: multiply by 14.4207 (US consumer prices).

### 2. Lost output of plant, port and refineries

Lost output of the Monsanto plant, the port and the refineries, which were out for months. No figure was found.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `property_estimate` | 100,000,000 | USD | [International Association of Fire Fighters Local 1259, history of the disaster](https://local1259iaff.org/disaster.html) “$100,000,000” Estimate of the time. |
| `property_low` | 67,000,000 | USD | [Texas State Historical Association, Handbook of Texas](https://www.tshaonline.org/handbook/entries/texas-city-disaster) “loss of property totaled about $67 million” |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Lost output of plant, port and refineries | Leave blank the lost output | The Monsanto plant, the port and the refineries were out for months. No figure was found. |  |  |
| Damage to property | Use the round estimate of $100 million made at the time | IChemE gives $1.2 billion at 2021 prices, which agrees with it. | Use the figure of the Texas State Historical Association | −$476M |
| Damage to property | Leave out $500 million of burned oil products | It is given for 1.5 million barrels, so more than $300 a barrel in 1947. It cannot be right. | Add it | not worked out |

## Lives and injuries

Deaths: 468 / 576 / 600 (low / central / high). 405 identified plus 63 unidentified, about 100 missing; IChemE says about 600

Serious injuries: 1784 / 1784 / 3500 (low / central / high). 1,784 people were admitted to 21 hospitals (University of Texas Medical Branch). High is the count of injured of all severities, 3,500 or more.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

A further US$500M petroleum products figure circulates and is not used.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [IAFF Local 1259 history](https://local1259iaff.org/disaster.html) | direct_damage | USD 100,000,000 (1947) | Property |
| [IChemE Loss Prevention Bulletin 284](https://www.icheme.org/media/18191/lpb284_pg11.pdf) | direct_damage | USD 1,200,000,000 (2021) | Property at 2021 prices |
