# Air Algerie Flight 5017

`air-algerie-5017-2014` · transport · started 2014-07-24 · confidence low

A chartered MD-83 lost speed when iced engine sensors gave false readings, stalled and crashed in the desert.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $9.49M | $17.1M | $42M |
| Loss to society | $9.49M | $17.1M | $42M |
| Loss to those harmed, lives and injuries priced | $251M | $602M | $1.69B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Aircraft destroyed: property_damage | 1.1 | 1.9 | 5.4 | 1 | adopted |
| 2 | Search, site and investigation: response_cleanup | 8.2 | 14.5 | 32.6 | 1 | calculated |
| 3 | Payments to families: death_injury_compensation (beside the loss, not added) | 13.7 | 22.8 | 38.9 | 0 | adjusted |
| 4 | Lawyers and administration: legal_admin | 0.1 | 0.7 | 3.9 | 1 | calculated |

### 1. Aircraft destroyed

A 20-year-old aircraft of this type was worth $1.4M in 2012 (Aircraft Value Analysis Company); this one was 18, near enough to take the value as it is. No insured value was found. Low is the standard for an estimate, 0.6 times. High is $4M, the asking price quoted elsewhere for used ones.

| | Formula | Gives | Stored, USD of 2014 |
|---|---|---|---|
| low | `value_20_years_2012 * range_estimate_low` | 840,000 | 840,000 |
| central | `value_20_years_2012` | 1,400,000 | 1,400,000 |
| high | `asking_price` | 4,000,000 | 4,000,000 |

To 2025 US dollars: multiply by 1.3599 (US consumer prices).

### 2. Search, site and investigation

Accident investigation at the FAA average for a major accident, $4.4M in 2014 prices; low takes 0.6 times, high the older FAA figure, $11.2M. Clearing the site of a narrow-body, $0.97M to $1.79M in 2012 prices (Cavka and Cokorilo 2012), central the middle. For rescue, identification and return of the dead we allow $10,000 a person in 2020 prices, $1.1M here (low 0.4, high 2.5 times). About 330 soldiers held a remote site and carried investigators and remains by air; their cost is our allowance of $3M (low 0.4, high 2.5 times). Taking relatives to the site cost EUR 0.6M.

| | Formula | Gives | Stored, USD of 2014 |
|---|---|---|---|
| low | `faa_major_2023 * cpi(2023, 2014) * range_estimate_low + site_low_2012 * cpi(2012, 2014) + people_on_board * cost_per_person_2020 * cpi(2020, 2014) * range_allowance_low + soldiers * range_allowance_low + relatives_trip_eur / fx("EUR", 2014)` | 6,040,031 | 6,040,000 |
| central | `faa_major_2023 * cpi(2023, 2014) + mean(site_low_2012, site_high_2012) * cpi(2012, 2014) + people_on_board * cost_per_person_2020 * cpi(2020, 2014) + soldiers + relatives_trip_eur / fx("EUR", 2014)` | 10,644,975 | 10,640,000 |
| high | `faa_older_2002 * cpi(2002, 2014) + site_high_2012 * cpi(2012, 2014) + people_on_board * cost_per_person_2020 * cpi(2020, 2014) * range_allowance_high + soldiers * range_allowance_high + relatives_trip_eur / fx("EUR", 2014)` | 24,044,124 | 24,000,000 |

To 2025 US dollars: multiply by 1.3599 (US consumer prices).

### 3. Payments to families

Experts expected $140,000 to $150,000 a passenger; central takes the middle for all 116 on board. What was paid is not public. Low and high are the standard range for an estimate (0.6 and 1.7 times).

| | Formula | Gives | Stored, USD of 2014 |
|---|---|---|---|
| low | `(mean(per_passenger_low, per_passenger_high) * people_aboard) * range_estimate_low` | 10,092,000 | 10,100,000 |
| central | `mean(per_passenger_low, per_passenger_high) * people_aboard` | 16,820,000 | 16,800,000 |
| high | `(mean(per_passenger_low, per_passenger_high) * people_aboard) * range_estimate_high` | 28,594,000 | 28,600,000 |

To 2025 US dollars: multiply by 1.3599 (US consumer prices).

### 4. Lawyers and administration

Lawyers and administration: 3 percent (1 to 10) of the payments to victims, the rate for settlements outside US injury suits.

| | Formula | Gives | Stored, USD of 2014 |
|---|---|---|---|
| low | `payments_low * legal_other_low` | 100,920 | 101,000 |
| central | `payments_central * legal_other_central` | 504,600 | 505,000 |
| high | `payments_high * legal_other_high` | 2,859,400 | 2,860,000 |

