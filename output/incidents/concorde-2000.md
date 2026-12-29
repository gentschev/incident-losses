# Concorde Air France 4590

`concorde-2000` · transport · started 2000-07-25 · confidence low

Runway debris burst a tyre and set the aircraft on fire; the type was withdrawn in 2003.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $193M | $284M | $434M |
| Loss to society | $162M | $230M | $345M |
| Loss to those harmed, lives and injuries priced | $429M | $853M | $2.04B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Aircraft, hotel and cargo: property_damage | 52.3 | 65.4 | 94.2 | 1 | calculated |
| 2 | Investigation and emergency services: response_cleanup | 6.1 | 15.3 | 38.1 | 1 | assumed |
| 3 | Changes to the other Concordes: response_cleanup | 65.5 | 88.9 | 111.3 | 1 | calculated |
| 4 | Lost profit of British Airways: business_interruption | 63.6 | 106.1 | 176.8 | 0.5 | calculated |
| 5 | Criminal trial and appeal: legal_admin | 5.9 | 7.8 | 13.3 | 1 | adjusted |
| 6 | Payments to families: death_injury_compensation (beside the loss, not added) | 181.8 | 200.0 | 272.7 | 0 | adjusted |

### 1. Aircraft, hotel and cargo

Hull insured for $30M (Business Insurance 2000). $5M is our allowance for the hotel of about 40 rooms that was destroyed and for cargo and baggage. High takes the hull at 30 million pounds, the figure of the Guardian. Low is the standard range for a booked sum.

| | Formula | Gives | Stored, USD of 2000 |
|---|---|---|---|
| low | `(hull + hotel_cargo) * range_reported_low` | 28,000,000 | 28,000,000 |
| central | `hull + hotel_cargo` | 35,000,000 | 35,000,000 |
| high | `hull_guardian / fx("GBP", 2000) + hotel_cargo` | 50,390,529 | 50,400,000 |

To 2025 US dollars: multiply by 1.8696 (US consumer prices).

### 2. Investigation and emergency services

No figure found. Accident investigation at the Federal Aviation Administration average for a major accident, $3.2M in 2000 prices, plus $5M as our allowance for emergency services and clearing the site. Low and high are the standard range for an allowance. High leaves room for the separate judicial inquiry, which led to a trial ten years later.

| | Formula | Gives | Stored, USD of 2000 |
|---|---|---|---|
| low | `(investigation * cpi(2023, 2000) + site_allowance) * range_allowance_low` | 3,269,704 | 3,270,000 |
| central | `(investigation * cpi(2023, 2000) + site_allowance)` | 8,174,259 | 8,170,000 |
| high | `(investigation * cpi(2023, 2000) + site_allowance) * range_allowance_high` | 20,435,648 | 20,400,000 |

To 2025 US dollars: multiply by 1.8696 (US consumer prices).

### 3. Changes to the other Concordes

New tyres and fuel tank linings for the remaining Concordes, a repair of the faulty type: about $25M at British Airways (17 million pounds) and a similar sum at Air France. Low uses the $11M Air France had set aside. High is the standard range for a reported cost, for overruns.

| | Formula | Gives | Stored, USD of 2001 |
|---|---|---|---|
| low | `ba_changes + af_set_aside` | 36,000,000 | 36,000,000 |
| central | `2 * ba_changes_gbp / fx("GBP", 2001)` | 48,945,160 | 48,900,000 |
| high | `2 * ba_changes_gbp / fx("GBP", 2001) * range_reported_high` | 61,181,450 | 61,200,000 |

To 2025 US dollars: multiply by 1.8182 (US consumer prices).

### 4. Lost profit of British Airways

British Airways earned about 30 million pounds a year from Concorde before the crash and lost 15 months of it. Air France's Concorde flights lost money, so nothing is added for them. High uses 50 million pounds a year, the profit of the best years. Low is the standard range for an estimate. Share 0.5 because other first class flights took part of the passengers.

