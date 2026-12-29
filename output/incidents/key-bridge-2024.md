# Dali strike and Key Bridge collapse

`key-bridge-2024` · transport · started 2024-03-26 · confidence medium

Container ship lost power and destroyed the bridge, closing the port for weeks.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $1.94B | $3.71B | $8.56B |
| Loss to society | $1.79B | $3.57B | $8.41B |
| Loss to those harmed, lives and injuries priced | $1.95B | $3.74B | $8.64B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Bridge and ship: property_damage | 923.7 | 1,878.2 | 4,905.8 | 1 | adjusted |
| 2 | Clearing the channel and salvage: response_cleanup | 102.0 | 121.0 | 152.0 | 1 | adjusted |
| 3 | Closure of the port: output_loss | 262.7 | 788.0 | 1,838.8 | 1 | adjusted |
| 4 | Cargo delay and lawyers: other_loss | 46.6 | 140.2 | 428.2 | 1 | assumed |
| 5 | Longer truck routes: other_loss | 457.7 | 638.4 | 1,087.9 | 1 | calculated |
| 6 | Tolls not received: victim_financial_loss | 144.7 | 144.7 | 144.7 | 0 | adopted |
| 7 | Extra time of car drivers: time_loss (beside the loss, not added) | 554.2 | 1,118.7 | 1,416.3 | 1 | calculated |
| 8 | Payments to families: death_injury_compensation (beside the loss, not added) | 27.1 | 67.7 | 169.2 | 0 | assumed |

### 1. Bridge and ship

Central is the first official estimate for a like replacement, $1.7B to $1.9B (Congressional Research Service 2024), plus $28M to repair the ship. The estimate of $4.3B to $5.2B is for a longer, higher bridge with pier protection to current standards and is used only for the high case. Nothing is taken off for age in the central case because no source values the old bridge. Low takes off half, as it opened in 1977 (our assumption).

| | Formula | Gives | Stored, USD of 2024 |
|---|---|---|---|
| low | `mean(bridge_first_low, bridge_first_high) * value_left` | 900,000,000 | 900,000,000 |
| central | `mean(bridge_first_low, bridge_first_high) + ship_repair` | 1,828,000,000 | 1,830,000,000 |
| high | `mean(bridge_new_low, bridge_new_high) + ship_repair` | 4,778,000,000 | 4,780,000,000 |

To 2025 US dollars: multiply by 1.0263 (US consumer prices).

### 2. Clearing the channel and salvage

$102M paid to the United States for its response costs plus $19.5M for salvage of the ship. Low is the payment to the United States alone. High is the standard range for costs that were paid, for state costs and the ship owner's other costs.

| | Formula | Gives | Stored, USD of 2025 |
|---|---|---|---|
| low | `federal_response` | 101,980,000 | 102,000,000 |
| central | `federal_response + salvage` | 121,480,000 | 121,000,000 |
| high | `(federal_response + salvage) * range_reported_high` | 151,850,000 | 152,000,000 |

To 2025 US dollars: multiply by 1.0000 (US consumer prices).

### 3. Closure of the port

Closure of the port for about eleven weeks. A published model gives up to $1.4B if no cargo is rerouted; that is the high case. Central and low allow for the cargo that moved to other ports, which is our assumption.

| | Formula | Gives | Stored, USD of 2017 |
|---|---|---|---|
| low | `port_low` | 200,000,000 | 200,000,000 |
| central | `port_central` | 600,000,000 | 600,000,000 |
| high | `port_model` | 1,412,000,000 | 1,400,000,000 |

To 2025 US dollars: multiply by 1.3134 (US consumer prices).

### 4. Cargo delay and lawyers

Two parts. Cargo: over 4,600 containers were held on the ship for two to three months; $46M is our allowance at about $10,000 each. The cargo claims were settled on terms that were not published. Lawyers: 3 percent (1 to 10) of the ship owner's settlements with the state ($2.25B), the insurer of the bridge ($0.35B) and the United States ($0.1B), and 25 percent (10 to 33) of the payments to families. A federal judge dismissed most claims of the city, the county and local firms for lost trade in August 2026 (Insurance Journal); their loss is in the row for the port. Low and high also use the standard range for an allowance.

| | Formula | Gives | Stored, USD of 2026 |
|---|---|---|---|
| low | `containers * delay_each * range_allowance_low + legal_other_low * (settled_state + settled_insurer + federal_response) + legal_injury_low * people * each * range_allowance_low` | 48,219,800 | 48,200,000 |
| central | `containers * delay_each + legal_other_central * (settled_state + settled_insurer + federal_response) + legal_injury_central * people * each` | 144,559,400 | 145,000,000 |
| high | `containers * delay_each * range_allowance_high + legal_other_high * (settled_state + settled_insurer + federal_response) + legal_injury_high * people * each * range_allowance_high` | 442,948,000 | 443,000,000 |

