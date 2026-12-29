# Air France 447

`air-france-447-2009` · transport · started 2009-06-01 · confidence medium

Pitot icing, autopilot disconnect and crew mishandling; wreck found after two years.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $215M | $362M | $535M |
| Loss to society | $215M | $362M | $535M |
| Loss to those harmed, lives and injuries priced | $690M | $1.51B | $3.77B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Aircraft destroyed: property_damage | 70.5 | 117.5 | 139.6 | 1 | calculated |
| 2 | Search and recovery: response_cleanup | 139.0 | 217.3 | 272.1 | 1 | adjusted |
| 3 | Lost bookings, no figure: business_interruption | not measured | not measured | not measured | not known |  |
| 4 | Payments to families: death_injury_compensation (beside the loss, not added) | 535.8 | 893.5 | 1,233.5 | 0 | adjusted |
| 5 | Lawyers and administration: legal_admin | 5.4 | 26.8 | 123.3 | 1 | calculated |

### 1. Aircraft destroyed

Aircraft at market value: this type was worth $92.4 million new (2002) and $57.1 million at 10 years (2009, Aircraft Value Analysis Company); this one was four years old, about $78 million on a straight line. Low is the standard for an estimate, 0.6 times. High is the insured value, $93 million.

| | Formula | Gives | Stored, USD of 2009 |
|---|---|---|---|
| low | `(value_new_2002 - (value_new_2002 - value_10_years) * 4 / 10) * range_estimate_low` | 46,968,000 | 47,000,000 |
| central | `value_new_2002 - (value_new_2002 - value_10_years) * 4 / 10` | 78,280,000 | 78,300,000 |
| high | `insured_hull` | 93,000,000 | 93,000,000 |

To 2025 US dollars: multiply by 1.5006 (US consumer prices).

### 2. Search and recovery

French investigation bureau: about EUR 80M for surface search and rescue by three states and EUR 31M for the five underwater phases. Low halves the surface figure, which the bureau calls an estimate. High adds a quarter, the standard for reported costs, for the rest of the investigation.

| | Formula | Gives | Stored, EUR of 2010 |
|---|---|---|---|
| low | `surface_search_eur * 0.5 + underwater_search_eur` | 71,000,000 | 71,000,000 |
| central | `surface_search_eur + underwater_search_eur` | 111,000,000 | 111,000,000 |
| high | `(surface_search_eur + underwater_search_eur) * range_reported_high` | 138,750,000 | 139,000,000 |

To 2025 US dollars: divide by 0.7543 EUR for a dollar, then multiply by 1.4764 (US consumer prices).

### 3. Lost bookings, no figure

Lost bookings at the airline. No figure was found.

### 4. Payments to families

Insurance total of $750M reported in 2014, less the $93M hull. High is the first forecast of $1bn less the hull. Low is the standard for an estimate, 0.6 times, because claims may settle below reserves.

| | Formula | Gives | Stored, USD of 2014 |
|---|---|---|---|
| low | `(insurance_total - insured_hull) * range_estimate_low` | 394,200,000 | 394,000,000 |
| central | `insurance_total - insured_hull` | 657,000,000 | 657,000,000 |
| high | `first_forecast - insured_hull` | 907,000,000 | 907,000,000 |

To 2025 US dollars: multiply by 1.3599 (US consumer prices).

### 5. Lawyers and administration

Lawyers and administration: 3 percent (1 to 10) of the payments to victims, the rate for settlements outside US injury suits.

| | Formula | Gives | Stored, USD of 2014 |
|---|---|---|---|
| low | `payments_low * legal_other_low` | 3,942,000 | 3,940,000 |
| central | `payments_central * legal_other_central` | 19,710,000 | 19,710,000 |
| high | `payments_high * legal_other_high` | 90,700,000 | 90,700,000 |

