# Space Shuttle Columbia

`columbia-2003` · transport · started 2003-02-01 · confidence low

Foam damage at launch caused break-up on re-entry.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $1.7B | $8.68B | $10.6B |
| Loss to society | $1.7B | $8.68B | $10.6B |
| Loss to those harmed, lives and injuries priced | $1.72B | $8.73B | $10.7B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Orbiter: property_damage | 1,436.5 | 4,278.4 | 5,950.1 | 1 | adjusted |
| 2 | Debris search and inquiry: response_cleanup | 267.8 | 656.3 | 875.0 | 1 | calculated |
| 3 | Repair of tank foam and heat shield: response_cleanup | 0.0 | 3,749.8 | 3,749.8 | 1 | adjusted |
| 4 | Fleet standing still for 29 months: business_interruption | not measured | not measured | not measured | 1 |  |

### 1. Orbiter

A new orbiter cost $2.1B in 1987. Columbia had flown 28 of its 100 design flights, so central takes 72 percent. Low takes the 7 years left before the fleet retired out of 29 years of service, 24 percent. High is the full price. It was not replaced.

| | Formula | Gives | Stored, USD of 1987 |
|---|---|---|---|
| low | `orbiter_new * years_left / years_service` | 506,896,552 | 507,000,000 |
| central | `orbiter_new * (1 - flights_done / design_flights)` | 1,512,000,000 | 1,510,000,000 |
| high | `orbiter_new` | 2,100,000,000 | 2,100,000,000 |

To 2025 US dollars: multiply by 2.8334 (US consumer prices).

### 2. Debris search and inquiry

Search for debris $302M (Federal Emergency Management Agency estimate), investigation $50M, NASA's own recovery cost $23M. Low is the Forest Service search alone. High is a press total of $500M, which includes regular wages.

| | Formula | Gives | Stored, USD of 2003 |
|---|---|---|---|
| low | `search_forest` | 151,900,000 | 153,000,000 |
| central | `search_fema + inquiry + nasa_recovery` | 375,000,000 | 375,000,000 |
| high | `press_total` | 500,000,000 | 500,000,000 |

To 2025 US dollars: multiply by 1.7501 (US consumer prices).

### 3. Repair of tank foam and heat shield

Repair of the faulty tank foam and heat shield before the fleet flew again: just over $2.2B (Government Accountability Office 2004). It counts as repair of a defective product. Low is zero, for the view that it was an improvement.

| | Formula | Gives | Stored, USD of 2004 |
|---|---|---|---|
| low | `0` | 0 | 0 |
| central | `return_to_flight` | 2,217,000,000 | 2,200,000,000 |
| high | `return_to_flight` | 2,217,000,000 | 2,200,000,000 |

To 2025 US dollars: multiply by 1.7045 (US consumer prices).

### 4. Fleet standing still for 29 months

