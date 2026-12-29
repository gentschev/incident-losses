# Anthrax letters

`anthrax-letters-2001` · terrorism_cbrn · started 2001-09-18 · confidence medium

Letters containing anthrax spores killed five people and contaminated postal and government buildings; the FBI attributed them to a US Army biodefence researcher.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $552M | $597M | $766M |
| Loss to society | $552M | $597M | $766M |
| Loss to those harmed, lives and injuries priced | $563M | $625M | $862M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Cleaning contaminated buildings: response_cleanup | 545.5 | 581.8 | 727.3 | 1 | adopted |
| 2 | Lost mail business and closed buildings: business_interruption | not measured | not measured | not measured | not known |  |
| 3 | Treating patients and preventive antibiotics: health_care | 6.2 | 15.5 | 38.7 | 1 | calculated |

### 1. Cleaning contaminated buildings

Clean-up of contaminated buildings, $300 million to $330 million (Schmitt and Zacchia, Biosecurity and Bioterrorism), and $320 million in their account of the parts. High is the standard range for booked costs. Tests at places that turned out clean may not be in the figure.

| | Formula | Gives | Stored, USD of 2001 |
|---|---|---|---|
| low | `cleanup_low` | 300,000,000 | 300,000,000 |
| central | `cleanup_total` | 320,000,000 | 320,000,000 |
| high | `cleanup_total * range_reported_high` | 400,000,000 | 400,000,000 |

To 2025 US dollars: multiply by 1.8182 (US consumer prices).

### 2. Lost mail business and closed buildings

Mail not sent, postal sites closed for up to three and a half years and offices evacuated. The Postal Service told Congress in November 2001 of $2 billion of lost revenue, but for the 11 September attacks and the letters together. No figure for the letters alone was found.

### 3. Treating patients and preventive antibiotics

About 32,000 people started preventive antibiotics and 10,300 of them were told to take a 60-day course (CDC). We put the course at $400 with visits and the short start at $150. Added: 11 patients with anthrax of the lungs at $100,000 each and 11 with anthrax of the skin at $5,000. The unit costs are ours. Low and high are the standard range for an allowance.

| | Formula | Gives | Stored, USD of 2001 |
|---|---|---|---|
| low | `care_sum * range_allowance_low` | 3,412,000 | 3,410,000 |
| central | `care_sum` | 8,530,000 | 8,530,000 |
| high | `care_sum * range_allowance_high` | 21,325,000 | 21,300,000 |

To 2025 US dollars: multiply by 1.8182 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `cleanup_total` | 320,000,000 | USD | [Schmitt and Zacchia, Biosecurity and Bioterrorism](https://spectrum.library.concordia.ca/id/eprint/974056/1/Schmitt_Spectrum.pdf) “Our analysis indicates that the total cost associated with decontamination was about $320 million.” |
| `cleanup_low` | 300,000,000 | USD | [Schmitt and Zacchia, Biosecurity and Bioterrorism](https://spectrum.library.concordia.ca/id/eprint/974056/1/Schmitt_Spectrum.pdf) Lower end of the published range. |
| `people_started` | 32,000 | people | [CDC, Emerging Infectious Diseases, October 2002](https://wwwnc.cdc.gov/eid/article/8/10/02-0353_article) “An estimated 32,000 persons initiated antimicrobial prophylaxis” |
| `people_course` | 10,300 | people | [CDC, Emerging Infectious Diseases, October 2002](https://wwwnc.cdc.gov/eid/article/8/10/02-0353_article) “60-day course of antimicrobial prophylaxis was recommended for approximately 10,300 persons” |
| `course_cost` | 400 | USD a person | **Our judgement.** 120 tablets at about $1, the price the government paid for ciprofloxacin, and three visits at about $100. |
| `start_cost` | 150 | USD a person | **Our judgement.** Ten days of tablets, one visit and a nasal swab test. |
| `patients_lungs` | 11 | patients | [CDC, Emerging Infectious Diseases, October 2002](https://wwwnc.cdc.gov/eid/article/8/10/02-0353_article) Inhalational cases, half of the 22. |
| `patients_skin` | 11 | patients | [CDC, Emerging Infectious Diseases, October 2002](https://wwwnc.cdc.gov/eid/article/8/10/02-0353_article) Skin cases, half of the 22. |
| `stay_lungs` | 100,000 | USD a patient | **Our judgement.** Weeks in hospital, part of it in intensive care, at a few thousand dollars a day. |
| `stay_skin` | 5,000 | USD a patient | **Our judgement.** A short stay or repeated visits. |
| `care_sum` | 8,530,000 | USD | `people_course * course_cost + (people_started - people_course) * start_cost + patients_lungs * stay_lungs + patients_skin * stay_skin`  |

Standard values from `data/cost_model.toml`: `range_allowance_high` = 2.5, `range_allowance_low` = 0.4, `range_reported_high` = 1.25.

## Judgement calls

None recorded beyond the general rules.

## Lives and injuries

Deaths: 5 / 5 / 5 (low / central / high). Los Alamos report: 22 people contracted anthrax, five died.

Serious injuries: 6 / 6 / 17 (low / central / high). 22 cases less five deaths. Eleven had the lung form and six of them survived in hospital care. High adds the eleven skin cases

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The total holds only clean-up and medical care. The FBI's figure of more than $1 billion has no published breakdown. Security equipment for mail plants and the later growth of biodefence spending are policy_induced and not estimated here.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Schmitt and Zacchia, Biosecurity and Bioterrorism](https://spectrum.library.concordia.ca/id/eprint/974056/1/Schmitt_Spectrum.pdf) | response_cleanup | USD 320,000,000 (2001) | Decontamination only, built up building by building. Two mail centres took about $200M; Capitol Hill $27M. Excludes medical care, lost use of buildings, mail delays and investigation. |
| [FBI figure, as cited in a Los Alamos report](https://doi.org/10.2172/1123801) | total_economic | USD 1,000,000,000 (2001) | 'More than $1 billion', with no method that we could find. Seems to include postal security purchases. |
| [US Postal Service, via FleetOwner, November 2001](https://www.fleetowner.com/news/article/21676433/postal-service-seeks-5-billion-in-government-aid) | other | USD 5,000,000,000 (2001) | $2 billion of lost revenue and $3 billion for cleaning, equipment and prevention. Covers the 11 September attacks and the letters together, so it is not used. |