| | Formula | Gives | Stored, GBP of 2000 |
|---|---|---|---|
| low | `profit_year * months_out / 12 * range_estimate_low` | 22,500,000 | 22,500,000 |
| central | `profit_year * months_out / 12` | 37,500,000 | 37,500,000 |
| high | `profit_year_high * months_out / 12` | 62,500,000 | 62,500,000 |

To 2025 US dollars: divide by 0.6609 GBP for a dollar, then multiply by 1.8696 (US consumer prices).

### 5. Criminal trial and appeal

The criminal trial was expected to cost more than 3 million euros (BBC 2010). The appeal of 2012 is our allowance of 1 million. Low is the trial alone. High is the standard range for an estimate, because the BBC gives a lower bound.

| | Formula | Gives | Stored, EUR of 2010 |
|---|---|---|---|
| low | `trial` | 3,000,000 | 3,000,000 |
| central | `trial + appeal` | 4,000,000 | 4,000,000 |
| high | `(trial + appeal) * range_estimate_high` | 6,800,000 | 6,800,000 |

To 2025 US dollars: divide by 0.7543 EUR for a dollar, then multiply by 1.4764 (US consumer prices).

### 6. Payments to families

About $100M paid to relatives of the 100 passengers (Die Welt 2001). $10M is our allowance for the crew and the four people killed on the ground. High is the top of an early insurance estimate for all liability.

| | Formula | Gives | Stored, USD of 2001 |
|---|---|---|---|
| low | `paid_passengers` | 100,000,000 | 100,000,000 |
| central | `paid_passengers + paid_others` | 110,000,000 | 110,000,000 |
| high | `liability_high` | 150,000,000 | 150,000,000 |