To 2025 US dollars: multiply by 1.3599 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `value_20_years_2012` | 1,400,000 | USD | [Aircraft Value Analysis Company, MD-83, 2012](https://aviationstrategy.aero/newsletter/Nov-2012/2/Jet-values-and-lease-rates) “MD-83 \| 1.4” Market value of a 20-year-old aircraft of this type; this one was 18. |
| `payments_low` | 10,092,000 | USD | `(mean(per_passenger_low, per_passenger_high) * people_aboard) * range_estimate_low` Payments, low case. |
| `per_passenger_low` | 140,000 | USD a person | [El Khabar, via Algerie360, 2014](https://www.algerie360.com/crash-vol-ah-5017-un-milliard-de-dollars-pour-lindemnisation-des-victimes/) “varie entre 140.000 à 150.000 dollars” An expert expectation, not a payment. |
| `per_passenger_high` | 150,000 | USD a person | [El Khabar, via Algerie360, 2014](https://www.algerie360.com/crash-vol-ah-5017-un-milliard-de-dollars-pour-lindemnisation-des-victimes/) “varie entre 140.000 à 150.000 dollars” |
| `people_aboard` | 116 | people | **Our judgement.** All aboard, 110 passengers and 6 crew, though the source speaks of passengers. |
| `payments_high` | 28,594,000 | USD | `(mean(per_passenger_low, per_passenger_high) * people_aboard) * range_estimate_high` Payments, high case. |
| `asking_price` | 4,000,000 | USD | **Our judgement.** Lower end of asking prices quoted elsewhere for this type, as given in the basis. No page kept. |
| `faa_major_2023` | 5,616,743 | USD 2023 | [FAA benefit-cost guidance, accident investigation costs](https://www.faa.gov/regulations_policies/policy_guidance/benefit_cost/econ-value-section-8-accident-investigation-costs.pdf) “Major ... Total Public and Private Sector Accident Investigation Cost ($2023) $5,616,743” Average public and private cost of investigating a major accident. |
| `faa_older_2002` | 8,546,900 | USD 2002 | [Older FAA values, report by GRA, 2007](http://large.stanford.edu/courses/2025/ph240/ameglio1/docs/gra-oct07.pdf) Average cost of investigating a major accident in an earlier guide of the FAA. Used in the high case. |
| `people_on_board` | 116 | people | **Our judgement.** All on board and, where the crash killed people on the ground, those too. |
| `cost_per_person_2020` | 10,000 | USD 2020 a person | **Our judgement.** Allowance. Rescue, identification and return of the dead. The Dutch state spent about ten times that for each victim of flight MH17, which is an extreme case. |
| `site_low_2012` | 970,000 | USD 2012 | [Cavka and Cokorilo, 2012](http://ijtte.com/study/88/download/COST___BENEFIT_ASSESSMENT_OF_AIRCRAFT_SAFETY.html) Clearing the site of a narrow-body, lower value. |
| `site_high_2012` | 1,790,000 | USD 2012 | [Cavka and Cokorilo, 2012](http://ijtte.com/study/88/download/COST___BENEFIT_ASSESSMENT_OF_AIRCRAFT_SAFETY.html) Clearing the site of a narrow-body, higher value. |
| `soldiers` | 3,000,000 | USD | **Our judgement.** Allowance. About 330 soldiers for a few weeks at a remote site in the desert, with flights for investigators and remains. |
| `relatives_trip_eur` | 600,000 | EUR | Cost of taking relatives to the site, as given in the basis (no link kept) No page kept. |
| `payments_central` | 16,820,000 | USD | `mean(per_passenger_low, per_passenger_high) * people_aboard` Payments, central case. |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01, `range_allowance_high` = 2.5, `range_allowance_low` = 0.4, `range_estimate_high` = 1.7, `range_estimate_low` = 0.6.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Payments to families | The press headline of $1bn compensation is not used. | It does not fit the $140,000 to $150,000 per passenger in the same article. |  |  |

## Lives and injuries

Deaths: 116 / 116 / 116 (low / central / high). All aboard: 110 passengers and 6 crew (Mali and French final report).

Serious injuries: 0 / 0 / 0 (low / central / high). No survivors.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Drawn at position 40 of 46 passenger airliner crashes with 100 or more deaths since 2000 in EM-DAT. A press headline of one billion dollars for compensation does not fit the $140,000 to $150,000 per passenger in the same article. A later criminal fine is left out.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Aircraft Value Analysis Company, MD-83](https://aviationstrategy.aero/newsletter/Nov-2012/2/Jet-values-and-lease-rates) | direct_damage | USD 1,400,000 (2012) | Market value of a 20-year-old aircraft of this type; this one was 18. |
| [Forecast International, MD-83](https://www.forecastinternational.com/archive/disp_pdf.cfm?DACH_RECNO=1332) | direct_damage | USD 4,000,000 to 11,000,000 (2012) | Price range for used aircraft of this type; the year of the prices is not certain. |
| [Air Journal](https://www.air-journal.fr/2016-07-26-crash-dair-algerie-pilotes-mal-formes-et-surfacturation-5166735.html) | response_cleanup | EUR 600,000 (2014) | Taking relatives to the site; billed by France to the airline. |
| [El Khabar, via Algerie360](https://www.algerie360.com/crash-vol-ah-5017-un-milliard-de-dollars-pour-lindemnisation-des-victimes/) | settlement_compensation | USD 16,240,000 to 17,400,000 (2014) | Our multiplication: $140,000 to $150,000, an expert expectation, for each of 116 people. |
