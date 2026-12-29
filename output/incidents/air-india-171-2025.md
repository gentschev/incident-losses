# Air India 171 at Ahmedabad

`air-india-171-2025` · transport · started 2025-06-12 · confidence low

787 crashed into a residential area seconds after take-off.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $98.3M | $183M | $409M |
| Loss to society | $63.8M | $114M | $271M |
| Loss to those harmed, lives and injuries priced | $651M | $1.52B | $4.2B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Aircraft destroyed: property_damage | 37.0 | 61.7 | 125.0 | 1 | calculated |
| 2 | Medical college hostel damage: property_damage | 6.1 | 6.1 | 12.0 | 1 | adopted |
| 3 | Response and investigation: response_cleanup | 7.2 | 13.0 | 28.8 | 1 | calculated |
| 4 | Air India lost margin: business_interruption | 45.9 | 91.8 | 183.6 | 0.25 | calculated |
| 5 | Payments to families: death_injury_compensation (beside the loss, not added) | 210.0 | 350.0 | 595.0 | 0 | adjusted |
| 6 | Lawyers and administration: legal_admin | 2.1 | 10.5 | 59.5 | 1 | calculated |

### 1. Aircraft destroyed

Aircraft at market value: Cirium gives $43.6 million for one built in 2011 and $127.9 million for 2025; this one was delivered in January 2014, and the straight line gives $62 million. Low is the standard for an estimate, 0.6 times. High is the $125 million that insurers paid for aircraft and engines.

| | Formula | Gives | Stored, USD of 2025 |
|---|---|---|---|
| low | `(value_2011_build + (value_2025_build - value_2011_build) * (build_year - 2011) / (2025 - 2011)) * range_estimate_low` | 36,998,571 | 37,000,000 |
| central | `value_2011_build + (value_2025_build - value_2011_build) * (build_year - 2011) / (2025 - 2011)` | 61,664,286 | 61,700,000 |
| high | `insurers_paid` | 125,000,000 | 125,000,000 |

To 2025 US dollars: multiply by 1.0000 (US consumer prices).

### 2. Medical college hostel damage

Damage to the medical college hostel as paid by the airline owner, Rs 53.12 crore. High is the full cost of the larger replacement.

| | Formula | Gives | Stored, INR of 2025 |
|---|---|---|---|
| low | `hostel_paid` | 531,200,000 | 531,200,000 |
| central | `hostel_paid` | 531,200,000 | 531,200,000 |
| high | `hostel_replacement` | 1,050,000,000 | 1,050,000,000 |

To 2025 US dollars: divide by 87.16 INR for a dollar, then multiply by 1.0000 (US consumer prices).

### 3. Response and investigation

Accident investigation at the FAA average for a major accident, $5.9M in 2025 prices; low takes 0.6 times, high the older FAA figure, $15.3M. Clearing the site of a wide-body, $1.65M to $3.88M in 2012 prices (Cavka and Cokorilo 2012), central the middle. For rescue, identification and return of the dead we allow $10,000 a person in 2020 prices, $3.2M here (low 0.4, high 2.5 times). No total was published.

| | Formula | Gives | Stored, USD of 2025 |
|---|---|---|---|
| low | `faa_major_2023 * cpi(2023, 2025) * range_estimate_low + site_low_2012 * cpi(2012, 2025) + people_on_board * cost_per_person_2020 * cpi(2020, 2025) * range_allowance_low` | 7,168,097 | 7,170,000 |
| central | `faa_major_2023 * cpi(2023, 2025) + mean(site_low_2012, site_high_2012) * cpi(2012, 2025) + people_on_board * cost_per_person_2020 * cpi(2020, 2025)` | 13,045,935 | 13,000,000 |
| high | `faa_older_2002 * cpi(2002, 2025) + site_high_2012 * cpi(2012, 2025) + people_on_board * cost_per_person_2020 * cpi(2020, 2025) * range_allowance_high` | 28,823,564 | 28,800,000 |

To 2025 US dollars: multiply by 1.0000 (US consumer prices).

### 4. Air India lost margin

We put lost revenue at about Rs 2,000 crore (20 billion rupees): 15 percent fewer wide-body flights for three months and up to 20 percent fewer bookings for about a month, on yearly income of Rs 64,343 crore. Margin 40 percent, the default for airlines. Low is half, high double. Closed airspace caused part of the cut. Most passengers could book with rivals at once, so the share is 0.25.

