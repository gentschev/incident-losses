# Merrimack Valley gas explosions

`merrimack-valley-gas-2018` · industrial · started 2018-09-13 · confidence high

A main replacement job left pressure sensors on a disconnected pipe, over-pressurising the system and causing fires across three towns.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $1.57B | $1.82B | $2.2B |
| Loss to society | $1.57B | $1.82B | $2.2B |
| Loss to those harmed, lives and injuries priced | $1.57B | $1.84B | $2.24B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Damaged homes, streets, heaters and lost sales: property_damage | 907.9 | 1,059.1 | 1,244.2 | 1 | adjusted |
| 2 | New gas pipes: property_damage | 97.5 | 162.4 | 324.9 | 1 | adjusted |
| 3 | Other incident expenses of the company: response_cleanup | 541.5 | 547.8 | 554.1 | 1 | adopted |
| 4 | Lawyers of residents: legal_admin | 22.0 | 55.2 | 72.8 | 1 | calculated |
| 5 | Payments for injury, death and distress: death_injury_compensation (beside the loss, not added) | 52.1 | 131.0 | 326.2 | 0 | assumed |

### 1. Damaged homes, streets, heaters and lost sales

Third-party claims of $1,041M (NiSource 10-K 2019) less the $53M criminal fine, about $104M for injury and distress and $44M for lawyers. What is left paid for damaged homes and streets, new heaters and stoves, lost sales of shops and help from other gas companies. It includes $80M paid to Lawrence, Andover and North Andover, $57.1M of it for roads. The parts are not published. Low takes off the whole class settlement and 2.5 times the injury payments. High takes off only the fine.

| | Formula | Gives | Stored, USD of 2019 |
|---|---|---|---|
| low | `claims_total - fine - class_settlement - range_allowance_high * injury_settlements - legal_injury_central * (class_settlement + injury_settlements)` | 721,219,884 | 721,000,000 |
| central | `claims_total - fine - injury_payments - legal_injury_central * (class_settlement + injury_settlements)` | 840,719,884 | 841,000,000 |
| high | `claims_total - fine` | 987,969,884 | 988,000,000 |

To 2025 US dollars: multiply by 1.2593 (US consumer prices).

### 2. New gas pipes

New gas pipes cost $258M. The old low-pressure pipes were due for replacement, so central takes half for their age. High takes nothing off. Low is 0.6 times the central amount.

| | Formula | Gives | Stored, USD of 2019 |
|---|---|---|---|
| low | `pipes_cost * pipes_share * range_estimate_low` | 77,400,000 | 77,400,000 |
| central | `pipes_cost * pipes_share` | 129,000,000 | 129,000,000 |
| high | `pipes_cost` | 258,000,000 | 258,000,000 |

To 2025 US dollars: multiply by 1.2593 (US consumer prices).

### 3. Other incident expenses of the company

Other incident expenses of the gas company, including its lawyers.

| | Formula | Gives | Stored, USD of 2019 |
|---|---|---|---|
| low | `other_low` | 430,000,000 | 430,000,000 |
| central | `mean(other_low, other_high)` | 435,000,000 | 435,000,000 |
| high | `other_high` | 440,000,000 | 440,000,000 |

To 2025 US dollars: multiply by 1.2593 (US consumer prices).

### 4. Lawyers of residents

A quarter (10 to 33 percent) of the $143M class settlement and about $32M of injury settlements.

| | Formula | Gives | Stored, USD of 2019 |
|---|---|---|---|
| low | `legal_injury_low * (class_settlement + injury_settlements)` | 17,500,000 | 17,500,000 |
| central | `legal_injury_central * (class_settlement + injury_settlements)` | 43,750,000 | 43,800,000 |
| high | `legal_injury_high * (class_settlement + injury_settlements)` | 57,750,000 | 57,800,000 |

To 2025 US dollars: multiply by 1.2593 (US consumer prices).

### 5. Payments for injury, death and distress

Half of the $143M class settlement for distress, plus $32M for one death ($10M) and 22 people taken to hospital ($1M each). The company does not publish either part, so both are assumed and the range is wide.

| | Formula | Gives | Stored, USD of 2019 |
|---|---|---|---|
| low | `injury_payments * range_allowance_low` | 41,400,000 | 41,400,000 |
| central | `injury_payments` | 103,500,000 | 104,000,000 |
| high | `injury_payments * range_allowance_high` | 258,750,000 | 259,000,000 |

