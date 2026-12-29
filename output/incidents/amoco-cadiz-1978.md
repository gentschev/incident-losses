# Amoco Cadiz oil spill

`amoco-cadiz-1978` · environmental · started 1978-03-16 · confidence medium

A supertanker broke up off Brittany after steering failure.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $1.01B | $1.16B | $1.65B |
| Loss to society | $892M | $1.03B | $1.42B |
| Loss to those harmed, lives and injuries priced | $1.01B | $1.16B | $1.65B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Clean-up: response_cleanup | 486.6 | 511.2 | 661.4 | 1 | adopted |
| 2 | Tanker and cargo: property_damage | 178.2 | 199.0 | 218.7 | 1 | adopted |
| 3 | Oysters, fish and other sea products: business_interruption | 153.1 | 153.1 | 153.1 | 1 | adopted |
| 4 | Lost income of tourist firms in Brittany: business_interruption | 120.3 | 126.9 | 227.5 | 0 | adopted |
| 5 | Spoiled beaches: environmental_damage | 58.0 | 147.6 | 374.0 | 1 | adjusted |
| 6 | Research and legal costs: legal_admin | 16.4 | 17.5 | 17.5 | 1 | adopted |

### 1. Clean-up

US National Oceanic and Atmospheric Administration study (1983): clean-up of 445M to 490M francs. Central is the middle. High is the $134M of Bonnieux and Rainelli, which includes what towns spent.

| | Formula | Gives | Stored, FRF of 1978 |
|---|---|---|---|
| low | `cleanup_low` | 445,000,000 | 445,000,000 |
| central | `mean(cleanup_low, cleanup_top)` | 467,500,000 | 467,500,000 |
| high | `cleanup_other_usd * fx("FRF", 1978)` | 604,755,400 | 604,800,000 |

To 2025 US dollars: divide by 4.513 FRF for a dollar, then multiply by 4.9353 (US consumer prices).

### 2. Tanker and cargo

US National Oceanic and Atmospheric Administration study (1983): tanker 63M to 100M francs at its market value before the wreck, and cargo about 100M. Central takes the middle for the tanker.

| | Formula | Gives | Stored, FRF of 1978 |
|---|---|---|---|
| low | `tanker_low + cargo` | 163,000,000 | 163,000,000 |
| central | `mean(tanker_low, tanker_high) + cargo` | 181,500,000 | 182,000,000 |
| high | `tanker_high + cargo` | 200,000,000 | 200,000,000 |

To 2025 US dollars: divide by 4.513 FRF for a dollar, then multiply by 4.9353 (US consumer prices).

### 3. Oysters, fish and other sea products

US National Oceanic and Atmospheric Administration study (1983): oysters, fish and other sea products, 140M francs of net loss. Share 1: beds and stocks were destroyed.

| | Formula | Gives | Stored, FRF of 1978 |
|---|---|---|---|
| low | `sea_products` | 140,000,000 | 140,000,000 |
| central | `sea_products` | 140,000,000 | 140,000,000 |
| high | `sea_products` | 140,000,000 | 140,000,000 |

To 2025 US dollars: divide by 4.513 FRF for a dollar, then multiply by 4.9353 (US consumer prices).

### 4. Lost income of tourist firms in Brittany

US National Oceanic and Atmospheric Administration study (1983): tourist firms in Brittany lost 116M francs of income, or 110M if firms owned from outside are left out, which is low. High is 208M of lost value added (Bonnieux and Rainelli). Share 0: the study finds that visitors went elsewhere and that the net loss to the world was zero.

| | Formula | Gives | Stored, FRF of 1978 |
|---|---|---|---|
| low | `tourist_firms_owned_locally` | 110,000,000 | 110,000,000 |
| central | `tourist_firms` | 116,000,000 | 116,000,000 |
| high | `tourism_value_lost` | 208,000,000 | 208,000,000 |

To 2025 US dollars: divide by 4.513 FRF for a dollar, then multiply by 4.9353 (US consumer prices).

### 5. Spoiled beaches

US National Oceanic and Atmospheric Administration study (1983): loss of enjoyment of beaches by visitors and residents, 53M to 342M francs, by two methods. Central is the geometric mean.

| | Formula | Gives | Stored, FRF of 1978 |
|---|---|---|---|
| low | `beaches_low` | 53,000,000 | 53,000,000 |
| central | `geomean(beaches_low, beaches_high)` | 134,632,834 | 135,000,000 |
| high | `beaches_high` | 342,000,000 | 342,000,000 |

To 2025 US dollars: divide by 4.513 FRF for a dollar, then multiply by 4.9353 (US consumer prices).

### 6. Research and legal costs

US National Oceanic and Atmospheric Administration study (1983): research and legal costs of 15M to 16M francs.

| | Formula | Gives | Stored, FRF of 1978 |
|---|---|---|---|
| low | `research_low` | 15,000,000 | 15,000,000 |
| central | `research` | 16,000,000 | 16,000,000 |
| high | `research` | 16,000,000 | 16,000,000 |

