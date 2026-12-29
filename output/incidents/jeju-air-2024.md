# Jeju Air 2216 at Muan

`jeju-air-2024` · transport · started 2024-12-29 · confidence medium

Belly landing after bird strike; aircraft hit a concrete localiser structure.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $71.9M | $106M | $245M |
| Loss to society | $38.5M | $59.2M | $149M |
| Loss to those harmed, lives and injuries priced | $445M | $1.01B | $2.79B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Aircraft destroyed: property_damage | 15.4 | 18.0 | 37.5 | 1 | adopted |
| 2 | Response and investigation: response_cleanup | 6.9 | 11.2 | 24.5 | 1 | calculated |
| 3 | Jeju Air lost margin: business_interruption | 36.6 | 49.0 | 73.8 | 0.25 | calculated |
| 4 | Travel agencies' lost margin: business_interruption | 11.9 | 19.8 | 80.8 | 0.5 | adopted |
| 5 | Payments to families: death_injury_compensation (beside the loss, not added) | 120.0 | 263.0 | 280.0 | 0 | calculated |
| 6 | Lawyers and administration: legal_admin | 1.2 | 7.9 | 28.0 | 1 | calculated |
| 7 | Airport safety works planned: induced_response (beside the loss, not added) | 104.0 | 173.6 | 295.3 | 1 | adjusted |

### 1. Aircraft destroyed

Aircraft at market value: $15 million to $20 million for a 15-year-old aircraft (Morningstar DBRS). High is the insured $36.51 million (Yonhap).

| | Formula | Gives | Stored, USD of 2024 |
|---|---|---|---|
| low | `hull_claim_low` | 15,000,000 | 15,000,000 |
| central | `mean(hull_claim_low, hull_claim_high)` | 17,500,000 | 17,500,000 |
| high | `insured_hull` | 36,510,000 | 36,500,000 |

To 2025 US dollars: multiply by 1.0263 (US consumer prices).

### 2. Response and investigation

Accident investigation at the FAA average for a major accident, $5.9M in 2025 prices; low takes 0.6 times, high the older FAA figure, $15.3M. Clearing the site of a narrow-body, $0.97M to $1.79M in 2012 prices (Cavka and Cokorilo 2012), central the middle. For rescue, identification and return of the dead we allow $10,000 a person in 2020 prices, $2.3M here (low 0.4, high 2.5 times). The interior ministry gave 1.5bn won to the region for shelter and relief. No total was published.

| | Formula | Gives | Stored, KRW of 2025 |
|---|---|---|---|
| low | `(faa_major_2023 * cpi(2023, 2025) * range_estimate_low + site_low_2012 * cpi(2012, 2025) + people_on_board * cost_per_person_2020 * cpi(2020, 2025) * range_allowance_low) * fx("KRW", 2025) + region_relief` | 9,780,739,564 | 9,780,000,000 |
| central | `(faa_major_2023 * cpi(2023, 2025) + mean(site_low_2012, site_high_2012) * cpi(2012, 2025) + people_on_board * cost_per_person_2020 * cpi(2020, 2025)) * fx("KRW", 2025) + region_relief` | 15,896,729,622 | 15,900,000,000 |
| high | `(faa_older_2002 * cpi(2002, 2025) + site_high_2012 * cpi(2012, 2025) + people_on_board * cost_per_person_2020 * cpi(2020, 2025) * range_allowance_high) * fx("KRW", 2025) + region_relief` | 34,836,530,313 | 34,800,000,000 |

To 2025 US dollars: divide by 1,422 KRW for a dollar, then multiply by 1.0000 (US consumer prices).

### 3. Jeju Air lost margin

First-quarter revenue fell by 174.2 billion won (Mirae Asset Securities). Margin 40 percent, the default for airlines; low 30 and high 60 percent. The airline cut flights itself for safety checks. Most passengers could book with rivals at once, so the share is 0.25.

| | Formula | Gives | Stored, KRW of 2025 |
|---|---|---|---|
| low | `lost_revenue * margin_low_case` | 52,260,000,000 | 52,000,000,000 |
| central | `lost_revenue * margin_airline` | 69,680,000,000 | 69,700,000,000 |
| high | `lost_revenue * margin_high_case` | 104,520,000,000 | 105,000,000,000 |

To 2025 US dollars: divide by 1,422 KRW for a dollar, then multiply by 1.0000 (US consumer prices).

### 4. Travel agencies' lost margin

Lost margin of local travel agencies while the airport stayed closed (transport ministry study). Low is the standard for an estimate, 0.6 times. High is the agencies' own figure. Trips from other airports replaced part, so the share is 0.5.

