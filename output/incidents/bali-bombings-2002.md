# Bali bombings

`bali-bombings-2002` · terrorism_cbrn · started 2002-10-12 · confidence low

Bombs in a nightclub area killed about 200 people, most of them foreign tourists, and stopped tourism on the island for months.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $895M | $1.46B | $2.07B |
| Loss to society | $457M | $753M | $1.09B |
| Loss to those harmed, lives and injuries priced | $1.33B | $2.52B | $5.24B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Lost output from fewer tourists: output_loss | 877.0 | 1,414.0 | 1,950.9 | 0.5 | adopted |
| 2 | Nightclub district buildings: property_damage | 7.2 | 17.9 | 44.7 | 1 | assumed |
| 3 | Burn care and evacuation: health_care | 11.1 | 27.7 | 69.4 | 1 | assumed |

### 1. Lost output from fewer tourists

Input-output estimate of lost output from fewer tourists, $490 million to $1,090 million (Yoshioka 2003, in a World Bank and UNDP report); central is the middle. The estimate was made in advance. Tourists went elsewhere, so the share is 0.5. Ministry figures of $1.8 billion to $2 billion were speculative.

| | Formula | Gives | Stored, USD of 2002 |
|---|---|---|---|
| low | `yoshioka_low` | 490,000,000 | 490,000,000 |
| central | `mean(yoshioka_low, yoshioka_high)` | 790,000,000 | 790,000,000 |
| high | `yoshioka_high` | 1,090,000,000 | 1,090,000,000 |

To 2025 US dollars: multiply by 1.7898 (US consumer prices).

### 2. Nightclub district buildings

Nightclub district. Allowance: 50 buildings destroyed or damaged at $200,000 each. No figure was found. Low and high are the standard range for an allowance.

| | Formula | Gives | Stored, USD of 2002 |
|---|---|---|---|
| low | `buildings * building_cost * range_allowance_low` | 4,000,000 | 4,000,000 |
| central | `buildings * building_cost` | 10,000,000 | 10,000,000 |
| high | `buildings * building_cost * range_allowance_high` | 25,000,000 | 25,000,000 |

To 2025 US dollars: multiply by 1.7898 (US consumer prices).

### 3. Burn care and evacuation

Care for about 200 injured, most of them foreigners. Allowance: 100 with severe burns at $150,000 each, evacuation included, and 100 others at $5,000. No figure was found. Low and high are the standard range for an allowance.

| | Formula | Gives | Stored, USD of 2002 |
|---|---|---|---|
| low | `(burned * burn_cost + lightly_hurt * light_cost) * range_allowance_low` | 6,200,000 | 6,200,000 |
| central | `burned * burn_cost + lightly_hurt * light_cost` | 15,500,000 | 15,500,000 |
| high | `(burned * burn_cost + lightly_hurt * light_cost) * range_allowance_high` | 38,750,000 | 38,800,000 |

To 2025 US dollars: multiply by 1.7898 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `yoshioka_low` | 490,000,000 | USD | [World Bank and UNDP assessment, citing Yoshioka (2003)](https://documents1.worldbank.org/curated/en/699951468049458930/pdf/536910WP0BHSAssess0Box345623B01PUBLIC1.pdf) “reductions in national GDP could range from 0.25 to 0.56 percent of GDP (Yoshioka 2003)” |
| `yoshioka_high` | 1,090,000,000 | USD | [World Bank and UNDP assessment, citing Yoshioka (2003)](https://documents1.worldbank.org/curated/en/699951468049458930/pdf/536910WP0BHSAssess0Box345623B01PUBLIC1.pdf) “reductions in national GDP could range from 0.25 to 0.56 percent of GDP” Our conversion of 0.56 percent of national output, on about $195 billion. |
| `buildings` | 50 | buildings | **Our judgement.** Allowance. Two clubs destroyed, and shops, bars and houses around them burned or broken. |
| `building_cost` | 200,000 | USD a building | **Our judgement.** Allowance. Low-rise buildings with their stock, at local building costs. |
| `burned` | 100 | people | **Our judgement.** Allowance. About half of the roughly 200 injured, most of them foreigners flown to burn units in Australia. |
| `burn_cost` | 150,000 | USD a patient | **Our judgement.** A long stay in a burn unit, operations and a share of the flight. |
| `lightly_hurt` | 100 | people | **Our judgement.** Allowance. The other half of the injured. |
| `light_cost` | 5,000 | USD a patient | **Our judgement.** A short stay in hospital. |

Standard values from `data/cost_model.toml`: `range_allowance_high` = 2.5, `range_allowance_low` = 0.4.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Lost output from fewer tourists | The input-output simulation is used, not the ministry figures of $1.8 to 2 billion. | The ministry figures were speculative. | Use $1.8 billion. | not worked out |
| Lost output from fewer tourists | Half is a loss to society. | Tourists went elsewhere. |  |  |
| Lost output from fewer tourists | The whole estimated fall is attributed to the bombing. | No source separates the later fall in travel from SARS and the Iraq war. The estimate was made in advance. |  |  |
| the whole record | Buildings and medical care are allowances. | No figure was found. |  |  |

## Lives and injuries

Deaths: 202 / 202 / 202 (low / central / high). Australian Institute for Disaster Resilience.

Serious injuries: 66 / 105 / 209 (low / central / high). 66 critically ill people were flown to Australia (Australian Defence Force Health, 2003). 209 were injured in all; central assumes that half were in hospital.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

A place that depends on one trade loses far more than the physical damage.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [World Bank and UNDP assessment, citing Yoshioka (2003)](https://documents1.worldbank.org/curated/en/699951468049458930/pdf/536910WP0BHSAssess0Box345623B01PUBLIC1.pdf) | gdp_output | USD 790,000,000 (2002) | Dollar amount worked out by us from the source. Published as 0.25-0.56% of Indonesian output from an input-output simulation. The dollar figure is our conversion on GDP of about $195B ($0.49-1.09B). Ex ante, and overlaps with the SARS and Iraq war fall in travel. |
