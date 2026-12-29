# American Airlines Flight 587

`american-587-2001` · transport · started 2001-11-12 · confidence medium

An Airbus A300 lost its tail fin after the co-pilot's rudder inputs in wake turbulence and crashed into a residential area.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $116M | $279M | $511M |
| Loss to society | $116M | $279M | $511M |
| Loss to those harmed, lives and injuries priced | $668M | $1.61B | $4.27B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Aircraft and houses: property_damage | 30.5 | 51.1 | 87.3 | 1 | calculated |
| 2 | Investigation and emergency response: response_cleanup | 10.8 | 22.2 | 51.6 | 1 | calculated |
| 3 | Payments to families: death_injury_compensation (beside the loss, not added) | 747.7 | 822.4 | 1,130.4 | 0 | adjusted |
| 4 | Lawyers and administration: legal_admin | 74.8 | 205.6 | 372.3 | 1 | calculated |

### 1. Aircraft and houses

Aircraft at market value: this type was worth $43.1 million at 5 years and $31.2 million at 10 (Aircraft Value Analysis Company, December 2002); this one was 13, and the straight line gives $24 million. Plus $4 million, our allowance for four houses destroyed and six damaged. Low is the standard for an estimate, 0.6 times. High is the insured property loss of $44 million (Swiss Re) plus the houses.

| | Formula | Gives | Stored, USD of 2001 |
|---|---|---|---|
| low | `(hull_value + houses) * range_estimate_low` | 16,836,000 | 16,800,000 |
| central | `hull_value + houses` | 28,060,000 | 28,100,000 |
| high | `insured_property + houses` | 48,000,000 | 48,000,000 |

To 2025 US dollars: multiply by 1.8182 (US consumer prices).

### 2. Investigation and emergency response

Accident investigation at the FAA average for a major accident, $3.3M in 2001 prices; low takes 0.6 times, high the older FAA figure, $8.4M. Clearing the site of a wide-body, $1.65M to $3.88M in 2012 prices (Cavka and Cokorilo 2012), central the middle. For rescue, identification and return of the dead we allow $10,000 a person in 2020 prices, $1.8M here (low 0.4, high 2.5 times). Fire service, police and clearing of streets in a city district are our allowance, $5M. No total was published.

| | Formula | Gives | Stored, USD of 2001 |
|---|---|---|---|
| low | `faa_major_2023 * cpi(2023, 2001) * range_estimate_low + site_low_2012 * cpi(2012, 2001) + people_on_board * cost_per_person_2020 * cpi(2020, 2001) * range_allowance_low + city_response * range_allowance_low` | 5,956,100 | 5,960,000 |
| central | `faa_major_2023 * cpi(2023, 2001) + mean(site_low_2012, site_high_2012) * cpi(2012, 2001) + people_on_board * cost_per_person_2020 * cpi(2020, 2001) + city_response` | 12,209,405 | 12,200,000 |
| high | `faa_older_2002 * cpi(2002, 2001) + site_high_2012 * cpi(2012, 2001) + people_on_board * cost_per_person_2020 * cpi(2020, 2001) * range_allowance_high + city_response * range_allowance_high` | 28,438,332 | 28,400,000 |

To 2025 US dollars: multiply by 1.8182 (US consumer prices).

### 3. Payments to families

A trade paper put the claims at $500M to $600M (Insurance Journal, December 2001); central is the middle. A lawyer for the families said ten years later that all suits were settled for more than $500M, which is the low value. High is the first forecast of $800M for everything, less the insured property loss of $44M.

| | Formula | Gives | Stored, USD of 2008 |
|---|---|---|---|
| low | `suits_settled` | 500,000,000 | 500,000,000 |
| central | `mean(claims_low, claims_high)` | 550,000,000 | 550,000,000 |
| high | `first_forecast - insured_property` | 756,000,000 | 756,000,000 |

To 2025 US dollars: multiply by 1.4953 (US consumer prices).

### 4. Lawyers and administration

Lawyers and administration: 25 percent (10 to 33) of the payments to victims, the rate for injury suits in US courts.

| | Formula | Gives | Stored, USD of 2008 |
|---|---|---|---|
| low | `payments_low * legal_injury_low` | 50,000,000 | 50,000,000 |
| central | `payments_central * legal_injury_central` | 137,500,000 | 137,500,000 |
| high | `payments_high * legal_injury_high` | 249,480,000 | 249,000,000 |