| | Formula | Gives | Stored, INR of 2025 |
|---|---|---|---|
| low | `lost_revenue * margin_airline * 0.5` | 4,000,000,000 | 4,000,000,000 |
| central | `lost_revenue * margin_airline` | 8,000,000,000 | 8,000,000,000 |
| high | `lost_revenue * margin_airline * 2` | 16,000,000,000 | 16,000,000,000 |

To 2025 US dollars: divide by 87.16 INR for a dollar, then multiply by 1.0000 (US consumer prices).

### 5. Payments to families

Liability of $350M expected by the Indian reinsurer GIC Re. $25M had been paid by January 2026. Low and high are the standard range for an estimate (0.6 and 1.7 times).

| | Formula | Gives | Stored, USD of 2025 |
|---|---|---|---|
| low | `(expected_liability) * range_estimate_low` | 210,000,000 | 210,000,000 |
| central | `expected_liability` | 350,000,000 | 350,000,000 |
| high | `(expected_liability) * range_estimate_high` | 595,000,000 | 595,000,000 |

To 2025 US dollars: multiply by 1.0000 (US consumer prices).

### 6. Lawyers and administration

Lawyers and administration: 3 percent (1 to 10) of the payments to victims, the rate for settlements outside US injury suits.

| | Formula | Gives | Stored, USD of 2025 |
|---|---|---|---|
| low | `payments_low * legal_other_low` | 2,100,000 | 2,100,000 |
| central | `payments_central * legal_other_central` | 10,500,000 | 10,500,000 |
| high | `payments_high * legal_other_high` | 59,500,000 | 59,500,000 |

