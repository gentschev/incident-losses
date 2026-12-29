# Tenerife runway collision

`tenerife-collision-1977` · transport · started 1977-03-27 · confidence low

Two Boeing 747s collided on the runway in fog.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $373M | $504M | $911M |
| Loss to society | $373M | $504M | $911M |
| Loss to those harmed, lives and injuries priced | $1.59B | $3.46B | $9.27B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Two aircraft destroyed: property_damage | 314.5 | 382.5 | 478.1 | 1 | adjusted |
| 2 | Investigations and response: response_cleanup | 18.5 | 33.6 | 77.0 | 1 | calculated |
| 3 | Settlements with victims: death_injury_compensation (beside the loss, not added) | 398.4 | 584.3 | 1,078.3 | 0 | adopted |
| 4 | Lawyers and administration: legal_admin | 39.8 | 87.6 | 355.9 | 1 | calculated |

### 1. Two aircraft destroyed

Insured hull values reported within days: KLM $40M and Pan Am $32M. Only insured values are known, so they stand for market value. Low takes 0.6 times the Pan Am value, the standard for an estimate, because the press called it too high. High adds a quarter, the standard for reported amounts, for cargo, baggage and the runway.

| | Formula | Gives | Stored, USD of 1977 |
|---|---|---|---|
| low | `klm_insured + panam_insured * range_estimate_low` | 59,200,000 | 59,200,000 |
| central | `klm_insured + panam_insured` | 72,000,000 | 72,000,000 |
| high | `(klm_insured + panam_insured) * range_reported_high` | 90,000,000 | 90,000,000 |

To 2025 US dollars: multiply by 5.3119 (US consumer prices).

### 2. Investigations and response

Accident investigation at the FAA average for a major accident, $1.1M in 1977 prices, for 3 countries; low takes 0.6 times, high the older FAA figure, $2.9M. Clearing the site of two wide-bodies, $1.65M to $3.88M in 2012 prices each (Cavka and Cokorilo 2012), central the middle. For care of the injured, identification and return of the dead we allow $10,000 a person in 2020 prices, $1.5M here (low 0.4, high 2.5 times). Spain, the Netherlands and the United States each investigated. No total was published.

| | Formula | Gives | Stored, USD of 1977 |
|---|---|---|---|
| low | `3 * faa_major_2023 * cpi(2023, 1977) * range_estimate_low + 2 * site_low_2012 * cpi(2012, 1977) + people_on_board * cost_per_person_2020 * cpi(2020, 1977) * range_allowance_low` | 3,485,373 | 3,490,000 |
| central | `3 * faa_major_2023 * cpi(2023, 1977) + 2 * mean(site_low_2012, site_high_2012) * cpi(2012, 1977) + people_on_board * cost_per_person_2020 * cpi(2020, 1977)` | 6,319,578 | 6,320,000 |
| high | `3 * faa_older_2002 * cpi(2002, 1977) + 2 * site_high_2012 * cpi(2012, 1977) + people_on_board * cost_per_person_2020 * cpi(2020, 1977) * range_allowance_high` | 14,458,261 | 14,500,000 |

To 2025 US dollars: multiply by 5.3119 (US consumer prices).

### 3. Settlements with victims

Low is the $75M being paid in 1980 (Washington Post), central the $110M total on Wikipedia, high the $203M in Diario de Avisos. The two higher totals may include some property.

| | Formula | Gives | Stored, USD of 1977 |
|---|---|---|---|
| low | `paid_1980` | 75,000,000 | 75,000,000 |
| central | `settlement_total` | 110,000,000 | 110,000,000 |
| high | `settlement_high` | 203,000,000 | 203,000,000 |

To 2025 US dollars: multiply by 5.3119 (US consumer prices).

### 4. Lawyers and administration

Lawyers: 15 percent of the payments, because about half the victims' claims were in US courts (25 percent) and the rest in the Netherlands and Spain (3 percent). The split is assumed. Low is 10 percent of the low payments and high 33 percent of the high ones, as if all claims were in US courts.

| | Formula | Gives | Stored, USD of 1977 |
|---|---|---|---|
| low | `paid_1980 * legal_injury_low` | 7,500,000 | 7,500,000 |
| central | `settlement_total * share_central` | 16,500,000 | 16,500,000 |
| high | `settlement_high * legal_injury_high` | 66,990,000 | 67,000,000 |

