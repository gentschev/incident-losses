# Washington DCA mid-air collision

`dca-midair-2025` · transport · started 2025-01-29 · confidence low

American Eagle CRJ700 and Army Black Hawk collided.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $113M | $262M | $517M |
| Loss to society | $67.8M | $202M | $412M |
| Loss to those harmed, lives and injuries priced | $252M | $600M | $1.47B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Jet and helicopter: property_damage | 6.4 | 10.7 | 24.0 | 1 | calculated |
| 2 | Recovery, salvage and investigation: response_cleanup | 11.1 | 24.8 | 55.9 | 1 | calculated |
| 3 | American Airlines lost margin: business_interruption | 60.0 | 80.0 | 140.0 | 0.25 | calculated |
| 4 | Payments to families: death_injury_compensation (beside the loss, not added) | 353.0 | 588.0 | 900.0 | 0 | calculated |
| 5 | Lawyers and administration: legal_admin | 35.3 | 147.0 | 297.0 | 1 | calculated |

### 1. Jet and helicopter

Aircraft at market value. Jet of this type: $9.3 million at 10 years and about $6.3 million at 15 (TrueNoord, 2025); this one was about 20, and the straight line gives $3.3 million. The helicopter cost $9.5 million new in 2007, or $14.8 million in 2025 dollars; half of it is counted, our allowance, $7.4 million. Low is the standard for an estimate, 0.6 times. High takes the jet at its value at 10 years and the helicopter new.

| | Formula | Gives | Stored, USD of 2025 |
|---|---|---|---|
| low | `(jet_value + helicopter_new * helicopter_part_left) * range_estimate_low` | 6,411,237 | 6,410,000 |
| central | `jet_value + helicopter_new * helicopter_part_left` | 10,685,395 | 10,700,000 |
| high | `jet_value_10y + helicopter_new` | 24,040,791 | 24,000,000 |

To 2025 US dollars: multiply by 1.0000 (US consumer prices).

### 2. Recovery, salvage and investigation

More than 2,000 responders took part (Army Corps of Engineers) between 29 January and 11 February. Half of them for 13 days at an assumed $1,000 a day is $13M; low takes 0.4 times, high all of them. Salvage equipment is our allowance, $5M. Accident investigation at the FAA average for a major accident, $5.9M in 2025 prices; low takes 0.6 times, high the older FAA figure, $15.3M. For rescue, identification and return of the dead we allow $10,000 a person in 2020 prices, $0.8M here (low 0.4, high 2.5 times).

| | Formula | Gives | Stored, USD of 2025 |
|---|---|---|---|
| low | `faa_major_2023 * cpi(2023, 2025) * range_estimate_low + people_on_board * cost_per_person_2020 * cpi(2020, 2025) * range_allowance_low + responders * response_days * responder_day * responders_part * range_allowance_low + salvage * range_allowance_low` | 11,094,107 | 11,100,000 |
| central | `faa_major_2023 * cpi(2023, 2025) + people_on_board * cost_per_person_2020 * cpi(2020, 2025) + responders * response_days * responder_day * responders_part + salvage` | 24,767,990 | 24,800,000 |
| high | `faa_older_2002 * cpi(2002, 2025) + people_on_board * cost_per_person_2020 * cpi(2020, 2025) * range_allowance_high + responders * response_days * responder_day + salvage * range_allowance_high` | 55,880,955 | 55,900,000 |

To 2025 US dollars: multiply by 1.0000 (US consumer prices).

### 3. American Airlines lost margin

American Airlines put its lost revenue at about $200 million in the first quarter (annual report). Margin 40 percent, the default for airlines; low 30 and high 70 percent. The overnight closure of the airport has no figure. Most passengers could book with rivals at once, so the share is 0.25.

| | Formula | Gives | Stored, USD of 2025 |
|---|---|---|---|
| low | `lost_revenue * margin_low_case` | 60,000,000 | 60,000,000 |
| central | `lost_revenue * margin_airline` | 80,000,000 | 80,000,000 |
| high | `lost_revenue * margin_high_case` | 140,000,000 | 140,000,000 |

To 2025 US dollars: multiply by 1.0000 (US consumer prices).

### 4. Payments to families

No payment is public; suits against the airline and the US government are open and a trial is set for April 2027. The best measured US case is the Comair crash of 2006: $264M for 45 suits, or $5.9M each, $8.8M in 2025 dollars. That amount for each of the 67 dead gives $588M. Low is the standard for an estimate, 0.6 times. High is the $900M that brokers expected, at $15M a passenger.