The fleet stood still for 29 months while most of its fixed cost went on. Nobody has measured the value of the lost flights and research.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `orbiter_new` | 2,100,000,000 | USD | [NASA, Aeronautics and Space Report](https://www.nasa.gov/wp-content/uploads/2023/01/presrep2003.pdf) “Includes $2.1 billion for replacement of Space Shuttle Challenger in 1987.” Price of the orbiter that replaced Challenger. Columbia was not replaced. |
| `flights_done` | 28 | flights | [US Congress, joint hearing on the Columbia accident, February 2003](https://www.govinfo.gov/content/pkg/CHRG-108jhrg85090/html/CHRG-108jhrg85090.htm) “having flown 28 successful missions, or just over a quarter of its certified life of a hundred flights” The last flight, on which it was lost, was its 28th. |
| `design_flights` | 100 | flights | [US Congress, joint hearing on the Columbia accident, February 2003](https://www.govinfo.gov/content/pkg/CHRG-108jhrg85090/html/CHRG-108jhrg85090.htm) “just over a quarter of its certified life of a hundred flights” |
| `years_left` | 7 | years | **Our judgement.** From 2003 to the planned end of the fleet in 2010. |
| `years_service` | 29 | years | **Our judgement.** From the first flight in 1981 to 2010. |
| `search_forest` | 151,900,000 | USD | [US Department of Homeland Security, Inspector General](https://www.oig.dhs.gov/sites/default/files/assets/GrantReports/OIG_DD-05-05.pdf) “obligated funds totaling $151.9 million from FEMA Region VI” Forest Service part of the search. |
| `search_fema` | 302,000,000 | USD | [Los Angeles Times, via spacetoday.net, 2003](https://www.spacetoday.net/Summary/1560) “$302 million the Federal Emergency Management Agency (FEMA) estimates the hunt for shuttle debris will cost” |
| `inquiry` | 50,000,000 | USD | [Los Angeles Times, via spacetoday.net, 2003](https://www.spacetoday.net/Summary/1560) “$50 million appropriated by Congress for the investigation” |
| `nasa_recovery` | 23,000,000 | USD | [NASA, performance and accountability report 2003](https://nasa.gov/wp-content/uploads/2023/10/fy-2003-performance-and-accountability-report.pdf) “NASA incurred approximately $23 million in recovery costs through the end of FY 2003” |
| `press_total` | 500,000,000 | USD | [Los Angeles Times, via spacetoday.net, 2003](https://www.spacetoday.net/Summary/1560) “could reach $500 million” Includes about $150M of regular wages. |
| `return_to_flight` | 2,217,000,000 | USD | [US Government Accountability Office, GAO-05-34](https://www.gao.gov/assets/gao-05-34.pdf) “NASA currently estimates return to flight costs will exceed $2 billion” Total of the table in the report. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Orbiter | The orbiter counts at the share of its design flights still left. | Property counts at its value before the loss. | Count by years of service left. | −$2.85B |
| Orbiter | The price of the orbiter built after Challenger stands for its value. | Columbia was not replaced, so it has no price of its own. |  |  |
| Repair of tank foam and heat shield | The $2.2B counts as repair of a defective product. | The tank and the heat shield were faulty. | Treat it as an improvement. The total would be about $4.9B in 2025 prices. | −$3.78B |
| Debris search and inquiry | Regular wages of about $150M are left out of the central case. | They would have been paid without the accident. | Include them. | +$263M |
| Fleet standing still for 29 months | The row is left blank, so the total is a floor. | Nobody has measured it. |  |  |

## Lives and injuries

Deaths: 7 / 9 / 9 (low / central / high). Seven crew, and two people killed when a helicopter searching for debris crashed in March 2003 (US Senate Commerce Committee). Low is the crew alone.

Serious injuries: not known (low / central / high). Three others were injured in the helicopter crash; severity not sourced.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Repair of the faulty tank and heat shield is counted as repair of a defective product. Without it the loss is about $4.9B. The cost of a fleet standing still for 29 months is not measured, so the total is a floor.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [NASA FY2003 report](https://nasa.gov/wp-content/uploads/2023/10/fy-2003-performance-and-accountability-report.pdf) | response_cleanup | USD 23,000,000 (2003) | NASA recovery only. |
| [GAO-05-34](https://www.gao.gov/assets/gao-05-34.pdf) | mitigation_post | USD 2,200,000,000 (2004) | Return to flight; table totals $2,217M. |
| [NASA report (Challenger replacement, used as proxy)](https://www.nasa.gov/wp-content/uploads/2023/01/presrep2003.pdf) | other | USD 2,100,000,000 (1987) | Proxy for orbiter value; no replacement was built. |
| [Los Angeles Times, via spacetoday.net](https://www.spacetoday.net/Summary/1560) | response_cleanup | USD 500,000,000 (2003) | Search and investigation, with regular wages. Includes $302M of search cost. |
| [US Department of Homeland Security Inspector General](https://www.oig.dhs.gov/sites/default/files/assets/GrantReports/OIG_DD-05-05.pdf) | response_cleanup | USD 151,900,000 (2003) | Forest Service part of the search. |