To 2025 US dollars: multiply by 5.3119 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `klm_insured` | 40,000,000 | USD | [The Times, KLM aircraft, 1977](https://conteudo.periodicos.capes.gov.br/gale/TDA/TDA_GDA_1785-2007/1977/19770329/19770329.pdf) “The Dutch aircraft was insured for $40m” Hull insurance on the KLM Boeing 747 only. |
| `panam_insured` | 32,000,000 | USD | [The Times, Pan Am aircraft, 1977](https://conteudo.periodicos.capes.gov.br/gale/TDA/TDA_GDA_1785-2007/1977/19770329/19770329.pdf) “The Pan Am aircraft was over-valued at $32m” Hull insurance on the Pan Am Boeing 747 only. The paper calls it over-valued. The scanned text is hard to read here. |
| `paid_1980` | 75,000,000 | USD | [Washington Post, 1980](https://www.washingtonpost.com/archive/local/1980/03/25/tenerife-crash-settlements/0b378274-eb02-4f72-ae2c-d66a88b23e98) “$75 million is being paid to satisfy damage claims” Damage claims being paid three years after the crash; lower than later totals. |
| `settlement_total` | 110,000,000 | USD | [Wikipedia, 2026](https://en.wikipedia.org/wiki/Tenerife_airport_disaster) “The sum of settlements for property and damages was $110 million” Settlements for property and damages. The page names no source for it. |
| `settlement_high` | 203,000,000 | USD | [Diario de Avisos, 2026](https://diariodeavisos.elespanol.com/2026/03/accidente-los-rodeos-tenerife-1977-historia/) “una indemnización de 203 millones de dólares” Indemnity split among KLM, Spain, Pan Am, Boeing. |
| `share_central` | 0.15 | share | **Our judgement.** About half the claims were in US courts (25 percent) and the rest in the Netherlands and Spain (3 percent). The split is assumed. |
| `faa_major_2023` | 5,616,743 | USD 2023 | [FAA benefit-cost guidance, accident investigation costs](https://www.faa.gov/regulations_policies/policy_guidance/benefit_cost/econ-value-section-8-accident-investigation-costs.pdf) “Major ... Total Public and Private Sector Accident Investigation Cost ($2023) $5,616,743” Average public and private cost of investigating a major accident. |
| `faa_older_2002` | 8,546,900 | USD 2002 | [Older FAA values, report by GRA, 2007](http://large.stanford.edu/courses/2025/ph240/ameglio1/docs/gra-oct07.pdf) Average cost of investigating a major accident in an earlier guide of the FAA. Used in the high case. |
| `people_on_board` | 644 | people | **Our judgement.** All on board and, where the crash killed people on the ground, those too. |
| `cost_per_person_2020` | 10,000 | USD 2020 a person | **Our judgement.** Allowance. Care of the injured, identification and return of the dead. The Dutch state spent about ten times that for each victim of flight MH17, which is an extreme case. |
| `site_low_2012` | 1,650,000 | USD 2012 | [Cavka and Cokorilo, 2012](http://ijtte.com/study/88/download/COST___BENEFIT_ASSESSMENT_OF_AIRCRAFT_SAFETY.html) Clearing the site of a wide-body, lower value. |
| `site_high_2012` | 3,880,000 | USD 2012 | [Cavka and Cokorilo, 2012](http://ijtte.com/study/88/download/COST___BENEFIT_ASSESSMENT_OF_AIRCRAFT_SAFETY.html) Clearing the site of a wide-body, higher value. |

Standard values from `data/cost_model.toml`: `legal_injury_high` = 0.33, `legal_injury_low` = 0.1, `range_allowance_high` = 2.5, `range_allowance_low` = 0.4, `range_estimate_low` = 0.6, `range_reported_high` = 1.25.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Two aircraft destroyed | Insured hull values stand for market value. | Only insured values are known. |  |  |
| Lawyers and administration | A blended rate of 15 percent. | About half the claims were in US courts (assumed). | US injury rate on all. | +$58.4M |

## Lives and injuries

Deaths: 583 / 583 / 583 (low / central / high). Wikipedia and Diario de Avisos

Serious injuries: 31 / 46 / 61 (low / central / high). 61 people survived and most of them were injured (BBC). The number in hospital is not known: half to all, central three quarters (assumed).

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The airport was closed while the runway was cleared; no figure for that was found, so none is given.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Wikipedia](https://en.wikipedia.org/wiki/Tenerife_airport_disaster) | settlement_compensation | USD 110,000,000 (1977) | Settlements for property and damages. |
| [Diario de Avisos](https://diariodeavisos.elespanol.com/2026/03/accidente-los-rodeos-tenerife-1977-historia/) | settlement_compensation | USD 203,000,000 (1977) | Indemnity split among KLM, Spain, Pan Am, Boeing. |
| [The Times, KLM aircraft](https://conteudo.periodicos.capes.gov.br/gale/TDA/TDA_GDA_1785-2007/1977/19770329/19770329.pdf) | insured | USD 40,000,000 (1977) | Hull insurance on the KLM Boeing 747 only. |
| [The Times, Pan Am aircraft](https://conteudo.periodicos.capes.gov.br/gale/TDA/TDA_GDA_1785-2007/1977/19770329/19770329.pdf) | insured | USD 32,000,000 (1977) | Hull insurance on the Pan Am Boeing 747 only. The paper calls it over-valued. The scanned text is hard to read here. |
| [NRC Handelsblad](https://www.nrc.nl/nieuws/1977/03/31/verzekering-vergoedt-klm-ramp-boeing-kb_000025578-a3100452) | insured | USD 40,000,000 (1977) | Hull payment to KLM. |
| [Washington Post](https://www.washingtonpost.com/archive/local/1980/03/25/tenerife-crash-settlements/0b378274-eb02-4f72-ae2c-d66a88b23e98) | settlement_compensation | USD 75,000,000 (1980) | Damage claims being paid three years after the crash; lower than later totals. |
