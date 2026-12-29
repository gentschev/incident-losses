# Prestige tanker oil spill

`prestige-2002` · environmental · started 2002-11-13 · confidence medium

A damaged tanker sank after being towed offshore, fouling the Spanish and French coasts.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $2.39B | $4.54B | $4.54B |
| Loss to society | $2.33B | $4.44B | $4.44B |
| Loss to those harmed, lives and injuries priced | $2.39B | $4.54B | $4.54B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Clean-up and oil recovery: response_cleanup | 1,106.6 | 1,106.6 | 1,106.6 | 1 | adopted |
| 2 | Closed fisheries: business_interruption | 989.8 | 1,350.1 | 1,350.1 | 1 | adopted |
| 3 | Fewer visitors: business_interruption | 120.8 | 199.9 | 199.9 | 0.5 | adopted |
| 4 | Harm to nature and recreation: environmental_damage | 172.2 | 1,880.7 | 1,880.7 | 1 | adopted |

### 1. Clean-up and oil recovery

Clean-up and recovery of oil from the wreck (Loureiro and co-authors; Garza and co-authors).

| | Formula | Gives | Stored, EUR of 2003 |
|---|---|---|---|
| low | `cleanup` | 559,000,000 | 559,000,000 |
| central | `cleanup` | 559,000,000 | 559,000,000 |
| high | `cleanup` | 559,000,000 | 559,000,000 |

To 2025 US dollars: divide by 0.884 EUR for a dollar, then multiply by 1.7501 (US consumer prices).

### 2. Closed fisheries

Fisheries and shellfish: 682M euros (same study). Low is a judgement for catches made up later. Share 1: grounds were closed and stocks were harmed.

| | Formula | Gives | Stored, EUR of 2003 |
|---|---|---|---|
| low | `fisheries_low` | 500,000,000 | 500,000,000 |
| central | `fisheries` | 682,100,000 | 682,000,000 |
| high | `fisheries` | 682,100,000 | 682,000,000 |

To 2025 US dollars: divide by 0.884 EUR for a dollar, then multiply by 1.7501 (US consumer prices).

### 3. Fewer visitors

Tourism: 101M euros (same study). Low takes 60 percent in case it is spending. Share 0.5: visitors went elsewhere.

| | Formula | Gives | Stored, EUR of 2003 |
|---|---|---|---|
| low | `tourism * tourism_value_added` | 60,600,000 | 61,000,000 |
| central | `tourism` | 101,000,000 | 101,000,000 |
| high | `tourism` | 101,000,000 | 101,000,000 |

To 2025 US dollars: divide by 0.884 EUR for a dollar, then multiply by 1.7501 (US consumer prices).

### 4. Harm to nature and recreation

Biodiversity 863M and recreation 87M euros (same study), both without a market price. Low is recreation alone. No settlement for natural resources exists to compare it with.

| | Formula | Gives | Stored, EUR of 2003 |
|---|---|---|---|
| low | `recreation` | 86,900,000 | 87,000,000 |
| central | `biodiversity + recreation` | 950,200,000 | 950,000,000 |
| high | `biodiversity + recreation` | 950,200,000 | 950,000,000 |

To 2025 US dollars: divide by 0.884 EUR for a dollar, then multiply by 1.7501 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `cleanup` | 559,000,000 | EUR | [Garza and co-authors, Disasters, table 7](https://aprada.webs.uvigo.es/pdfs/Disasters_2008_Prestige.pdf) “Cleaning and restoration \| 559 \| 24.4” Includes oil taken from the wreck. |
| `fisheries_low` | 500,000,000 | EUR | **Our judgement.** Allows for catches made up later. The size is ours. |
| `fisheries` | 682,100,000 | EUR | [Garza and co-authors, Disasters, table 7](https://aprada.webs.uvigo.es/pdfs/Disasters_2008_Prestige.pdf) “Fisheries and related sectors \| 682.1 \| 29,8” |
| `tourism` | 101,000,000 | EUR | [Garza and co-authors, Disasters, table 7](https://aprada.webs.uvigo.es/pdfs/Disasters_2008_Prestige.pdf) “Tourism \| 101.0 \| 4.4” |
| `biodiversity` | 863,300,000 | EUR | [Garza and co-authors, Disasters, table 7](https://aprada.webs.uvigo.es/pdfs/Disasters_2008_Prestige.pdf) “Biodiversity \| 863.3 \| 37.7” No market price. |
| `recreation` | 86,900,000 | EUR | [Garza and co-authors, Disasters, table 7](https://aprada.webs.uvigo.es/pdfs/Disasters_2008_Prestige.pdf) “Recreation \| 86.9 \| 3.8” No market price. |
| `households_value` | 574,000,000 | EUR | [Loureiro and co-authors, Environmental and Resource Economics, 2009](https://link.springer.com/article/10.1007/s10640-009-9300-x) “the Spanish society places a value of the environmental losses caused by the Prestige oil spill around 574 € million” What households would pay to avoid such a spill. |

Standard values from `data/cost_model.toml`: `tourism_value_added` = 0.6.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Harm to nature and recreation | A value without a market price is counted at the central value. | No settlement for natural resources exists to compare it with. | Use what Spanish households said they would pay. | −$744M |
| Fewer visitors | The published amount is taken as value added. | No reason on record. The low value treats it as spending. | Treat it as spending. | −$80M |
| Fewer visitors | Half is a loss to society. | Visitors went elsewhere. |  |  |
| Closed fisheries | All of it is a loss to society. | Grounds were closed and stocks were harmed. |  |  |
| the whole record | Losses outside Galicia are not included. | The study covers Galicia only. The record does not say this. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). none

Serious injuries: not known (low / central / high). not sourced

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Loureiro et al / Garza et al, Disasters](https://aprada.webs.uvigo.es/pdfs/Disasters_2008_Prestige.pdf) | total_economic | EUR 2,344,900,000 (2003) | Includes 863M non-market biodiversity loss; marketed losses 1,342M |