To 2025 US dollars: divide by 4.513 FRF for a dollar, then multiply by 4.9353 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `cleanup_low` | 445,000,000 | FRF | [US National Oceanic and Atmospheric Administration, Assessing the Social Costs of Oil Spills, 1983](https://ia800507.us.archive.org/6/items/assessingsocialc00unit/assessingsocialc00unit.pdf) “World costs then would be 445-490 million 1978 francs.” |
| `cleanup_top` | 490,000,000 | FRF | [US National Oceanic and Atmospheric Administration, Assessing the Social Costs of Oil Spills, 1983](https://ia800507.us.archive.org/6/items/assessingsocialc00unit/assessingsocialc00unit.pdf) “World costs then would be 445-490 million 1978 francs.” |
| `cleanup_other_usd` | 134,000,000 | USD | [Bonnieux and Rainelli, FEEM, 1994](https://feem-media.s3.eu-central-1.amazonaws.com/wp-content/uploads/NDL1994-18.pdf) “we have a total of 134 million 1978 US dollars” Includes what towns spent. |
| `tanker_low` | 63,000,000 | FRF | [US National Oceanic and Atmospheric Administration, Assessing the Social Costs of Oil Spills, 1983](https://ia800507.us.archive.org/6/items/assessingsocialc00unit/assessingsocialc00unit.pdf) “63 million francs for the Amoco Cadiz” Hull insurance. |
| `tanker_high` | 100,000,000 | FRF | [US National Oceanic and Atmospheric Administration, Assessing the Social Costs of Oil Spills, 1983](https://ia800507.us.archive.org/6/items/assessingsocialc00unit/assessingsocialc00unit.pdf) “the value was considered to be 100 million francs” From the office that handled the insurance. |
| `cargo` | 100,000,000 | FRF | [US National Oceanic and Atmospheric Administration, Assessing the Social Costs of Oil Spills, 1983](https://ia800507.us.archive.org/6/items/assessingsocialc00unit/assessingsocialc00unit.pdf) “the value of the entire cargo, i.e., about 100 million 1978 francs, was treated as a loss” |
| `sea_products` | 140,000,000 | FRF | [US National Oceanic and Atmospheric Administration, Assessing the Social Costs of Oil Spills, 1983](https://ia800507.us.archive.org/6/items/assessingsocialc00unit/assessingsocialc00unit.pdf) “World costs then equalled the 140 million 1978 francs.” |
| `tourist_firms` | 116,000,000 | FRF | [US National Oceanic and Atmospheric Administration, Assessing the Social Costs of Oil Spills, 1983](https://ia800507.us.archive.org/6/items/assessingsocialc00unit/assessingsocialc00unit.pdf) “losses to Brittany of 116 million and 110 million 1978 francs, respectively” |
| `tourist_firms_owned_locally` | 110,000,000 | FRF | [US National Oceanic and Atmospheric Administration, Assessing the Social Costs of Oil Spills, 1983](https://ia800507.us.archive.org/6/items/assessingsocialc00unit/assessingsocialc00unit.pdf) “losses to Brittany of 116 million and 110 million 1978 francs, respectively” If 5 percent of the firms are owned from outside. |
| `tourism_value_lost` | 208,000,000 | FRF | [Bonnieux and Rainelli, FEEM, 1994](https://feem-media.s3.eu-central-1.amazonaws.com/wp-content/uploads/NDL1994-18.pdf) “the total impact amounted 208 million 1978 French francs in terms of value added” Includes supplying firms. |
| `beaches_low` | 53,000,000 | FRF | [US National Oceanic and Atmospheric Administration, Assessing the Social Costs of Oil Spills, 1983](https://ia800507.us.archive.org/6/items/assessingsocialc00unit/assessingsocialc00unit.pdf) “world, 53-342” What visitors and residents lost in enjoyment. |
| `beaches_high` | 342,000,000 | FRF | [US National Oceanic and Atmospheric Administration, Assessing the Social Costs of Oil Spills, 1983](https://ia800507.us.archive.org/6/items/assessingsocialc00unit/assessingsocialc00unit.pdf) “world, 53-342” |
| `research` | 16,000,000 | FRF | [US National Oceanic and Atmospheric Administration, Assessing the Social Costs of Oil Spills, 1983](https://ia800507.us.archive.org/6/items/assessingsocialc00unit/assessingsocialc00unit.pdf) “Total legal and research costs to the world then amounted to about 16 million 1978 francs.” |
| `research_low` | 15,000,000 | FRF | [US National Oceanic and Atmospheric Administration, Assessing the Social Costs of Oil Spills, 1983](https://ia800507.us.archive.org/6/items/assessingsocialc00unit/assessingsocialc00unit.pdf) “15-16 million 1978 francs” |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Clean-up | The study of 1983 is used and not the higher $134M. | It lists the costs item by item. The higher figure includes what towns spent and is the high value. | Use the higher figure. | +$150M |
| Tanker and cargo | The middle of two values for the ship is used. | The study says that the true cost was probably between them. | Use the insured value. | −$20.8M |
| Lost income of tourist firms in Brittany | It is a loss to those harmed and not to society. | The study finds that visitors went elsewhere and that the net loss to the world was zero. | Count only what locally owned firms lost. | −$6.56M |
| Spoiled beaches | Lost enjoyment without a market price is counted, at the geometric mean of two methods. | The study gives two methods that differ by six times and prefers neither. | Use the middle of the two. | +$68.3M |
| Oysters, fish and other sea products | All of it is a loss to society. | Beds and stocks were destroyed. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). none

Serious injuries: 0 / 0 / 0 (low / central / high). 0: the crew was lifted off before the ship broke up, and no serious injury was reported.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The build-up follows a study by the US National Oceanic and Atmospheric Administration and French experts (1983). Tourist firms in Brittany lost income, but their visitors went elsewhere, so that part is not a loss to society.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Bonnieux and Rainelli, FEEM](https://feem-media.s3.eu-central-1.amazonaws.com/wp-content/uploads/NDL1994-18.pdf) | response_cleanup | USD 134,000,000 (1978) | Cleanup including municipalities |
| [US National Oceanic and Atmospheric Administration, Assessing the Social Costs of Oil Spills](https://ia800507.us.archive.org/6/items/assessingsocialc00unit/assessingsocialc00unit.pdf) | total_economic | FRF 800,000,000 to 1,200,000,000 (1978) | Net cost to the world: clean-up, sea products, beach recreation, tanker and cargo. Tourist trade nets to zero because visitors went elsewhere. |
