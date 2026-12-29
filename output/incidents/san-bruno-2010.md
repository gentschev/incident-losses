# San Bruno gas transmission pipeline explosion

`san-bruno-2010` · industrial · started 2010-09-09 · confidence medium

A defective pipe weld ruptured under a residential neighbourhood.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $270M | $375M | $736M |
| Loss to society | $270M | $375M | $736M |
| Loss to those harmed, lives and injuries priced | $295M | $435M | $925M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Homes, vehicles, streets and the pipe: property_damage | 68.7 | 114.4 | 324.8 | 1 | calculated |
| 2 | Community support and response: response_cleanup | 74.4 | 93.0 | 116.3 | 1 | adopted |
| 3 | Payments for deaths and injuries: death_injury_compensation (beside the loss, not added) | 400.8 | 667.5 | 771.1 | 0 | adjusted |
| 4 | Legal cost of the injury claims: legal_admin | 127.1 | 167.2 | 294.4 | 1 | calculated |

### 1. Homes, vehicles, streets and the pipe

38 homes destroyed at $500,000 with contents and without land = $19.0M; 17 badly damaged at $150,000 = $2.6M; 53 at $20,000 = $1.1M; 74 vehicles at $15,000 = $1.1M; streets and utilities $40M of the $50M city trust, because it also renewed old pipes; pipe repair and gas $13.8M (NTSB). The unit costs are our assumptions. Low is the standard range for an estimate built from counts. High is the $220M in PHMSA's record, which equals PG&E's 2010 provision for all third-party claims, injuries included.

| | Formula | Gives | Stored, USD of 2010 |
|---|---|---|---|
| low | `(homes_destroyed*cost_destroyed+homes_badly_damaged*cost_badly_damaged+homes_lightly_damaged*cost_lightly_damaged+vehicles*cost_vehicle+city_trust-renewal_part+pipe_and_gas)*range_estimate_low` | 46,489,800 | 46,500,000 |
| central | `homes_destroyed*cost_destroyed+homes_badly_damaged*cost_badly_damaged+homes_lightly_damaged*cost_lightly_damaged+vehicles*cost_vehicle+city_trust-renewal_part+pipe_and_gas` | 77,483,000 | 77,500,000 |
| high | `phmsa_damage` | 220,000,000 | 220,000,000 |

To 2025 US dollars: multiply by 1.4764 (US consumer prices).

### 2. Community support and response

PG&E's direct costs in 2010 for support and response, $63M. They include some inspection of other pipelines, which does not belong here, and leave out what the city and the state spent. Low and high are the standard range for a booked cost.

| | Formula | Gives | Stored, USD of 2010 |
|---|---|---|---|
| low | `response_costs*range_reported_low` | 50,400,000 | 50,400,000 |
| central | `response_costs` | 63,000,000 | 63,000,000 |
| high | `response_costs*range_reported_high` | 78,750,000 | 78,800,000 |

To 2025 US dollars: multiply by 1.4764 (US consumer prices).

### 3. Payments for deaths and injuries

$558M paid for third-party claims (PG&E, annual report 2015, via Wikipedia) less about $75M for homes, vehicles and the city trust. The split was not published. Low is the standard range for an estimate, high is the whole total.

| | Formula | Gives | Stored, USD of 2013 |
|---|---|---|---|
| low | `(claims_total-homes_and_trust)*range_estimate_low` | 289,800,000 | 290,000,000 |
| central | `claims_total-homes_and_trust` | 483,000,000 | 483,000,000 |
| high | `claims_total` | 558,000,000 | 558,000,000 |

To 2025 US dollars: multiply by 1.3820 (US consumer prices).

### 4. Legal cost of the injury claims

Rule of this data set: 25 percent of the $483M paid for deaths and injuries, which stands for the lawyers of both sides. Low is PG&E's own legal cost of $92M alone (annual report 2015, via Wikipedia). High adds the $92M to the 25 percent, as if the rule covered only the lawyers of the victims. Legal cost of the $1.6B regulatory penalty is not added.

| | Formula | Gives | Stored, USD of 2013 |
|---|---|---|---|
| low | `company_legal` | 92,000,000 | 92,000,000 |
| central | `(claims_total-homes_and_trust)*legal_injury_central` | 120,750,000 | 121,000,000 |
| high | `(claims_total-homes_and_trust)*legal_injury_central+company_legal` | 212,750,000 | 213,000,000 |