To 2025 US dollars: multiply by 1.2593 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `claims_total` | 1,041,000,000 | USD | [NiSource, Form 10-K 2019](https://www.sec.gov/Archives/edgar/data/1111711/000111171120000013/ni-20191231x10k.htm) “we have recorded expenses of approximately $1,041 million for third-party claims and fines, penalties and settlements” |
| `fine` | 53,030,116 | USD | [US Department of Justice, District of Massachusetts](https://www.justice.gov/usao-ma/victim-and-witness-assistance-program/united-states-v-bay-state-gas-company-dba-columbia-gas-massachusetts) “to pay a criminal fine of $53,030,116” |
| `class_settlement` | 143,000,000 | USD | [NiSource, Form 10-K 2019](https://www.sec.gov/Archives/edgar/data/1111711/000111171120000013/ni-20191231x10k.htm) “agreed to pay $143 million into a settlement fund to compensate the settlement class” Does not cover bodily injury and death. |
| `distress_share` | 0.5 | share | **Our judgement.** Half of the class settlement is taken as distress. The company does not publish the split. |
| `pipes_cost` | 258,000,000 | USD | [NiSource, Form 10-K 2019](https://www.sec.gov/Archives/edgar/data/1111711/000111171120000013/ni-20191231x10k.htm) “we have invested approximately $258 million of capital spend for the pipeline replacement” |
| `pipes_share` | 0.5 | share | **Our judgement.** The old low-pressure pipes were due for replacement, so half is taken off for their age. The half is ours. |
| `other_low` | 430,000,000 | USD | [NiSource, results for the third quarter of 2019](https://www.sec.gov/Archives/edgar/data/1111711/000111171119000038/ni-ex9912019930.htm) “Other Expenses \| $430 - $440” Includes its own lawyers. |
| `other_high` | 440,000,000 | USD | [NiSource, results for the third quarter of 2019](https://www.sec.gov/Archives/edgar/data/1111711/000111171119000038/ni-ex9912019930.htm) |
| `death_payment` | 10,000,000 | USD | **Our judgement.** Allowance. A typical US settlement for one death in a gas explosion. After the San Bruno explosion of 2010 the gas company paid $565M for 8 deaths, dozens of injuries and 38 destroyed homes (https://www.cbsnews.com/sanfrancisco/news/pge-to-pay-565m-in-settlements-over-san-bruno-pipeline-explosion). |
| `hospital` | 22 | people | [National Transportation Safety Board, report PAR-19/02](https://www.ntsb.gov/investigations/accidentreports/reports/par1902.pdf) 22 people taken to hospital, including 3 firefighters. |
| `injury_payment` | 1,000,000 | USD a person | **Our judgement.** Allowance. Most of the 22 had minor injuries, a few had severe ones. |
| `injury_settlements` | 32,000,000 | USD | `death_payment + hospital * injury_payment` Settlements for bodily injury and death, which the class settlement does not cover. |
| `injury_payments` | 103,500,000 | USD | `distress_share * class_settlement + injury_settlements`  |

Standard values from `data/cost_model.toml`: `legal_injury_central` = 0.25, `legal_injury_high` = 0.33, `legal_injury_low` = 0.1, `range_allowance_high` = 2.5, `range_allowance_low` = 0.4, `range_estimate_low` = 0.6.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Payments for injury, death and distress | $32M is assumed for one death and 22 people taken to hospital. | The company settled with the family and with injured people for amounts that are not public. | Count no settlements outside the class settlement. | +$40.3M |
| Damaged homes, streets, heaters and lost sales | The $80M paid to three towns counts as damage. | It paid for roads ($57.1M), expenses of the towns and their claims (https://www.nbcboston.com/news/local/merrimack-valley-officials-reveal-details-of-settlement-over-explosions/66180). It is inside the $1,041M. |  |  |
| Damaged homes, streets, heaters and lost sales | What is left of the claims after fine, injury and lawyers counts as damage. | The company does not publish the parts. | Take off only the distress part of the class settlement and its lawyers. | +$40.3M |
| New gas pipes | Half of the cost of new pipes counts. | The old pipes were due for replacement. | Count all of it. | +$162M |
| Payments for injury, death and distress | Half of the class settlement is distress. | It covers homes, businesses and distress, and no split was published. | Count a quarter. | not worked out |

## Lives and injuries

Deaths: 1 / 1 / 1 (low / central / high). Patch

Serious injuries: 2 / 22 / 22 (low / central / high). 22 people taken to hospital, including 3 firefighters (National Transportation Safety Board). Low: two with serious injuries named in the report.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The gas company does not publish how much of its $1.0B of claims was for injury and distress, so that split is assumed.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [NiSource Q3 2019 results (SEC)](https://www.sec.gov/Archives/edgar/data/1111711/000111171119000038/ni-ex9912019930.htm) | total_economic | USD 1,680,000,000 to 1,720,000,000 (2019) | Third-party claims 995-1,020M, other expenses 430-440M, pipe replacement 255-260M |
| [Patch (NiSource)](https://patch.com/massachusetts/northandover/utility-pace-complete-gas-disaster-repairs-mid-september) | total_economic | USD 1,660,000,000 (2019) | Claims and response, excludes pipeline replacement; $1.1B insured. |
| [NiSource, Form 10-K 2019](https://www.sec.gov/Archives/edgar/data/1111711/000111171120000013/ni-20191231x10k.htm) | other | USD 1,041,000,000 (2019) | Third-party claims, fines and settlements only. |