To 2025 US dollars: multiply by 1.3599 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `value_new_2002` | 92,400,000 | USD | [Aircraft Value Analysis Company, via Aviation Strategy](https://www.aviationstrategy.aero/newsletter/Nov-2009/6/Jet-values-and-lease-rates) “A330-200 \| 92.4” Value new for this type. The basis dates it to 2002; the address is that of a later issue showing the older table. |
| `value_10_years` | 57,100,000 | USD | [Aircraft Value Analysis Company, via Aviation Strategy, May 2009](https://aviationstrategy.aero/newsletter/May-2009/4/Jet-values-and-lease-rates) “A330-200 \| \| \| 57.1” Ten-year-old A330-200. |
| `insured_hull` | 93,000,000 | USD | [Atlas Magazine, 2009](http://www.atlas-mag.net/en/articles/crash-air-france-447-flight-0) “Air France will receive 67.4 million EUR” EUR 67.4M, given as $93M. |
| `surface_search_eur` | 80,000,000 | EUR | [BEA at ECAC workshop, 2010](https://www.ecac-ceac.org/images/activities/safety/Report_Second_ECAC_Workshop_on_Underwater_Recovery_Operations_Larnaca_2010.pdf) “The approximate cost of the original AF447 search and rescue operation was 80 million euros” Surface search and rescue. |
| `underwater_search_eur` | 31,000,000 | EUR | [Guardian, 2019](https://www.theguardian.com/world/2019/may/30/unseen-footage-of-underwater-air-france-af447-search-to-air-10-years-after-crash) “The search cost €31m” Underwater search. |
| `insurance_total` | 750,000,000 | USD | [Daily Beast (citing Credit Suisse), 2014](https://www.thedailybeast.com/mh370-how-do-insurers-put-a-price-on-life) “the estimated $750m paid out for the Air France Airbus A330” Later figure for paid insurance. |
| `first_forecast` | 1,000,000,000 | USD | [insuranceNEWS, 2009](https://www.insurancenews.com.au/international/air-france-disaster-could-result-in-us1-billion-liability) “could result in insured losses of more than $US1 billion” Early forecast, days after the crash. |
| `payments_low` | 394,200,000 | USD | `(insurance_total - insured_hull) * range_estimate_low` Payments, low case. |
| `payments_central` | 657,000,000 | USD | `insurance_total - insured_hull` Payments, central case. |
| `payments_high` | 907,000,000 | USD | `first_forecast - insured_hull` Payments, high case. |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01, `range_estimate_low` = 0.6, `range_reported_high` = 1.25.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Aircraft destroyed | Value at four years is read off a straight line between new and ten years. | No value for a four-year-old aircraft was found. | Use the insured value. | +$22.1M |
| Search and recovery | Low halves the surface search figure. | The accident bureau calls that figure an estimate. |  |  |

## Lives and injuries

Deaths: 228 / 228 / 228 (low / central / high). insuranceNEWS

Serious injuries: 0 / 0 / 0 (low / central / high). No survivors.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Replacement of speed sensors across the fleet afterwards has no figure we could find. Search costs: https://bea.aero/fileadmin/uploads/tx_elyextendttnews/operations.de.recherches.en.mer.af447.05.11.2012.fr_02.pdf.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [insuranceNEWS](https://www.insurancenews.com.au/international/air-france-disaster-could-result-in-us1-billion-liability) | insured | USD 1,000,000,000 (2009) | Early forecast, days after the crash. |
| [Daily Beast (citing Credit Suisse)](https://www.thedailybeast.com/mh370-how-do-insurers-put-a-price-on-life) | insured | USD 750,000,000 (2014) | Later figure for paid insurance. |
| [Guardian](https://www.theguardian.com/world/2019/may/30/unseen-footage-of-underwater-air-france-af447-search-to-air-10-years-after-crash) | response_cleanup | EUR 31,000,000 (2011) | Underwater search. |
| [BEA at ECAC workshop](https://www.ecac-ceac.org/images/activities/safety/Report_Second_ECAC_Workshop_on_Underwater_Recovery_Operations_Larnaca_2010.pdf) | response_cleanup | EUR 80,000,000 (2009) | Surface search and rescue. |
| [Atlas Magazine](http://www.atlas-mag.net/en/articles/crash-air-france-447-flight-0) | insured | EUR 67,400,000 (2009) | Hull only, $93M. |