To 2025 US dollars: multiply by 1.0000 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `value_2011_build` | 43,600,000 | USD | [Cirium, via International Society of Transport Aircraft Trading, 2025](https://www.istat.org/ISTAT-Online/ISTAT-Online/Aircraft/ArtMID/1205/ArticleID/1647/Appraisal-Boeing-787-8) “our Market Value opinions now range from US$43.6 million for a 2011 vintage (“half-life”) to US$127.9 million for a 2025-build aircraft” 787-8 built in 2011. |
| `value_2025_build` | 127,900,000 | USD | [Cirium, via ISTAT](https://www.istat.org/ISTAT-Online/ISTAT-Online/Aircraft/ArtMID/1205/ArticleID/1647/Appraisal-Boeing-787-8) “US$127.9 million for a 2025-build aircraft” 787-8 built in 2025. |
| `hostel_paid` | 531,200,000 | INR | [The Hindu (Press Trust of India), hostel damage, 2026](https://www.thehindu.com/news/national/gujarat/ahmedabad-air-india-crash-gujarat-government-to-rebuild-hostel-damaged-in-ai-171-crash-victims-kin-seek-memorial-at-site/article71027882.ece) “has agreed to pay ₹53.12 crore to the health department towards the damage” Paid by the airline owner for four hostel blocks, a canteen and a substation. The larger replacement will cost Rs 1.05bn. |
| `hostel_replacement` | 1,050,000,000 | INR | [The Hindu (Press Trust of India)](https://www.thehindu.com/news/national/gujarat/ahmedabad-air-india-crash-gujarat-government-to-rebuild-hostel-damaged-in-ai-171-crash-victims-kin-seek-memorial-at-site/article71027882.ece) Cost of the larger replacement, Rs 1.05bn. |
| `lost_revenue` | 20,000,000,000 | INR | **Our judgement.** Our estimate, about Rs 2,000 crore: 15 percent fewer wide-body flights for three months and up to 20 percent fewer bookings for a month, on yearly income of Rs 64,343 crore. |
| `payments_low` | 210,000,000 | USD | `(expected_liability) * range_estimate_low` Payments, low case. |
| `expected_liability` | 350,000,000 | USD | [GIC Re view, in Bloomberg](https://www.bloomberg.com/news/articles/2025-06-16/air-india-crash-seen-triggering-475-million-in-insurance-claims) “Air India Crash Seen Triggering $475 Million in Insurance Claims” $475M total, of which $350M liability. |
| `payments_high` | 595,000,000 | USD | `(expected_liability) * range_estimate_high` Payments, high case. |
| `build_year` | 2,014 | year | **Our judgement.** Delivered in January 2014. |
| `insurers_paid` | 125,000,000 | USD | Paid for aircraft and engines, as given in the basis (no link kept) No page kept. |
| `faa_major_2023` | 5,616,743 | USD 2023 | [FAA benefit-cost guidance, accident investigation costs](https://www.faa.gov/regulations_policies/policy_guidance/benefit_cost/econ-value-section-8-accident-investigation-costs.pdf) “Major ... Total Public and Private Sector Accident Investigation Cost ($2023) $5,616,743” Average public and private cost of investigating a major accident. |
| `faa_older_2002` | 8,546,900 | USD 2002 | [Older FAA values, report by GRA, 2007](http://large.stanford.edu/courses/2025/ph240/ameglio1/docs/gra-oct07.pdf) Average cost of investigating a major accident in an earlier guide of the FAA. Used in the high case. |
| `people_on_board` | 260 | people | **Our judgement.** All on board and, where the crash killed people on the ground, those too. |
| `cost_per_person_2020` | 10,000 | USD 2020 a person | **Our judgement.** Allowance. Rescue, identification and return of the dead. The Dutch state spent about ten times that for each victim of flight MH17, which is an extreme case. |
| `site_low_2012` | 1,650,000 | USD 2012 | [Cavka and Cokorilo, 2012](http://ijtte.com/study/88/download/COST___BENEFIT_ASSESSMENT_OF_AIRCRAFT_SAFETY.html) Clearing the site of a wide-body, lower value. |
| `site_high_2012` | 3,880,000 | USD 2012 | [Cavka and Cokorilo, 2012](http://ijtte.com/study/88/download/COST___BENEFIT_ASSESSMENT_OF_AIRCRAFT_SAFETY.html) Clearing the site of a wide-body, higher value. |
| `payments_central` | 350,000,000 | USD | `expected_liability` Payments, central case. |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01, `margin_airline` = 0.4, `range_allowance_high` = 2.5, `range_allowance_low` = 0.4, `range_estimate_high` = 1.7, `range_estimate_low` = 0.6.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Aircraft destroyed | Market value is used, not the $125M insurers paid for aircraft and engines. | One method for the crash records. | Use what insurers paid. | +$63.3M |
| Air India lost margin | All the estimated cut is put down to the crash, and a quarter is a loss to society. | Closed airspace caused part of it; no split was made. Rivals could serve passengers. |  |  |

## Lives and injuries

Deaths: 260 / 260 / 260 (low / central / high). 241 aboard and 19 on the ground, final official count. An early count of 274 was later corrected.

Serious injuries: 68 / 68 / 68 (low / central / high). 67 people on the ground badly hurt and the one survivor from the aircraft (Wikipedia).

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Cause under investigation; 'accident' is provisional. Bookings and cuts: https://travel.economictimes.indiatimes.com/news/aviation/domestic/air-india-faces-booking-crisis-after-recent-flight-cancellations-post-crash/121989668.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Bloomberg](https://www.bloomberg.com/news/articles/2025-06-16/air-india-crash-seen-triggering-475-million-in-insurance-claims) | insured | USD 475,000,000 (2025) | Hull $125M plus liability $350M (GIC Re view). |
| [The Hindu](https://www.thehindu.com/business/air-india-crash-the-cost-of-risk-in-modern-aviation/article69781091.ece) | insured | USD 150,000,000 (2025) | Analyst range. |
| [Indian Express, hull and engines](https://indianexpress.com/article/india/reinsurers-pay-125-million-to-air-india-for-hull-engine-loss-in-ahmedabad-air-crash-10491570/) | insured | USD 125,000,000 (2025) | Paid for the aircraft and engines. The article splits it into $80M and $25M, which does not add up to $125M. |
| [The Hindu (Press Trust of India), hostel damage](https://www.thehindu.com/news/national/gujarat/ahmedabad-air-india-crash-gujarat-government-to-rebuild-hostel-damaged-in-ai-171-crash-victims-kin-seek-memorial-at-site/article71027882.ece) | direct_damage | INR 531,200,000 (2025) | Paid by the airline owner for four hostel blocks, a canteen and a substation. The larger replacement will cost Rs 1.05bn. |
| [Indian Express, first payments to families](https://indianexpress.com/article/india/reinsurers-pay-125-million-to-air-india-for-hull-engine-loss-in-ahmedabad-air-crash-10491570/) | settlement_compensation | USD 25,000,000 (2025) | Released by January 2026; not final. |
| [Cirium, via International Society of Transport Aircraft Trading](https://www.istat.org/ISTAT-Online/ISTAT-Online/Aircraft/ArtMID/1205/ArticleID/1647/Appraisal-Boeing-787-8) | direct_damage | USD 43,600,000 to 127,900,000 (2025) | Market value of a Boeing 787-8 by year of build, 2011 to 2025. Not about this aircraft. |
