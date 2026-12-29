# Derna dam collapses during Storm Daniel

`derna-dams-2023` · natural · started 2023-09-11 · confidence low

Two poorly maintained dams failed during extreme rain, sweeping away central Derna.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $195M | $326M | $1.74B |
| Loss to society | $195M | $326M | $1.74B |
| Loss to those harmed, lives and injuries priced | $8.53B | $30.1B | $200B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Damage in Derna: property_damage | 195.5 | 326.5 | 1,743.4 | 1 | adopted |

### 1. Damage in Derna

Damage and lost output in the municipality of Derna, $309M (World Bank, European Union and United Nations, January 2024). It includes about $68M for the two dams. The rule compares with the same storm and dams that held. Part of this amount would have happened anyway, and no source separates it, so low is the standard range for an estimate. High is the whole storm.

| | Formula | Gives | Stored, USD of 2023 |
|---|---|---|---|
| low | `derna_municipality*range_estimate_low` | 185,400,000 | 185,000,000 |
| central | `derna_municipality` | 309,000,000 | 309,000,000 |
| high | `storm_total` | 1,650,000,000 | 1,650,000,000 |

To 2025 US dollars: multiply by 1.0566 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `storm_total` | 1,650,000,000 | USD | [World Bank, January 2024](https://www.worldbank.org/en/news/press-release/2024/01/24/joint-world-bank-eu-un-report-assesses-damages-caused-by-catastrophic-flooding-in-libya) “The $1.65 billion total of damages and losses” Damage of $1.03 billion and losses of $0.62 billion for the whole storm. |
| `derna_municipality` | 309,000,000 | USD | [World Bank, European Union and United Nations, Libya Rapid Damage and Needs Assessment, January 2024](https://documents1.worldbank.org/curated/en/099353101242428521/pdf/IDU153d4e1711e33e145321b8881cf996ea3acf7.pdf) “Derna suffered the most, with damages and losses of US$ 309 million” Damage and lost output, the dams included. 19 percent of the total for the storm. |
| `dams_themselves` | 67,500,000 | USD | [World Bank, European Union and United Nations, Libya Rapid Damage and Needs Assessment, January 2024](https://documents1.worldbank.org/curated/en/099353101242428521/pdf/IDU153d4e1711e33e145321b8881cf996ea3acf7.pdf) “Derna 67,500,000” Damage to water works in Derna: the two dams, put at $55 to $60 million and $9 to $11 million. Used only for the alternative. |

Standard values from `data/cost_model.toml`: `range_estimate_low` = 0.6.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Damage in Derna | Use damage and losses in the municipality for the central value | It is closest to the area below the dams. Part of it would have happened with dams that held, and no source separates it. | Count the two dams alone | −$255M |
| Damage in Derna | Keep lost output in the same row | The assessment gives one figure for the municipality. For the whole storm, losses are 38 percent of the total. | Take the lost output out and count it as stopped business | not worked out |

## Lives and injuries

Deaths: 4000 / 5900 / 14000 (low / central / high). 4,000+ confirmed reported, 10,000+ unaccounted; central is judgement

Serious injuries: not known (low / central / high). not sourced

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Cannot separate dam failure from storm cleanly.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [World Bank press release](https://www.worldbank.org/en/news/press-release/2024/01/24/joint-world-bank-eu-un-report-assesses-damages-caused-by-catastrophic-flooding-in-libya) | total_economic | USD 1,650,000,000 (2023) | Whole Storm Daniel damage (1.03B) and losses (0.62B), not dam failure alone |
