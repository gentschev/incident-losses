# Lahaina fire

`lahaina-fire-2023` · power_infrastructure · started 2023-08-08 · confidence medium

Re-energised broken power lines started a fire that rekindled and destroyed Lahaina.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $5.48B | $8.11B | $10.9B |
| Loss to society | $5.3B | $7.42B | $9.79B |
| Loss to those harmed, lives and injuries priced | $5.7B | $8.62B | $12.4B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Property: property_damage | 3,687.5 | 4,860.3 | 6,001.4 | 1 | calculated |
| 2 | Debris removal: response_cleanup | 845.3 | 1,056.6 | 1,320.7 | 1 | adopted |
| 3 | Housing of families: relocation | 545.2 | 681.5 | 898.1 | 1 | calculated |
| 4 | Lost visitor trade: output_loss | 365.4 | 1,385.5 | 2,309.2 | 0.5 | calculated |
| 5 | Lawyers: legal_admin | 41.1 | 124.2 | 414.6 | 1 | calculated |

### 1. Property

Insurers had reported losses of $3.49B to the state regulator by June 2025. This is raised by 1.32, the ratio of overall to insured loss that Munich Re reports for the Camp Fire (1.30 for Woolsey, 1.33 for Los Angeles). It covers buildings, contents, vehicles, living costs and insured business loss. Nothing is taken off for age: insurance payments are capped by the policy and no source gives the age of the houses. Low is the reported insured loss alone. High starts from Aon's estimate of insured loss, $4.3B. The official estimate of rebuilding cost, $5.5B (Pacific Disaster Center and Federal Emergency Management Agency, August 2023), was made in the first days and lies inside the range. The $4B settlement pays for the same damage and is not added.

| | Formula | Gives | Stored, USD of 2023 |
|---|---|---|---|
| low | `claims` | 3,488,000,000 | 3,490,000,000 |
| central | `claims * overall_per_insured` | 4,604,160,000 | 4,600,000,000 |
| high | `insured_aon * overall_per_insured` | 5,676,000,000 | 5,680,000,000 |

To 2025 US dollars: multiply by 1.0566 (US consumer prices).

### 2. Debris removal

Debris removal: over $1B of federal money committed by September 2024 (Federal Emergency Management Agency testimony). Low and high are the standard range for booked costs: part of the money may stay unspent, and work went on after that date. The cost of fighting the fire was not found.

| | Formula | Gives | Stored, USD of 2023 |
|---|---|---|---|
| low | `debris_committed * range_reported_low` | 800,000,000 | 800,000,000 |
| central | `debris_committed` | 1,000,000,000 | 1,000,000,000 |
| high | `debris_committed * range_reported_high` | 1,250,000,000 | 1,250,000,000 |

To 2025 US dollars: multiply by 1.0566 (US consumer prices).

### 3. Housing of families

Housing of families who lost their homes, as far as it was paid by mid 2024: $350M by the state for rooms and meals in hotels (Honolulu Civil Beat 2024) and $295M by the federal government for leased homes (Federal Emergency Management Agency 2024). High replaces the leases by the whole $500M promised under the Maui Interim Housing Plan of January 2024, because leases went on and temporary homes were built after mid 2024. Low is the standard range for costs that were paid.

| | Formula | Gives | Stored, USD of 2023 |
|---|---|---|---|
| low | `(hotels_paid + leases_spent) * range_reported_low` | 516,000,000 | 516,000,000 |
| central | `hotels_paid + leases_spent` | 645,000,000 | 645,000,000 |
| high | `hotels_paid + housing_plan` | 850,000,000 | 850,000,000 |

To 2025 US dollars: multiply by 1.0566 (US consumer prices).

### 4. Lost visitor trade

Lost visitor spending on Maui reduced output in all of Hawaii by $746M in 2023, of which $593M on Maui, and by about $1.5B in 2024 (Bond-Smith and others 2026, in 2024 dollars). After visitors who moved to other islands, the whole state lost $473M and $1.7B, which gives nearly the same sum. Central counts 60 percent of it, our standard share for value added. Low covers Maui in 2023 only. High counts all of the output. Tourism has share 0.5.

| | Formula | Gives | Stored, USD of 2024 |
|---|---|---|---|
| low | `maui_2023 * tourism_value_added` | 355,800,000 | 356,000,000 |
| central | `(state_effect_2023 + state_effect_2024) * tourism_value_added` | 1,347,600,000 | 1,350,000,000 |
| high | `state_effect_2023 + state_effect_2024` | 2,246,000,000 | 2,250,000,000 |