| | Formula | Gives | Stored, KRW of 2025 |
|---|---|---|---|
| low | `agency_loss * range_estimate_low` | 16,890,000,000 | 16,900,000,000 |
| central | `agency_loss` | 28,150,000,000 | 28,150,000,000 |
| high | `agency_own_figure` | 115,000,000,000 | 115,000,000,000 |

To 2025 US dollars: divide by 1,422 KRW for a dollar, then multiply by 1.0000 (US consumer prices).

### 5. Payments to families

Reserve of $300M (Gallagher) less the $36.5M hull. Low is the bottom of the passenger liability range from Morningstar DBRS. High takes off only $20M for the aircraft, its highest market value.

| | Formula | Gives | Stored, USD of 2025 |
|---|---|---|---|
| low | `liability_low` | 120,000,000 | 120,000,000 |
| central | `reserve - insured_hull` | 263,490,000 | 263,000,000 |
| high | `reserve - hull_claim_high` | 280,000,000 | 280,000,000 |

To 2025 US dollars: multiply by 1.0000 (US consumer prices).

### 6. Lawyers and administration

Lawyers and administration: 3 percent (1 to 10) of the payments to victims, the rate for settlements outside US injury suits.

| | Formula | Gives | Stored, USD of 2025 |
|---|---|---|---|
| low | `payments_low * legal_other_low` | 1,200,000 | 1,200,000 |
| central | `payments_central * legal_other_central` | 7,904,700 | 7,900,000 |
| high | `payments_high * legal_other_high` | 28,000,000 | 28,000,000 |

To 2025 US dollars: multiply by 1.0000 (US consumer prices).

### 7. Airport safety works planned

Safety work planned at airports to 2027, 247bn won. Low and high are the standard range for an estimate (0.6 and 1.7 times).

| | Formula | Gives | Stored, KRW of 2025 |
|---|---|---|---|
| low | `(airport_works) * range_estimate_low` | 148,200,000,000 | 148,000,000,000 |
| central | `airport_works` | 247,000,000,000 | 247,000,000,000 |
| high | `(airport_works) * range_estimate_high` | 419,900,000,000 | 420,000,000,000 |