To 2025 US dollars: multiply by 1.3820 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `homes_destroyed` | 38 | homes | [US National Transportation Safety Board, report PAR-11/01](https://www.ntsb.gov/investigations/accidentreports/reports/par1101.pdf) “38 of which were destroyed, 17 of which received severe-to-moderate damage, and 53 of which received minor damage” |
| `homes_badly_damaged` | 17 | homes | [US National Transportation Safety Board, report PAR-11/01](https://www.ntsb.gov/investigations/accidentreports/reports/par1101.pdf) “38 of which were destroyed, 17 of which received severe-to-moderate damage, and 53 of which received minor damage” |
| `homes_lightly_damaged` | 53 | homes | [US National Transportation Safety Board, report PAR-11/01](https://www.ntsb.gov/investigations/accidentreports/reports/par1101.pdf) “38 of which were destroyed, 17 of which received severe-to-moderate damage, and 53 of which received minor damage” |
| `vehicles` | 74 | vehicles | [US National Transportation Safety Board, report PAR-11/01](https://www.ntsb.gov/investigations/accidentreports/reports/par1101.pdf) “74 vehicles were damaged or destroyed” |
| `cost_destroyed` | 500,000 | USD | **Our judgement.** Per home, with contents and without land. Our assumption, without a source. |
| `cost_badly_damaged` | 150,000 | USD | **Our judgement.** Per home. Our assumption, without a source. |
| `cost_lightly_damaged` | 20,000 | USD | **Our judgement.** Per home. Our assumption, without a source. |
| `cost_vehicle` | 15,000 | USD | **Our judgement.** Per vehicle. Our assumption, without a source. |
| `city_trust` | 50,000,000 | USD | [City of San Bruno, information kiosk](https://www.sanbrunokiosk.com/4-rebuilding) “PG&E committed $50,000,000 for reimbursement of expenses incurred by the City related to the rebuild and recovery” |
| `renewal_part` | 10,000,000 | USD | **Our judgement.** The city trust also paid for renewing old pipes. The basis counts $40 million of the $50 million. The split is ours. |
| `pipe_and_gas` | 13,763,000 | USD | [US National Transportation Safety Board, report PAR-11/01](https://www.ntsb.gov/investigations/accidentreports/reports/par1101.pdf) “the cost to repair the pipeline was about $13,500,000, and the loss of natural gas accounted for $263,000” |
| `phmsa_damage` | 220,000,000 | USD | [US pipeline regulator (PHMSA)](https://www.phmsa.dot.gov/safety-awareness/pipeline/pacific-gas-electric-pipeline-rupture-san-bruno-ca) “$220 million” Equal to the company's 2010 provision for all third-party claims, injuries included. |
| `response_costs` | 63,000,000 | USD | [PG&E, 2010 results](https://www.sec.gov/Archives/edgar/data/75488/000100498011000007/ex9901.htm) “an additional $63 million in direct costs incurred in the third and fourth quarters for providing immediate support to the San Bruno community” Includes checks of other pipelines. |
| `homes_and_trust` | 75,000,000 | USD | **Our judgement.** Homes and vehicles (about $24 million) and the city trust ($50 million) are inside the claims total. The split was not published. |
| `claims_total` | 558,000,000 | USD | [Wikipedia, San Bruno pipeline explosion](https://en.wikipedia.org/wiki/San_Bruno_pipeline_explosion) “it had paid $558 million in third-party claims, and $92 million in legal costs” From PG&E's annual report for 2015. Final figure. In 2013 the company expected $565 million. |
| `company_legal` | 92,000,000 | USD | [Wikipedia, San Bruno pipeline explosion](https://en.wikipedia.org/wiki/San_Bruno_pipeline_explosion) “it had paid $558 million in third-party claims, and $92 million in legal costs” From PG&E's annual report for 2015. The company's own legal cost, without the lawyers of the victims. |

Standard values from `data/cost_model.toml`: `legal_injury_central` = 0.25, `range_estimate_low` = 0.6, `range_reported_high` = 1.25, `range_reported_low` = 0.8.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Homes, vehicles, streets and the pipe | Build the damage from counts and assumed unit costs | The official $220 million equals the company's provision for all claims, so it probably includes injuries. | Use the official figure | +$210M |
| Community support and response | Keep the full $63 million although it includes checks of other pipelines | The company does not split it. | Take out the checks of other pipelines *Disputed:* A reviewer would treat such safety work the same way as in other records, where it is taken out. | not worked out |

## Lives and injuries

Deaths: 8 / 8 / 8 (low / central / high). PHMSA

Serious injuries: 51 / 51 / 51 (low / central / high). in-patient hospitalisations

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Later pipeline testing, records work and penalties are excluded as mitigation or transfers; full multi-year cost not sourced.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [PHMSA](https://www.phmsa.dot.gov/safety-awareness/pipeline/pacific-gas-electric-pipeline-rupture-san-bruno-ca) | direct_damage | USD 220,000,000 (2011) | PG&E property damage estimate Equal to PG&E's provision for all third-party claims, so it probably includes injury claims. |
| [PG&E 2010 results (SEC)](https://www.sec.gov/Archives/edgar/data/75488/000100498011000007/ex9901.htm) | total_economic | USD 283,000,000 (2010) | First-year charge only: third-party claims 220M plus 63M direct costs |
| [AP](https://apnews.com/general-news-3ab3d1747b49486b852fadeff60bc52e) | settlement_compensation | USD 565,000,000 (2013) | Victim settlements and claims. |
| [CPUC](https://docs.cpuc.ca.gov/PublishedDocs/Efile/G000/M498/K053/498053503.PDF) | fine_penalty | USD 1,600,000,000 (2015) | CPUC penalty: $300M fine, $850M safety spend (mitigation), $400M refund, $50M remedies. |
| [NTSB PAR-11/01](https://www.ntsb.gov/investigations/accidentreports/reports/par1101.pdf) | direct_damage | USD 13,763,000 (2010) | Pipe repair $13.5M plus gas $0.263M; homes not included. |
| [City of San Bruno information kiosk](https://www.sanbrunokiosk.com/4-rebuilding) | direct_damage | USD 50,000,000 (2010) | Trust for city costs of rebuilding, including renewal of old pipes. |
| [PG&E third quarter 2010 release](https://investor.pgecorp.com/news-events/press-releases/press-release-details/2010/PGE-Corporation-Updates-Investors-On-San-Bruno-Pipeline-Tragedy-Issues-Third-Quarter-Results/default.aspx) | settlement_compensation | USD 220,000,000 to 400,000,000 (2010) | Provision for all third-party claims and the city fund; explains the $220M in the PHMSA record. |