To 2025 US dollars: multiply by 1.0263 (US consumer prices).

### 5. Lawyers

3 percent (1 to 10) of the $4.04B settlement.

| | Formula | Gives | Stored, USD of 2024 |
|---|---|---|---|
| low | `legal_other_low * settlement` | 40,370,000 | 40,000,000 |
| central | `legal_other_central * settlement` | 121,110,000 | 121,000,000 |
| high | `legal_other_high * settlement` | 403,700,000 | 404,000,000 |

To 2025 US dollars: multiply by 1.0263 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `damage_official` | 5,500,000,000 | USD | [Pacific Disaster Center and Federal Emergency Management Agency, via Associated Press](https://apnews.com/article/hawaii-maui-wildfire-settlement-supreme-court-insurance-c910d3f66cbe76555a872b1584d0e429) “estimated $5.5 billion in damage” Cost of rebuilding. Estimate of August 2023. Used only for the alternative. |
| `debris_committed` | 1,000,000,000 | USD | [Federal Emergency Management Agency, testimony to the US House, September 2024](https://oversight.house.gov/wp-content/uploads/2024/09/Fenton-Testimony.pdf) “over $1 billion has been obligated for debris removal on Maui” Committed, not all spent. |
| `housing_plan` | 500,000,000 | USD | [Maui Interim Housing Plan, January 2024](https://governor.hawaii.gov/newsroom/office-of-the-governor-news-release-gov-green-mayor-bissen-nonprofit-and-community-leaders-announce-maui-interim-housing-plan/) “collectively committing $500 million to create a pool of more than 3,000 stable housing units” |
| `maui_2023` | 593,000,000 | USD | [Bond-Smith and others, Economics of Disasters and Climate Change, 2026](https://link.springer.com/article/10.1007/s41885-026-00194-y) “with -$593 million in lost economic output” Maui County in 2023, direct and indirect. 2024 dollars. |
| `state_effect_2023` | 746,000,000 | USD | [Bond-Smith and others, Economics of Disasters and Climate Change, 2026](https://link.springer.com/article/10.1007/s41885-026-00194-y) “the decline in tourism spending on Maui” Effect of the lost Maui trade on all islands, 2023, direct and indirect. 2024 dollars. |
| `state_effect_2024` | 1,500,000,000 | USD | [Bond-Smith and others, Economics of Disasters and Climate Change, 2026](https://link.springer.com/article/10.1007/s41885-026-00194-y) “-$1.5 billion (Type-I)” The same for 2024. |
| `state_net_2023` | 473,000,000 | USD | [Bond-Smith and others, Economics of Disasters and Climate Change, 2026](https://link.springer.com/article/10.1007/s41885-026-00194-y) “-$473m” Whole state after visitors who moved to other islands, 2023. |
| `state_net_2024` | 1,700,000,000 | USD | [Bond-Smith and others, Economics of Disasters and Climate Change, 2026](https://link.springer.com/article/10.1007/s41885-026-00194-y) “-$1.7 billion” The same for 2024. |
| `settlement` | 4,037,000,000 | USD | [Hawaii Public Radio, July 2025](https://www.hawaiipublicradio.org/local-news/2025-07-09/state-confirms-its-800m-contribution-to-4b-maui-wildfire-settlement) “The rest of the $4.037 billion settlement will be funded by the other six defendants” |
| `camp_overall` | 16,500,000,000 | USD | [Munich Re, January 2019](https://munichre.com/en/company/media-relations/media-information-and-corporate-news/media-information/2019/2019-01-08-media-information.html) “caused overall losses of US$ 16.5bn, with US$ 12.5bn in insured losses” Camp Fire. |
| `camp_insured` | 12,500,000,000 | USD | [Munich Re, January 2019](https://munichre.com/en/company/media-relations/media-information-and-corporate-news/media-information/2019/2019-01-08-media-information.html) “caused overall losses of US$ 16.5bn, with US$ 12.5bn in insured losses” Camp Fire. |
| `overall_per_insured` | 1.32 | ratio | `camp_overall / camp_insured` 1.32. The same source gives 1.30 for Woolsey and 1.33 for the Los Angeles fires of 2025. |
| `claims` | 3,488,000,000 | USD | [Hawaii Insurance Division, data of June 2025, via Coverage Classroom](https://coverageclassroom.com/learn/hawaii-wildfire-insurance-guide) “$3.488 billion as of June 30, 2025” Losses that insurers reported, paid or not yet paid. $2.86B of it was paid. |
| `insured_aon` | 4,300,000,000 | USD | [Aon, via the Insurance Information Institute, table of 2026](https://iii.org/table-archive/21424) “Maui/Hawaii Wildfire \| 4,300” |
| `hotels_paid` | 350,000,000 | USD | [Honolulu Civil Beat, August 2024](https://www.civilbeat.org/2024/08/hawaii-spent-millions-responding-to-the-maui-wildfires-heres-who-got-paid) “which was paid $350 million through June 30” Paid by the state to the American Red Cross for rooms and meals in hotels, August 2023 to June 2024. |
| `leases_spent` | 295,000,000 | USD | [Federal Emergency Management Agency, August 2024](https://www.fema.gov/fact-sheet/one-year-later-maui-wildfire-recovery-continues-nearly-3-billion-federal-support) “has been spent for the Direct Lease program so far” More than $295M for leased homes by August 2024. |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01, `range_reported_high` = 1.25, `range_reported_low` = 0.8, `tourism_value_added` = 0.6.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Property | Insured loss is what insurers reported on claims, not the estimate of Aon. | Claims reported by insurers exist for all six fires in this data set, so the fires are treated alike. The figures of Aon are early estimates and lie above the reports for each of the five fires in the United States. | Start from the figure of Aon. | +$1.14B |
| Lost visitor trade | The loss of the lost Maui trade is used, before visitors who moved to other islands. | The loss of the whole state after such moves gives nearly the same sum. | Use the loss of the whole state. | −$47.4M |
| Lost visitor trade | 60 percent of lost output counts as value added. | Output includes goods bought from others, which were not needed. The share is our standard one for visitor spending. | Count all of the output. | +$920M |
| Lost visitor trade | Half is a loss to society. | Most trips went elsewhere. |  |  |
| the whole record | The settlement of $4.04B is not added. | It pays for the same damage. |  |  |
| the whole record | The cost of fighting the fire is left out. | No figure was found. | *Disputed:* A reviewer would add a blank row for it. | not worked out |
| Property | Reported insured loss is raised by 1.32 to get the whole loss. | The ratio is from California. No such ratio was found for Hawaii. | Use the official estimate of rebuilding cost. | +$951M |
| Property | Nothing is taken off for the age of the houses. | Insurance payments are capped by the policy, and no source gives the age of the houses. |  |  |
| Housing of families | What was paid by mid 2024 is used and not the promise of $500M. | The hotels and leases were real spending. New homes under the plan partly keep their value. | Use the plan alone. | −$153M |

## Lives and injuries

Deaths: 102 / 102 / 102 (low / central / high). news coverage of the official count

Serious injuries: not known (low / central / high). not sourced

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The property figure is the cost of rebuilding. The loss of visitors is counted at half for society because most trips went elsewhere. The settlement pays for the same damage and is not added.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [AP](https://apnews.com/article/hawaii-maui-wildfire-settlement-supreme-court-insurance-c910d3f66cbe76555a872b1584d0e429) | direct_damage | USD 5,500,000,000 (2023) | PDC/FEMA damage, adopted by Commerce. |
| [Karen Clark & Co (Wikipedia)](https://en.wikipedia.org/wiki/Lahaina_wildfire) | insured | USD 3,200,000,000 (2023) | Insured property. |
| [FEMA testimony to the US House](https://oversight.house.gov/wp-content/uploads/2024/09/Fenton-Testimony.pdf) | response_cleanup | USD 1,000,000,000 (2023) | Debris removal on Maui, money committed. |
| [Maui Interim Housing Plan, Maui County paper](https://governor.hawaii.gov/newsroom/office-of-the-governor-news-release-gov-green-mayor-bissen-nonprofit-and-community-leaders-announce-maui-interim-housing-plan/) | other | USD 500,000,000 (2023) | Commitment by all partners. |
| [Bond-Smith and others, Economics of Disasters and Climate Change](https://link.springer.com/article/10.1007/s41885-026-00194-y) | gdp_output | USD 593,000,000 (2024) | Lost output in Maui County in 2023 from lower visitor spending there, direct and indirect, without induced effects. In 2024 dollars. Other islands lose a further 20 percent of the total. |