To 2025 US dollars: multiply by 1.8182 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `hull` | 30,000,000 | USD | [Business Insurance](https://www.businessinsurance.com/concordes-first-disaster/) “The hull of the Air France Concorde was insured for $30 million” |
| `hotel_cargo` | 5,000,000 | USD | **Our judgement.** Allowance. The hotel of about 40 rooms that was destroyed, and cargo and baggage. A small hotel at about $100,000 a room is $4M. |
| `investigation` | 5,616,743 | USD | [US Federal Aviation Administration, economic values, section 8](https://www.faa.gov/regulations_policies/policy_guidance/benefit_cost/econ-value-section-8-accident-investigation-costs.pdf) “$1,339,801 $4,019,404 $233,735 $5,616,743” Average major accident, public and private cost, 2023 prices. |
| `site_allowance` | 5,000,000 | USD | **Our judgement.** Allowance. Fire brigades and ambulances for some days, and clearing the burnt hotel and the ground. Of the same order as an average investigation, $3.2M. |
| `ba_changes` | 25,000,000 | USD | [Smithsonian Air and Space](https://www.smithsonianmag.com/air-space-magazine/the-concorde-redemption-2394800/) “British Airways, which is spending nearly $25 million to modify the Concorde” |
| `af_set_aside` | 11,000,000 | USD | [Smithsonian Air and Space](https://www.smithsonianmag.com/air-space-magazine/the-concorde-redemption-2394800/) “has indicated that it has set aside $11 million for costs related to resuming service” Air France. |
| `ba_changes_gbp` | 17,000,000 | GBP | [BBC News 2001](http://newsimg.bbc.co.uk/1/hi/uk/1442061.stm) British Airways. The Washington Times wrote that Air France spent about the same, so it is doubled. |
| `profit_year` | 30,000,000 | GBP a year | [Former British Airways manager, via Wikipedia](https://en.wikipedia.org/wiki/Air_France_Flight_4590) “made a net average profit of about £30M” |
| `months_out` | 15 | months | [Wikipedia, Air France Flight 4590](https://en.wikipedia.org/wiki/Air_France_Flight_4590) No flights from August 2000 to November 2001. |
| `trial` | 3,000,000 | EUR | [BBC News, February 2010](http://news.bbc.co.uk/2/hi/europe/8492561.stm) “last four months and cost more than 3m euros” |
| `appeal` | 1,000,000 | EUR | **Our judgement.** Allowance. The appeal of 2012 was shorter than the trial. |
| `paid_passengers` | 100,000,000 | USD | [Die Welt 2001](https://www.welt.de/print-welt/article461741/Concorde-Unglueck-Entschaedigung-wird-ausgezahlt.html) “insgesamt rund 100 Millionen Dollar auf die Konten der Opferfamilien” Relatives of the 100 passengers. |
| `paid_others` | 10,000,000 | USD | **Our judgement.** Allowance. The crew of nine and the four people killed on the ground, at somewhat less than the $1M paid for each passenger. |
| `liability_high` | 150,000,000 | USD | [Business Insurance](https://www.businessinsurance.com/concordes-first-disaster/) “liability claims would probably not exceed $150 million” |
| `hull_guardian` | 30,000,000 | GBP | [The Guardian, 27 July 2000](https://www.theguardian.com/world/2000/jul/27/concorde.angeliquechrisafis) “The Concorde was insured for around £30m in the French market” Business Insurance has the same number in dollars. One of the two may have mixed up the currency. |
| `profit_year_high` | 50,000,000 | GBP a year | [ConcordeSST](http://www.concordesst.com/retire/faq_r.html) “operating profit of £30-50 Million a year for British Airways in the boom years” Best years. |

Standard values from `data/cost_model.toml`: `range_allowance_high` = 2.5, `range_allowance_low` = 0.4, `range_estimate_high` = 1.7, `range_estimate_low` = 0.6, `range_reported_high` = 1.25, `range_reported_low` = 0.8.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Changes to the other Concordes | New tyres and tank linings count as loss. | They repaired a faulty type. | Treat them as an improvement and leave them out. | −$88.9M |
| the whole record | The end of Concorde flights in 2003 is left out. | Weak demand after 2001 also played a part. | Count the profit lost after 2003. | not worked out |

## Lives and injuries

Deaths: 113 / 113 / 113 (low / central / high). Wikipedia list: 109 aboard, 4 on ground

Serious injuries: not known (low / central / high). not sourced

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The change to tyres and fuel tanks repaired the faulty type and counts as loss, as do the 15 months without flights. The end of Concorde flights in 2003 is left out: weak demand after 2001 also played a part.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [BigTV top-10 claims list](https://english.bigtvlive.com/travel/top-10-highest-insurance-claims-in-aviation-history/) | insured | USD 150,000,000 (2000) | Weak secondary list. |
| [Business Insurance](https://www.businessinsurance.com/concordes-first-disaster/) | insured | USD 30,000,000 (2000) | Hull insurance only. |
| [Die Welt, payments to families](https://www.welt.de/print-welt/article461741/Concorde-Unglueck-Entschaedigung-wird-ausgezahlt.html) | settlement_compensation | USD 100,000,000 (2001) | About 700 relatives of the passengers. L'Express and the Irish Times report the same total. |
| [Smithsonian Air and Space](https://www.smithsonianmag.com/air-space-magazine/the-concorde-redemption-2394800/) | policy_induced | USD 25,000,000 (2001) | British Airways only. Air France had set aside $11M; the Washington Times says Air France was spending about the same as British Airways. |
| [BBC News, trial](http://news.bbc.co.uk/2/hi/europe/8492561.stm) | other | EUR 3,000,000 (2010) | Expected cost of the first criminal trial. |
| [Jock Lowe, British Airways, via Wikipedia](https://en.wikipedia.org/wiki/Air_France_Flight_4590) | business_interruption | GBP 30,000,000 (2000) | Yearly profit of the Concorde operation before the crash. |