To 2025 US dollars: multiply by 0.9666 (US consumer prices).

### 5. Longer truck routes

Longer truck routes: $92.8M a year (University of Maryland and Morgan State University 2024) for about 6.7 years, until the new bridge opens in late 2030. Low is the study's total for a reopening in 2028. High is the standard range for our own calculation: the study measured only the first months.

| | Formula | Gives | Stored, USD of 2024 |
|---|---|---|---|
| low | `trucks_to_2028` | 446,000,000 | 446,000,000 |
| central | `trucks_year * years_trucks` | 621,926,944 | 622,000,000 |
| high | `trucks_year * years_trucks * range_estimate_high` | 1,057,275,805 | 1,060,000,000 |

To 2025 US dollars: multiply by 1.0263 (US consumer prices).

### 6. Tolls not received

Tolls the state no longer receives (Maryland Transportation Authority, via News From The States 2024). Drivers keep this money.

| | Formula | Gives | Stored, USD of 2024 |
|---|---|---|---|
| low | `tolls` | 141,000,000 | 141,000,000 |
| central | `tolls` | 141,000,000 | 141,000,000 |
| high | `tolls` | 141,000,000 | 141,000,000 |

To 2025 US dollars: multiply by 1.0263 (US consumer prices).

### 7. Extra time of car drivers

Car drivers' extra time: 2.6 million extra vehicle hours on three roads in six months (Governing 2024), less about 0.55 million truck hours, doubled for a year, at $39.30 an hour for 6.75 years. Low is half, because traffic adapts. High leaves the truck hours in.

| | Formula | Gives | Stored, USD of 2024 |
|---|---|---|---|
| low | `car_time * traffic_adapts` | 544,291,378 | 540,000,000 |
| central | `car_time` | 1,088,582,755 | 1,090,000,000 |
| high | `hours_6_months * 2 * value_hour * years_cars` | 1,379,430,000 | 1,380,000,000 |

To 2025 US dollars: multiply by 1.0263 (US consumer prices).

### 8. Payments to families

Families of six workers and one survivor settled in May 2026 on confidential terms. Taken as about $10M each for seven people, as in two large US cases of recent years: Surfside, $1.02B for 98 deaths, and the Boeing 737 MAX crashes, about $3B for 346 deaths. Low and high are the standard range for an allowance.

| | Formula | Gives | Stored, USD of 2026 |
|---|---|---|---|
| low | `people * each * range_allowance_low` | 28,000,000 | 28,000,000 |
| central | `people * each` | 70,000,000 | 70,000,000 |
| high | `people * each * range_allowance_high` | 175,000,000 | 175,000,000 |

