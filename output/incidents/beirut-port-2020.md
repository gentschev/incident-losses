# Beirut port ammonium nitrate explosion

`beirut-port-2020` · industrial · started 2020-08-04 · confidence high

Ammonium nitrate left in a port warehouse for years exploded, devastating central Beirut.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $8.33B | $9.21B | $10.1B |
| Loss to society | $8.33B | $9.21B | $10.1B |
| Loss to those harmed, lives and injuries priced | $8.92B | $10.7B | $16.2B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Damage to buildings and equipment: property_damage | 4,726.9 | 5,224.5 | 5,722.1 | 1 | adopted |
| 2 | Lost output and extra running costs: output_loss | 3,607.4 | 3,980.6 | 4,353.8 | 1 | adopted |

### 1. Damage to buildings and equipment

World Bank, European Union and United Nations rapid assessment (August 2020): damage to buildings and equipment of $3.8B to $4.6B.

| | Formula | Gives | Stored, USD of 2020 |
|---|---|---|---|
| low | `damage_low` | 3,800,000,000 | 3,800,000,000 |
| central | `mean(damage_low,damage_high)` | 4,200,000,000 | 4,200,000,000 |
| high | `damage_high` | 4,600,000,000 | 4,600,000,000 |

To 2025 US dollars: multiply by 1.2439 (US consumer prices).

### 2. Lost output and extra running costs

Same assessment: losses in economic flows of $2.9B to $3.5B, including lost output and extra operating costs. Share 1: a national shortfall.

| | Formula | Gives | Stored, USD of 2020 |
|---|---|---|---|
| low | `flows_low` | 2,900,000,000 | 2,900,000,000 |
| central | `mean(flows_low,flows_high)` | 3,200,000,000 | 3,200,000,000 |
| high | `flows_high` | 3,500,000,000 | 3,500,000,000 |

To 2025 US dollars: multiply by 1.2439 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `damage_low` | 3,800,000,000 | USD | [World Bank, European Union and United Nations, Beirut Rapid Damage and Needs Assessment, August 2020](https://documents1.worldbank.org/curated/en/650091598854062180/pdf/Beirut-Rapid-Damage-and-Needs-Assessment.pdf) “US$ 3.8-4.6 billion” |
| `damage_high` | 4,600,000,000 | USD | [World Bank, European Union and United Nations, Beirut Rapid Damage and Needs Assessment, August 2020](https://documents1.worldbank.org/curated/en/650091598854062180/pdf/Beirut-Rapid-Damage-and-Needs-Assessment.pdf) “US$ 3.8-4.6 billion” |
| `flows_low` | 2,900,000,000 | USD | [World Bank, European Union and United Nations, Beirut Rapid Damage and Needs Assessment, August 2020](https://documents1.worldbank.org/curated/en/650091598854062180/pdf/Beirut-Rapid-Damage-and-Needs-Assessment.pdf) “US$ 2.9-3.5 billion” Losses in economic flows. |
| `flows_high` | 3,500,000,000 | USD | [World Bank, European Union and United Nations, Beirut Rapid Damage and Needs Assessment, August 2020](https://documents1.worldbank.org/curated/en/650091598854062180/pdf/Beirut-Rapid-Damage-and-Needs-Assessment.pdf) “US$ 2.9-3.5 billion” Losses in economic flows. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Damage to buildings and equipment | Use the middle of the published range | The assessment gives a range and no central value. | Use the top of the range | +$498M |
| Damage to buildings and equipment | Deduct nothing for age | No reason on record. The assessment values damage at the cost of replacement, so the value just before the blast was lower. | Take off a share for the age of the buildings | not worked out |
| Lost output and extra running costs | Count the whole of the lost flows as a loss to society | The basis calls it a national shortfall. | Take off sales that moved to other firms in Lebanon | not worked out |
| the whole record | Rest the record on one rapid assessment made in the month of the explosion | No reason on record. No later full assessment is in the record. | Add repair costs reported later | not worked out |

## Lives and injuries

Deaths: 200 / 218 / 220 (low / central / high). more than 200

Serious injuries: 1000 / 1056 / 2000 (low / central / high). 1,056 people were admitted to 42 hospitals within 54 hours (The Lancet, 2021). More than 6,000 were hurt in all. High allows for later admissions and hospitals not covered.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [World Bank Rapid Damage and Needs Assessment](https://documents1.worldbank.org/curated/en/650091598854062180/pdf/Beirut-Rapid-Damage-and-Needs-Assessment.pdf) | total_economic | USD 6,700,000,000 to 8,100,000,000 (2020) | Physical damage 3.8-4.6B plus economic losses 2.9-3.5B |