To 2025 US dollars: multiply by 1.4953 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `value_5_years` | 43,100,000 | USD | [Aircraft Value Analysis Company, December 2002, via Aviation Strategy](https://www.aviationstrategy.aero/newsletter/Nov-2009/6/Jet-values-and-lease-rates) “A300B4-600R (HGW) \| 43.1 \| 31.2” Aircraft of this type at that age. |
| `value_10_years` | 31,200,000 | USD | [Aircraft Value Analysis Company, via Aviation Strategy, 2002](https://www.aviationstrategy.aero/newsletter/Nov-2009/6/Jet-values-and-lease-rates) “A300B4-600R (HGW) \| 43.1 \| 31.2” Aircraft of this type at that age. |
| `houses` | 4,000,000 | USD | **Our judgement.** Our allowance for four houses destroyed and six damaged. |
| `insured_property` | 44,000,000 | USD | [Swiss Re sigma 1/2002, 2002](https://reliefweb.int/attachments/f926e459-d02c-303c-9e3e-08c8200f3be9/DE1C8E3ADBE74F26C1256C24003D74BB-swissre-natural-2002.pdf) “American Airlines Airbus 300 crash shortly after take-off” Property only; liability is excluded by definition. The row gives 265 victims and an insured loss of 44 in millions of dollars. |
| `suits_settled` | 500,000,000 | USD | [CBS News and AP, lawyer for families, 2011](https://www.cbsnews.com/news/nyc-marks-10th-anniversary-of-flight-587-crash/) “undisclosed amounts that Pounian said totaled more than $500 million” Total of all settled suits according to a lawyer for the families; more than $500M. |
| `payments_central` | 550,000,000 | USD | `mean(claims_low, claims_high)` Payments, central case. |
| `payments_high` | 756,000,000 | USD | `first_forecast - insured_property` Payments, high case. |
| `age` | 13 | years | **Our judgement.** Delivered in 1988. |
| `hull_value` | 24,060,000 | USD | `value_10_years - (value_5_years - value_10_years) * (age - 10) / 5` Straight line through the two values, carried on to the age of the aircraft. |
| `faa_major_2023` | 5,616,743 | USD 2023 | [FAA benefit-cost guidance, accident investigation costs](https://www.faa.gov/regulations_policies/policy_guidance/benefit_cost/econ-value-section-8-accident-investigation-costs.pdf) “Major ... Total Public and Private Sector Accident Investigation Cost ($2023) $5,616,743” Average public and private cost of investigating a major accident. |
| `faa_older_2002` | 8,546,900 | USD 2002 | [Older FAA values, report by GRA, 2007](http://large.stanford.edu/courses/2025/ph240/ameglio1/docs/gra-oct07.pdf) Average cost of investigating a major accident in an earlier guide of the FAA. Used in the high case. |
| `people_on_board` | 265 | people | **Our judgement.** All on board and, where the crash killed people on the ground, those too. |
| `cost_per_person_2020` | 10,000 | USD 2020 a person | **Our judgement.** Allowance. Rescue, identification and return of the dead. The Dutch state spent about ten times that for each victim of flight MH17, which is an extreme case. |
| `site_low_2012` | 1,650,000 | USD 2012 | [Cavka and Cokorilo, 2012](http://ijtte.com/study/88/download/COST___BENEFIT_ASSESSMENT_OF_AIRCRAFT_SAFETY.html) Clearing the site of a wide-body, lower value. |
| `site_high_2012` | 3,880,000 | USD 2012 | [Cavka and Cokorilo, 2012](http://ijtte.com/study/88/download/COST___BENEFIT_ASSESSMENT_OF_AIRCRAFT_SAFETY.html) Clearing the site of a wide-body, higher value. |
| `city_response` | 5,000,000 | USD | **Our judgement.** Allowance. Fire service, police and street works in a city district: about 1,000 people for ten days at $500 a day. |
| `claims_low` | 500,000,000 | USD | [Insurance Journal, December 2001](https://www.insurancejournal.com/magazines/mag-features/2001/12/03/18411.htm) “the claims will total between $500 and $600 million” |
| `claims_high` | 600,000,000 | USD | [Insurance Journal, December 2001](https://www.insurancejournal.com/magazines/mag-features/2001/12/03/18411.htm) “the claims will total between $500 and $600 million” |
| `first_forecast` | 800,000,000 | USD | [Insurance Journal, 13 November 2001](https://www.insurancejournal.com/news/international/2001/11/13/13261.htm) “claims totaling between $600 and $800 m” For everything, aircraft included. |
| `payments_low` | 500,000,000 | USD | `suits_settled` Payments, low case. |

Standard values from `data/cost_model.toml`: `legal_injury_central` = 0.25, `legal_injury_high` = 0.33, `legal_injury_low` = 0.1, `range_allowance_high` = 2.5, `range_allowance_low` = 0.4, `range_estimate_low` = 0.6.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| the whole record | No lost bookings are counted. | They cannot be told apart from the effect of the attacks two months earlier. |  |  |
| Aircraft and houses | Market value is used for the aircraft, not the $80M or $60M insured hull figures. | One method for the crash records: market value where known. | Use the insured property loss of $44M, which holds the insured value of the aircraft. | +$36.2M |

## Lives and injuries

Deaths: 265 / 265 / 265 (low / central / high). NTSB: 260 aboard and 5 on the ground.

Serious injuries: 0 / 0 / 0 (low / central / high). NTSB report AAR-04/04.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Lost bookings cannot be told apart from the effect of the attacks two months earlier, so none are counted.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Swiss Re sigma 1/2002](https://reliefweb.int/attachments/f926e459-d02c-303c-9e3e-08c8200f3be9/DE1C8E3ADBE74F26C1256C24003D74BB-swissre-natural-2002.pdf) | insured | USD 44,000,000 (2001) | Property only; liability is excluded by definition. The row gives 265 victims and an insured loss of 44 in millions of dollars. |
| [Insurance Journal, hull](https://www.insurancejournal.com/magazines/mag-features/2001/12/03/18411.htm) | insured | USD 80,000,000 (2001) | Hull insurance, early report. Another article in the same journal says about $60M. |
| [Insurance Journal, all claims](https://www.insurancejournal.com/magazines/mag-features/2001/12/03/18411.htm) | insured | USD 500,000,000 to 600,000,000 (2001) | Early forecast for hull and liability. |
| [CBS News and AP, lawyer for families](https://www.cbsnews.com/news/nyc-marks-10th-anniversary-of-flight-587-crash/) | settlement_compensation | USD 500,000,000 (2008) | Total of all settled suits according to a lawyer for the families; more than $500M. |
| [Aircraft Value Analysis Company, via Aviation Strategy](https://www.aviationstrategy.aero/newsletter/Nov-2009/6/Jet-values-and-lease-rates) | direct_damage | USD 31,200,000 (2002) | Market value of a ten-year-old Airbus A300-600R. A five-year-old one was worth $43.1 million. |