To 2025 US dollars: multiply by 0.9666 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `bridge_first_low` | 1,700,000,000 | USD | [Congressional Research Service, R48028](https://www.congress.gov/crs_external_products/R/PDF/R48028/R48028.5.pdf) “at a cost of between $1.7 billion and $1.9 billion” First official estimate, May 2024. |
| `bridge_first_high` | 1,900,000,000 | USD | [Congressional Research Service, R48028](https://www.congress.gov/crs_external_products/R/PDF/R48028/R48028.5.pdf) “at a cost of between $1.7 billion and $1.9 billion” |
| `value_left` | 0.5 | share | **Our judgement.** The bridge opened in 1977. No source values the old bridge. |
| `ship_repair` | 28,000,000 | USD | [New York State Bar Association](https://nysba.org/what-does-the-titanic-have-to-do-with-the-francis-scott-key-bridge-collapse) “repair costs that were estimated to be $28 million” Sworn estimate of the owner. |
| `bridge_new_low` | 4,300,000,000 | USD | [Maryland Department of Transportation 2025](https://mdot.maryland.gov/tso/pages/newsroomdetails.aspx?PageId=38&newsId=1022) “updated cost estimate range to $4.3-$5.2 billion” Longer, higher bridge with pier protection. |
| `bridge_new_high` | 5,200,000,000 | USD | [Maryland Department of Transportation 2025](https://mdot.maryland.gov/tso/pages/newsroomdetails.aspx?PageId=38&newsId=1022) “updated cost estimate range to $4.3-$5.2 billion” |
| `federal_response` | 101,980,000 | USD | [US Department of Justice, October 2024](https://www.justice.gov/usao-md/pr/us-reaches-settlement-over-100m-civil-lawsuit-against-owner-and-operator-vessel) “have agreed to pay $101,980,000 to resolve a civil claim” |
| `salvage` | 19,500,000 | USD | [New York State Bar Association](https://nysba.org/what-does-the-titanic-have-to-do-with-the-francis-scott-key-bridge-collapse) Salvage of the ship, estimate of the owner. |
| `port_model` | 1,412,000,000 | USD | [Nature Communications 2025, regional model](https://www.nature.com/articles/s41467-025-64683-6) “lowering GDP by $1.412 billion (2017 dollars)” Closure of eleven weeks with no cargo moved elsewhere. The authors say that observed effects were far smaller. |
| `port_central` | 600,000,000 | USD | **Our judgement.** Allowance. About 40 percent of the model result. The model assumes that no cargo moves to other ports; its authors say that the observed effects were far smaller, and most cargo was sent to other ports on the East Coast. An early estimate of $15M a day for 76 days, also before such moves, gives $1.1B. |
| `port_low` | 200,000,000 | USD | **Our judgement.** Allowance. About a third of the central amount, if nearly all cargo moved to other ports at little extra cost. |
| `people` | 7 | people | [WBAL, June 2026](https://www.wbal.com/civil-trial-underway-in-dali-key-bridge-collapse-case) “the estates of all six men who died, as well as the lone survivor” The six men who died and the one survivor. The terms were confidential. |
| `trucks_year` | 92,824,917 | USD a year | [University of Maryland and Morgan State University 2024](https://par.nsf.gov/servlets/purl/10579343) “reduces the total increase in operational cost to $92,824,917” After tolls the trucks no longer pay. |
| `trucks_to_2028` | 446,000,000 | USD | [University of Maryland and Morgan State University 2024](https://par.nsf.gov/servlets/purl/10579343) “the total operational cost increase could amount to approximately $446 million” For a reopening in autumn 2028, with 3 percent inflation. |
| `years_trucks` | 6.7 | years | **Our judgement.** From the collapse in March 2024 to the opening of the new bridge in late 2030. |
| `tolls` | 141,000,000 | USD | [Maryland Transportation Authority, via News From The States 2024](https://www.newsfromthestates.com/article/collapse-key-bridge-reduces-tolls-141-million-hastens-likely-toll-increase) “will cost the state an estimated $141 million in lost toll revenue” |
| `hours_6_months` | 2,600,000 | vehicle hours | [Governing, September 2024](https://www.governing.com/infrastructure/6-months-after-key-bridge-collapse-and-baltimore-is-still-recovering) “Those 2.6 million extra vehicle hours have resulted in a loss of time equating to at least $108 million” Three roads, April to September 2024. |
| `truck_hours_year` | 1,096,399 | truck hours a year | [University of Maryland and Morgan State University 2024](https://par.nsf.gov/servlets/purl/10579343) “the annual increase of 1,096,399 hours in travel time” About 0.55 million for six months. |
| `value_hour` | 39.3 | USD an hour | [Governing, September 2024](https://www.governing.com/infrastructure/6-months-after-key-bridge-collapse-and-baltimore-is-still-recovering) “the national average hourly cost per passenger vehicle as $39.30 per hour” |
| `years_cars` | 6.75 | years | **Our judgement.** From the collapse to late 2030. |
| `car_time` | 1,088,582,755 | USD | `(hours_6_months * 2 - truck_hours_year) * value_hour * years_cars`  |
| `traffic_adapts` | 0.5 | share | **Our judgement.** Traffic adapts over the years. No source for a half. |
| `settled_state` | 2,250,000,000 | USD | [Container News, May 2026](https://container-news.com/dali-owners-settle-usd-2-25-billion-maryland-claim-as-pi-losses-set-new-record) “Dali owners settle USD 2.25 billion Maryland claim” For the bridge, tolls, the environment and other losses of the state. |
| `settled_insurer` | 350,000,000 | USD | [Splash247 2026](https://splash247.com/key-bridge-insurer-settles-with-dali-owners-for-350m) “has reached a settlement of the same amount with the owner and operator of the container ship Dali” The insurer of the bridge had paid the state $350M. The terms were not published. |
| `containers` | 4,600 | containers | [LegalClarity 2026, from The Daily Record](https://legalclarity.org/how-the-key-bridge-transportation-settlement-unfolded) “cargo holders with over 4,600 containers aboard the Dali” |
| `delay_each` | 10,000 | USD a container | **Our judgement.** Allowance. The containers were held for two to three months. Storage, carrying them on by another ship, contributions to the salvage and the loss of value of the goods. The sea freight of one container costs some thousand dollars and its goods some tens of thousands. |
| `each` | 10,000,000 | USD a person | **Our judgement.** The terms are confidential. Two large US cases of recent years come to about this: $1.02B for 98 deaths after the building collapse in Surfside, and about $3B for 346 deaths in the Boeing 737 MAX crashes. |

Standard values from `data/cost_model.toml`: `legal_injury_central` = 0.25, `legal_injury_high` = 0.33, `legal_injury_low` = 0.1, `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01, `range_allowance_high` = 2.5, `range_allowance_low` = 0.4, `range_estimate_high` = 1.7, `range_reported_high` = 1.25.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Bridge and ship | The first estimate for a like bridge is used and not the current $4.3B to $5.2B. | The new bridge is longer, higher and protected against ships. That is better than what was lost. | Use the current estimate. *Disputed:* A reviewer would use the cost of replacing the same service and show the improvement apart. The central value was changed to that. | +$3.03B |
| Bridge and ship | Nothing is taken off for the age of the bridge in the central case. | No source values the old bridge. | Take off half. | −$926M |
| Closure of the port | Less than half of the model result is counted. | The model assumes that no cargo moves to other ports, and much of it did. | Use the model result. | +$1.07B |
| Extra time of car drivers | The delay of the first six months is carried on until late 2030. | No later count was found. The low case takes half. | Take half. | −$560M |
| Extra time of car drivers | Drivers' time is shown beside the loss. | It is their own time and not money lost. |  |  |
| Cargo delay and lawyers | The parts are estimated one by one and not taken as what is left of the $2.8B insured loss. | The insured loss and the settlements are large rounded sums. What is left between them says nothing about a small part. | Leave the cargo out and count only the lawyers. | −$44.9M |
| Bridge and ship | The settlements with the state and the insurer, $2.6B together, do not set the value of the bridge. | They also cover tolls, the environment and other losses, and they are a compromise. | Use them. | +$790M |

## Lives and injuries

Deaths: 6 / 6 / 6 (low / central / high). CRS; road crew

Serious injuries: 1 / 1 / 1 (low / central / high). CRS

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The old bridge counts at the first estimate for a like replacement. The current estimate of $4.3B to $5.2B is for a larger bridge with protection against ships. Do not add the $2.8B insured figure to the replacement cost. Drivers' extra time is shown beside the loss.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Howden Re](https://www.howdenre.com/news-insights/baltimore-bridge-settlement-what-28-billion-loss-means-marine-reinsurance-market) | insured | USD 2,800,000,000 (2026) | Includes the $2.5B Maryland bridge insurer settlement framework. |
| [Maryland DOT](https://mdot.maryland.gov/tso/pages/newsroomdetails.aspx?PageId=38&newsId=1022) | direct_damage | USD 4,750,000,000 (2025) | Bridge replacement, open late 2030. |
| [CRS R48028](https://www.congress.gov/crs_external_products/R/PDF/R48028/R48028.5.pdf) | direct_damage | USD 1,800,000,000 (2024) | Original replacement estimate, May 2024. |
| [Nature Communications REMI model](https://www.nature.com/articles/s41467-025-64683-6) | gdp_output | USD 1,412,000,000 (2017) | 11-week closure, no-intervention worst case; authors say observed effects were far smaller. |
| [US Department of Justice](https://www.justice.gov/usao-md/pr/us-reaches-settlement-over-100m-civil-lawsuit-against-owner-and-operator-vessel) | response_cleanup | USD 101,980,000 (2024) | Federal response costs. |
| [New York State Bar Association](https://nysba.org/what-does-the-titanic-have-to-do-with-the-francis-scott-key-bridge-collapse) | direct_damage | USD 28,000,000 (2024) | Ship repair, owner's sworn estimate; salvage of $19.5M is extra. |
| [University of Maryland and Morgan State University, via Transport Topics](https://www.ttnews.com/articles/trucking-cost-rise-93m-bridge) | other | USD 92,800,000 (2024) | Extra operating cost of trucks for each year until the bridge reopens. |
| [Governing, traffic delay in the first six months](https://www.governing.com/infrastructure/6-months-after-key-bridge-collapse-and-baltimore-is-still-recovering) | other | USD 108,000,000 (2024) | Value of 2.6 million extra vehicle hours, April to September 2024. Mostly drivers' own time, shown beside the loss. |