To 2025 US dollars: divide by 1,422 KRW for a dollar, then multiply by 1.0000 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `hull_claim_low` | 15,000,000 | USD | [Morningstar DBRS in Asia Insurance Post, hull, 2025](https://asiainsurancepost.com/archives/60782) “about $15-$20 million under the airline hull insurance policy” Hull claim only; the same note puts passenger liability at $120M to $180M. |
| `hull_claim_high` | 20,000,000 | USD | [Morningstar DBRS in Asia Insurance Post, hull, 2025](https://asiainsurancepost.com/archives/60782) “about $15-$20 million under the airline hull insurance policy” Hull claim only; the same note puts passenger liability at $120M to $180M. |
| `insured_hull` | 36,510,000 | USD | [Yonhap, hull insurance, 2024](https://www.yna.co.kr/view/AKR20241229045900002) “항공기 자체 손상 보상한도는 3천651만달러다” Hull cover only. |
| `lost_revenue` | 174,200,000,000 | KRW | [Mirae Asset Securities, first-quarter revenue, 2025](https://securities.miraeasset.com/bbs/download/2136469.pdf?attachmentId=2136469) “Jeju Air reported weak standalone revenue of W365.1bn (-32.3% YoY)” Our calculation of the fall from the reported 32.3 percent. The fall had other causes too. |
| `margin_low_case` | 0.3 | share | **Our judgement.** Low case margin. |
| `margin_high_case` | 0.6 | share | **Our judgement.** High case margin. |
| `agency_loss` | 28,150,000,000 | KRW | [Ministry of Land study, Yonhap, 2025](https://www.yna.co.kr/view/AKR20251224063400054) “직접 피해액을 281억5천만원으로 계산” Lost margin of 639 local travel agencies while Muan airport is shut, on lost sales of 281.5bn won. |
| `agency_own_figure` | 115,000,000,000 | KRW | Local travel agencies' own figure, as given in our basis (no link kept) No link found. |
| `liability_low` | 120,000,000 | USD | [Morningstar DBRS in Asia Insurance Post](https://asiainsurancepost.com/archives/60782) Bottom of passenger liability range of $120M to $180M. |
| `reserve` | 300,000,000 | USD | [Gallagher, 2025](https://specialty.ajg.com/plane-talking/frequency-and-severity-an-insurers-nightmare) “reserved for a sum in the region of USD300 million” Reserve, April 2025. |
| `payments_high` | 280,000,000 | USD | `reserve - hull_claim_high` Payments, high case. |
| `airport_works` | 247,000,000,000 | KRW | [Econovill, airport safety work, 2025](https://www.econovill.com/news/articleView.html?idxno=680564) “2027년까지 2470억원을 쓴다” Safety work at airports to 2027. |
| `faa_major_2023` | 5,616,743 | USD 2023 | [FAA benefit-cost guidance, accident investigation costs](https://www.faa.gov/regulations_policies/policy_guidance/benefit_cost/econ-value-section-8-accident-investigation-costs.pdf) “Major ... Total Public and Private Sector Accident Investigation Cost ($2023) $5,616,743” Average public and private cost of investigating a major accident. |
| `faa_older_2002` | 8,546,900 | USD 2002 | [Older FAA values, report by GRA, 2007](http://large.stanford.edu/courses/2025/ph240/ameglio1/docs/gra-oct07.pdf) Average cost of investigating a major accident in an earlier guide of the FAA. Used in the high case. |
| `people_on_board` | 181 | people | **Our judgement.** All on board and, where the crash killed people on the ground, those too. |
| `cost_per_person_2020` | 10,000 | USD 2020 a person | **Our judgement.** Allowance. Rescue, identification and return of the dead. The Dutch state spent about ten times that for each victim of flight MH17, which is an extreme case. |
| `site_low_2012` | 970,000 | USD 2012 | [Cavka and Cokorilo, 2012](http://ijtte.com/study/88/download/COST___BENEFIT_ASSESSMENT_OF_AIRCRAFT_SAFETY.html) Clearing the site of a narrow-body, lower value. |
| `site_high_2012` | 1,790,000 | USD 2012 | [Cavka and Cokorilo, 2012](http://ijtte.com/study/88/download/COST___BENEFIT_ASSESSMENT_OF_AIRCRAFT_SAFETY.html) Clearing the site of a narrow-body, higher value. |
| `region_relief` | 1,500,000,000 | KRW | Interior ministry of Korea, as given in the basis (no link kept) For shelter and relief in the region. |
| `payments_low` | 120,000,000 | USD | `liability_low` Payments, low case. |
| `payments_central` | 263,490,000 | USD | `reserve - insured_hull` Payments, central case. |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01, `margin_airline` = 0.4, `range_allowance_high` = 2.5, `range_allowance_low` = 0.4, `range_estimate_high` = 1.7, `range_estimate_low` = 0.6.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Jeju Air lost margin | All of the first-quarter revenue fall is taken as caused by the crash; a quarter is a loss to society. | The airline cut flights itself for safety checks after the crash. The source names other causes too. Rivals could serve passengers at once. |  |  |
| Airport safety works planned | Shown beside the loss. | Changes to prevent a repeat are not counted. |  |  |

## Lives and injuries

Deaths: 179 / 179 / 179 (low / central / high). Reuters

Serious injuries: 2 / 2 / 2 (low / central / high). Two crew members survived, both badly hurt.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [(Re)in Asia](https://reinasia.com/insurance-claims-from-jeju-air-crash-estimated-between-us135m-and-us200m/) | insured | USD 170,000,000 (2025) | Early. |
| [The Insurer](https://www.theinsurer.com/ti/news/preliminary-aviation-market-expectations-place-jeju-air-loss-at-200mn-250mn-2025-01-17/) | insured | USD 225,000,000 (2025) | Market expectation. |
| [Gallagher](https://specialty.ajg.com/plane-talking/frequency-and-severity-an-insurers-nightmare) | insured | USD 300,000,000 (2025) | Reserve, April 2025. |
| [Yonhap, hull insurance](https://www.yna.co.kr/view/AKR20241229045900002) | insured | USD 36,510,000 (2024) | Hull cover only. |
| [Morningstar DBRS in Asia Insurance Post, hull](https://asiainsurancepost.com/archives/60782) | insured | USD 15,000,000 to 20,000,000 (2025) | Hull claim only; the same note puts passenger liability at $120M to $180M. |
| [Ministry of Land study, Yonhap](https://www.yna.co.kr/view/AKR20251224063400054) | business_interruption | KRW 28,150,000,000 (2025) | Lost margin of 639 local travel agencies while Muan airport is shut, on lost sales of 281.5bn won. |
| [Econovill, airport safety work](https://www.econovill.com/news/articleView.html?idxno=680564) | policy_induced | KRW 247,000,000,000 (2025) | Safety work at airports to 2027. |
| [Mirae Asset Securities, first-quarter revenue](https://securities.miraeasset.com/bbs/download/2136469.pdf?attachmentId=2136469) | business_interruption | KRW 174,200,000,000 (2025) | Our calculation of the fall from the reported 32.3 percent. The fall had other causes too. |