| | Formula | Gives | Stored, USD of 2025 |
|---|---|---|---|
| low | `dead * comair_paid / comair_suits * cpi(2008, 2025) * range_estimate_low` | 352,652,017 | 353,000,000 |
| central | `dead * comair_paid / comair_suits * cpi(2008, 2025)` | 587,753,361 | 588,000,000 |
| high | `broker_expectation` | 900,000,000 | 900,000,000 |

To 2025 US dollars: multiply by 1.0000 (US consumer prices).

### 5. Lawyers and administration

Lawyers and administration: 25 percent (10 to 33) of the payments to victims, the rate for injury suits in US courts.

| | Formula | Gives | Stored, USD of 2025 |
|---|---|---|---|
| low | `payments_low * legal_injury_low` | 35,265,202 | 35,300,000 |
| central | `payments_central * legal_injury_central` | 146,938,340 | 147,000,000 |
| high | `payments_high * legal_injury_high` | 297,000,000 | 297,000,000 |

To 2025 US dollars: multiply by 1.0000 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `jet_value_10y` | 9,290,000 | USD | [TrueNoord, CRJ700 market value, 2025](https://www.truenoord.com/wp-content/uploads/2025/06/Regional-Jet-Market-Report_4-pages.pdf) “CRJ700 N/A 9.29” CRJ700 at ten years. |
| `helicopter_new_2007` | 9,500,000 | USD | [Congressional Budget Office, UH-60L, 2007](https://www.cbo.gov/sites/default/files/110th-congress-2007-2008/reports/11-30-helicopters.pdf) “the unit cost for the UH-60L was about $9.5 million” Price new, in 2007 dollars. |
| `lost_revenue` | 200,000,000 | USD | [American Airlines annual report 2025, 2026](https://filingspy.com/securities/AAL/filings/0000006201-26-000014/II/item_7) “We estimate that the accident reduced first quarter 2025 total operating revenues by approximately $200 million” Revenue lost by one airline in the first quarter. Much of it went to other airlines. |
| `margin_low_case` | 0.3 | share | **Our judgement.** Low case margin. |
| `margin_high_case` | 0.7 | share | **Our judgement.** High case margin. |
| `payments_low` | 352,652,017 | USD | `dead * comair_paid / comair_suits * cpi(2008, 2025) * range_estimate_low` Payments, low case. |
| `payments_central` | 587,753,361 | USD | `dead * comair_paid / comair_suits * cpi(2008, 2025)` Payments, central case. |
| `broker_expectation` | 900,000,000 | USD | [The Insurer via Slipcase, 2025](https://www.slipcase.com/view/insurer-in-full-airline-market-under-pressure-as-expected-losses-approach-annual-net-premium-levels) “overall loss of around $900mn” Broker expectation at $15M per passenger. This is a price per life, not a measured loss. |
| `jet_value_15y` | 6,300,000 | USD | [TrueNoord, CRJ700 market value, 2025](https://www.truenoord.com/wp-content/uploads/2025/06/Regional-Jet-Market-Report_4-pages.pdf) Read off a chart, for a 15-year-old aircraft. |
| `age` | 20 | years | **Our judgement.** The jet was about 20 years old. |
| `helicopter_part_left` | 0.5 | share | **Our judgement.** Allowance. The helicopter was more than 20 years old, but the army renews such helicopters and flies them for 30 years and more. No market value was found. |
| `jet_value` | 3,310,000 | USD | `jet_value_10y - (jet_value_10y - jet_value_15y) * (age - 10) / 5` Straight line through the two values. |
| `helicopter_new` | 14,750,791 | USD | `helicopter_new_2007 * cpi(2007, 2025)` Price new in 2025 dollars. |
| `faa_major_2023` | 5,616,743 | USD 2023 | [FAA benefit-cost guidance, accident investigation costs](https://www.faa.gov/regulations_policies/policy_guidance/benefit_cost/econ-value-section-8-accident-investigation-costs.pdf) “Major ... Total Public and Private Sector Accident Investigation Cost ($2023) $5,616,743” Average public and private cost of investigating a major accident. |
| `faa_older_2002` | 8,546,900 | USD 2002 | [Older FAA values, report by GRA, 2007](http://large.stanford.edu/courses/2025/ph240/ameglio1/docs/gra-oct07.pdf) Average cost of investigating a major accident in an earlier guide of the FAA. Used in the high case. |
| `people_on_board` | 67 | people | **Our judgement.** All on board and, where the crash killed people on the ground, those too. |
| `cost_per_person_2020` | 10,000 | USD 2020 a person | **Our judgement.** Allowance. Rescue, identification and return of the dead. The Dutch state spent about ten times that for each victim of flight MH17, which is an extreme case. |
| `responders` | 2,000 | people | US Army Corps of Engineers, as given in the basis (no link kept) More than 2,000 took part. |
| `responders_part` | 0.5 | share | **Our judgement.** Half of them present on an average day. |
| `response_days` | 13 | days | **Our judgement.** From 29 January to 11 February 2025. |
| `responder_day` | 1,000 | USD a day | **Our judgement.** Pay, food and equipment of a responder. |
| `salvage` | 5,000,000 | USD | **Our judgement.** Allowance. Two or three cranes on barges, divers and trucks for about ten days on a river. |
| `comair_paid` | 264,000,000 | USD | [Bloomberg, December 2009, from government records](https://www.bloomberg.com/news/articles/2009-12-23/u-s-helped-delta-insurers-pay-264-million-crash-settlements) “U.S. taxpayers paid a fifth of the $264 million to resolve lawsuits against Delta Air Lines Inc.’s Comair regional carrier” Crash of 2006 in Kentucky, most of it settled in 2008. |
| `comair_suits` | 45 | suits | [Bloomberg, December 2009](https://www.bloomberg.com/news/articles/2009-12-23/u-s-helped-delta-insurers-pay-264-million-crash-settlements) “Insurers for Delta’s Comair Inc. paid to settle 45 lawsuits” One for each dead passenger. |
| `dead` | 67 | people | [US accident board](https://www.ntsb.gov/news/Testimony/Pages/Homendy-20260212.aspx) “The 2 pilots, 2 flight attendants, and 60 passengers on board the airplane and all 3 crewmembers on board the helicopter died” |
| `payments_high` | 900,000,000 | USD | `broker_expectation` Payments, high case. |

Standard values from `data/cost_model.toml`: `legal_injury_central` = 0.25, `legal_injury_high` = 0.33, `legal_injury_low` = 0.1, `margin_airline` = 0.4, `range_allowance_high` = 2.5, `range_allowance_low` = 0.4, `range_estimate_low` = 0.6.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| American Airlines lost margin | A quarter is a loss to society. | Most passengers could book with rivals at once. |  |  |
| Jet and helicopter | Both are valued below their price new, the jet by a straight line and the helicopter at half. | The aircraft lost was older than the published values. | The ten-year jet value and the helicopter's cost new in 2025 dollars. | +$13.4M |
| Payments to families | The average of the Comair crash of 2006 is used for each of the dead. | It is the US crash with a total from government records that we found. In both crashes the US government carries part of the blame. | Use the amount that brokers expected. | +$78.1M |

## Lives and injuries

Deaths: 67 / 67 / 67 (low / central / high). Insurance Business

Serious injuries: 0 / 0 / 0 (low / central / high). No survivors.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Permanent limits on helicopter flights near the airport have no published cost.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [The Insurer via Slipcase](https://www.slipcase.com/view/insurer-in-full-airline-market-under-pressure-as-expected-losses-approach-annual-net-premium-levels) | insured | USD 900,000,000 (2025) | Broker expectation at $15M per passenger. This is a price per life, not a measured loss. |
| [American Airlines annual report 2025](https://filingspy.com/securities/AAL/filings/0000006201-26-000014/II/item_7) | business_interruption | USD 200,000,000 (2025) | Revenue lost by one airline in the first quarter. Much of it went to other airlines. |
| [Congressional Budget Office, UH-60L](https://www.cbo.gov/sites/default/files/110th-congress-2007-2008/reports/11-30-helicopters.pdf) | direct_damage | USD 9,500,000 (2007) | Average purchase cost of this helicopter model when new. |
| [TrueNoord, CRJ700 market value](https://www.truenoord.com/wp-content/uploads/2025/06/Regional-Jet-Market-Report_4-pages.pdf) | direct_damage | USD 9,290,000 (2024) | Ten-year-old aircraft, December 2024. The chart puts a 15-year-old one near $6.3M. The aircraft lost was about 20 years old. |
