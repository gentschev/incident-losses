# Deepwater Horizon explosion and Macondo blowout

`deepwater-horizon-2010` · environmental · started 2010-04-20 · confidence medium

A well blowout destroyed the rig, killed 11 and released oil for about three months.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $38.1B | $57.7B | $83.7B |
| Loss to society | $36B | $46.6B | $67.5B |
| Loss to those harmed, lives and injuries priced | $38.2B | $57.8B | $83.9B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Drilling rig: property_damage | 432.6 | 826.8 | 826.8 | 1 | adopted |
| 2 | Oil lost into the sea: property_damage | 282.0 | 352.9 | 543.3 | 1 | calculated |
| 3 | Spill response: response_cleanup | 20,051.9 | 20,051.9 | 20,051.9 | 1 | adopted |
| 4 | Harm to nature: environmental_damage | 11,953.1 | 11,953.1 | 23,363.0 | 1 | adjusted |
| 5 | Lost profit and earnings, first claims fund: business_interruption | 4,346.9 | 8,693.8 | 16,967.0 | 0.5 | calculated |
| 6 | Lost profit and earnings, class settlement: business_interruption | 0.0 | 13,488.0 | 15,416.8 | 0.5 | calculated |
| 7 | Shores, wetlands and vessels: property_damage | 478.1 | 598.3 | 684.6 | 1 | adopted |
| 8 | Lawyers: legal_admin | 584.1 | 1,765.8 | 5,840.7 | 1 | calculated |

### 1. Drilling rig

The rig: insured value of $560M (Transocean annual report 2010). Low is its book value of about $293M, from the gain of $267M that Transocean reported on the insurance payment.

| | Formula | Gives | Stored, USD of 2010 |
|---|---|---|---|
| low | `rig_insured - rig_gain` | 293,000,000 | 293,000,000 |
| central | `rig_insured` | 560,000,000 | 560,000,000 |
| high | `rig_insured` | 560,000,000 | 560,000,000 |

To 2025 US dollars: multiply by 1.4764 (US consumer prices).

### 2. Oil lost into the sea

Oil lost into the sea: 3.19 million barrels in the court finding, at $75, the average price of May to July 2010 (Energy Information Administration). Low uses $60, for the cost of producing it. High uses 4.9 million barrels, the government estimate.

| | Formula | Gives | Stored, USD of 2010 |
|---|---|---|---|
| low | `barrels_court * price_low` | 191,400,000 | 191,000,000 |
| central | `barrels_court * price` | 239,250,000 | 239,000,000 |
| high | `barrels_government * price` | 367,500,000 | 368,000,000 |

To 2025 US dollars: multiply by 1.4764 (US consumer prices).

### 3. Spill response

BP's reported cost of the spill response, $14.3B (BP annual reports). It is money spent, so there is no range.

| | Formula | Gives | Stored, USD of 2012 |
|---|---|---|---|
| low | `response_bp` | 14,300,000,000 | 14,300,000,000 |
| central | `response_bp` | 14,300,000,000 | 14,300,000,000 |
| high | `response_bp` | 14,300,000,000 | 14,300,000,000 |

To 2025 US dollars: multiply by 1.4022 (US consumer prices).

### 4. Harm to nature

Natural resource damages in the 2016 consent decree, $8.8B, used as the cost of restoring what was harmed. High is the public's willingness to pay to prevent the injury, $17.2B (Bishop and others 2017).

| | Formula | Gives | Stored, USD of 2015 |
|---|---|---|---|
| low | `nature_damages` | 8,800,000,000 | 8,800,000,000 |
| central | `nature_damages` | 8,800,000,000 | 8,800,000,000 |
| high | `willing_to_pay` | 17,200,000,000 | 17,200,000,000 |

To 2025 US dollars: multiply by 1.3583 (US consumer prices).

### 5. Lost profit and earnings, first claims fund

Lost profit and earnings of fisheries, tourism and other firms and workers. Central is the $6.2B paid by the first claims fund (National Oceanic and Atmospheric Administration). High adds $4.9B paid to states and $1.0B to local governments. Low is a forecast of all lost fishery profits, $1.9B, and wages, $1.2B (Sumaila and others 2012), and covers the next row too. Share 0.5 because other places took part of the trips and catch.

| | Formula | Gives | Stored, USD of 2012 |
|---|---|---|---|
| low | `fishery_profit + fishery_wages` | 3,100,000,000 | 3,100,000,000 |
| central | `first_fund` | 6,200,000,000 | 6,200,000,000 |
| high | `first_fund + paid_states + paid_local` | 12,100,000,000 | 12,100,000,000 |

To 2025 US dollars: multiply by 1.4022 (US consumer prices).

### 6. Lost profit and earnings, class settlement

The same losses, paid under the class settlement of 2012: $9.93B by July 2017 for seafood, other lost earnings and people's own catch (court statistics). That was 93 percent of all payments; 4 percent was for property and 3 percent for hired boats. High is the same share of the $12.2B paid by July 2020. Many claims were paid without proof that the spill was the cause, so the later payments are left to the high case. Low is in the row above.

| | Formula | Gives | Stored, USD of 2015 |
|---|---|---|---|
| low | `0` | 0 | 0 |
| central | `class_lost_earnings` | 9,931,201,384 | 9,930,000,000 |
| high | `class_lost_earnings / class_all_2017 * class_all_2020` | 11,371,043,102 | 11,350,000,000 |

To 2025 US dollars: multiply by 1.3583 (US consumer prices).

### 7. Shores, wetlands and vessels

Damage to shores, wetlands and vessels and loss on property sales, paid under the class settlement by July 2017: $161.0M coastal, $226.1M wetlands, $40.5M sales and $12.9M vessels (court statistics). High raises it by the growth of all payments under the settlement to July 2020, $12.2B. Low is the standard range for a sum that was paid, because the amounts per foot of shore were fixed by a table. The payments for hired boats are part of the spill response.

| | Formula | Gives | Stored, USD of 2015 |
|---|---|---|---|
| low | `(coastal + wetlands + home_sales + vessels) * range_reported_low` | 352,400,000 | 352,000,000 |
| central | `(coastal + wetlands + home_sales + vessels)` | 440,500,000 | 440,500,000 |
| high | `(coastal + wetlands + home_sales + vessels) / class_all_2017 * class_all_2020` | 504,364,406 | 504,000,000 |

To 2025 US dollars: multiply by 1.3583 (US consumer prices).

### 8. Lawyers

3 percent (1 to 10) of about $43B in fines and settlements.

| | Formula | Gives | Stored, USD of 2015 |
|---|---|---|---|
| low | `legal_other_low * all_settlements` | 431,250,000 | 430,000,000 |
| central | `legal_other_central * all_settlements` | 1,293,750,000 | 1,300,000,000 |
| high | `legal_other_high * all_settlements` | 4,312,500,000 | 4,300,000,000 |

To 2025 US dollars: multiply by 1.3583 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `rig_insured` | 560,000,000 | USD | [Transocean, annual report 2010](https://www.sec.gov/Archives/edgar/data/1451505/000145150511000032/form10_k2010.htm) “insured value was $560 million, which was not subject to a deductible” |
| `rig_gain` | 267,000,000 | USD | [Transocean, annual report 2010](https://www.sec.gov/Archives/edgar/data/1451505/000145150511000032/form10_k2010.htm) “we recognized a gain on the loss of the rig in the amount of $267 million” Insured value less this gain is the book value. |
| `barrels_court` | 3,190,000 | barrels | [US District Court, January 2015, via Bellona, January 2015](https://eu.bellona.org/2015/01/19/bps-faces-billion-dollar-reckoning-new-orleans-court) “responsible for spilling 3.19 million barrels of oil in the 2010 Deepwater Horizon disaster” |
| `barrels_government` | 4,900,000 | barrels | [US government estimate, via Bellona, January 2015](https://eu.bellona.org/2015/01/19/bps-faces-billion-dollar-reckoning-new-orleans-court) “the 4.9 million barrels experts for the federal government estimated” |
| `price` | 75 | USD a barrel | [US Energy Information Administration, monthly price of WTI crude oil](https://www.eia.gov/dnav/pet/hist/rwtcm.htm) “2010 \| 78.33 \| 76.39 \| 81.20 \| 84.29 \| 73.74 \| 75.34 \| 76.32” Average of May, June and July 2010, 73.74, 75.34 and 76.32, rounded. |
| `price_low` | 60 | USD a barrel | **Our judgement.** Takes off the cost of producing the oil. No source for the amount. |
| `response_bp` | 14,300,000,000 | USD | [BP, annual filing 2017](https://www.sec.gov/Archives/edgar/data/313807/000162828018003778/R8.htm) Line for the spill response in the table of the total charge of $65.8B. |
| `nature_damages` | 8,800,000,000 | USD | [US Department of Justice 2015, agreement with BP](https://www.justice.gov/opa/file/625011/dl) “$8.1 billion in natural resource damages (this includes $1 billion already committed for early restoration), plus an additional $700 million” $8.1B and $0.7B. |
| `willing_to_pay` | 17,200,000,000 | USD | [Bishop and others, Science, 2017](https://www.science.org/doi/10.1126/science.aam8124) “support investing at least $17.2 billion to prevent such injuries” What US households would pay to prevent the injury. |
| `fishery_profit` | 1,900,000,000 | USD | [Sumaila and others, Canadian Journal of Fisheries and Aquatic Sciences, 2012](https://doi.org/10.1139/f2011-171) “US$3.7, US$1.9, US$1.2, and US$8.7 billion” Forecast for seven years. |
| `fishery_wages` | 1,200,000,000 | USD | [Sumaila and others, Canadian Journal of Fisheries and Aquatic Sciences, 2012](https://doi.org/10.1139/f2011-171) “US$3.7, US$1.9, US$1.2, and US$8.7 billion” Forecast for seven years. |
| `first_fund` | 6,200,000,000 | USD | [US National Oceanic and Atmospheric Administration, settlements explained](https://www.noaa.gov/explainers/deepwater-horizon-oil-spill-settlements-where-money-went) Gulf Coast Claims Facility and its forerunner, to 2012. Wikipedia gives more than $6.2B as well. |
| `paid_states` | 4,900,000,000 | USD | [BP, Gulf Science Data](http://gulfsciencedata.bp.com) “a total of $4.9 billion to be paid over 18 years to settle economic and other claims made by the five Gulf Coast states” |
| `paid_local` | 1,000,000,000 | USD | [BP, Gulf Science Data](http://gulfsciencedata.bp.com) “up to $1 billion to resolve claims made by more than 400 local government entities” |
| `class_seafood` | 2,234,201,384 | USD | [US District Court, Eastern District of Louisiana, claims statistics of July 2017](https://storage.courtlistener.com/recap/gov.uscourts.laed.142011/gov.uscourts.laed.142011.23097.1.pdf) “$2,234,201,384” Paid under the class settlement by July 2017. |
| `class_business` | 7,245,000,000 | USD | [US District Court, Eastern District of Louisiana, claims statistics of July 2017](https://storage.courtlistener.com/recap/gov.uscourts.laed.142011/gov.uscourts.laed.142011.23097.1.pdf) Other lost earnings of firms and people. Our sum of several lines. |
| `class_own_catch` | 452,000,000 | USD | [US District Court, Eastern District of Louisiana, claims statistics of July 2017](https://storage.courtlistener.com/recap/gov.uscourts.laed.142011/gov.uscourts.laed.142011.23097.1.pdf) What people catch for their own use. |
| `class_lost_earnings` | 9,931,201,384 | USD | `class_seafood + class_business + class_own_catch` $9.93B, 93 percent of all payments. |
| `class_all_2017` | 10,655,192,826 | USD | [US District Court, Eastern District of Louisiana, claims statistics of July 2017](https://storage.courtlistener.com/recap/gov.uscourts.laed.142011/gov.uscourts.laed.142011.23097.1.pdf) “$10,655,192,826” |
| `class_all_2020` | 12,200,000,000 | USD | [US District Court, Eastern District of Louisiana, July 2020](https://www.govinfo.gov/content/pkg/USCOURTS-laed-2_10-md-02179/pdf/USCOURTS-laed-2_10-md-02179-107.pdf) “it has paid $12.2 billion to some 134,000 claimants” |
| `coastal` | 161,000,000 | USD | [US District Court, Eastern District of Louisiana, claims statistics of July 2017](https://storage.courtlistener.com/recap/gov.uscourts.laed.142011/gov.uscourts.laed.142011.23097.1.pdf) |
| `wetlands` | 226,100,000 | USD | [US District Court, Eastern District of Louisiana, claims statistics of July 2017](https://storage.courtlistener.com/recap/gov.uscourts.laed.142011/gov.uscourts.laed.142011.23097.1.pdf) |
| `home_sales` | 40,500,000 | USD | [US District Court, Eastern District of Louisiana, claims statistics of July 2017](https://storage.courtlistener.com/recap/gov.uscourts.laed.142011/gov.uscourts.laed.142011.23097.1.pdf) Loss on sales of homes. |
| `vessels` | 12,900,000 | USD | [US District Court, Eastern District of Louisiana, claims statistics of July 2017](https://storage.courtlistener.com/recap/gov.uscourts.laed.142011/gov.uscourts.laed.142011.23097.1.pdf) |
| `water_penalty` | 5,500,000,000 | USD | [US Department of Justice 2015, agreement with BP](https://www.justice.gov/opa/file/625011/dl) “A $5.5 billion Clean Water Act penalty” |
| `criminal` | 4,000,000,000 | USD | [PBS Frontline, November 2012](https://www.pbs.org/wgbh/frontline/article/bp-to-pay-record-4-5-billion-for-2010-gulf-oil-spill) “BP will pay $4 billion over five years” |
| `securities` | 525,000,000 | USD | [PBS Frontline, November 2012](https://www.pbs.org/wgbh/frontline/article/bp-to-pay-record-4-5-billion-for-2010-gulf-oil-spill) “an addition $525 million over three years to settle claims with the Securities and Exchange Commission” |
| `all_settlements` | 43,125,000,000 | USD | `water_penalty + criminal + securities + first_fund + class_all_2020 + paid_states + paid_local + nature_damages` About $43B. The parts are from the working papers. |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01, `range_reported_low` = 0.8.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| the whole record | The $65.8B that BP reports is not used. | It mixes real cost with penalties and settlements. | Use it as the total. | not worked out |
| Lost profit and earnings, class settlement | What was paid on claims stands for lost profit. | No study of all lost profit is on record. | Use only the forecast for fisheries, which is the low case of the row above. *Disputed:* A reviewer would use what was paid by type of claim and not the early forecast of $7.8B by BP, which mixed economic, property and medical claims. The row was changed to that. | −$13.5B |
| Lost profit and earnings, class settlement | Payments after July 2017 are only in the high case. | Many claims were paid without proof of cause. | Include them. | +$1.96B |
| Harm to nature | The settlement of $8.8B for natural resources is taken as the cost of restoring what was harmed. | It pays for restoration. | Use what households would pay to prevent the injury. | +$11.4B |
| Lost profit and earnings, first claims fund | Half is a loss to society. | Other places took part of the trips and of the catch. |  |  |
| the whole record | The pause in deep-water drilling is left out. | It was a decision of the government after the spill. |  |  |

## Lives and injuries

Deaths: 11 / 11 / 11 (low / central / high). rig crew

Serious injuries: 17 / 17 / 17 (low / central / high). injured

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

BP's $65.8B mixes real cost with penalties and settlements and is not used. Payments to businesses and workers stand in for lost profit; many were made without proof that the spill was the cause, and one study found no net loss of jobs in Louisiana. The US government's pause in deep-water drilling is a policy reaction and is left out. Published totals up to $145B include market value and hidden costs.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [BP 2017 annual filing (SEC)](https://www.sec.gov/Archives/edgar/data/313807/000162828018003778/R8.htm) | total_economic | USD 65,800,000,000 (2015) | Pre-tax charge: spill response 14.3B, environmental 8.5B, litigation and claims 41.8B, CWA penalty 4.1B, less recoveries; includes fines and settlements |
| [Bishop et al, Science](https://www.science.org/doi/10.1126/science.aam8124) | other | USD 17,200,000,000 (2015) | Lower bound of what US households would pay to prevent the natural resource injury: $153 times 112.6 million households. Covers use and nonuse value. |
| [Sumaila et al, Canadian Journal of Fisheries and Aquatic Sciences](https://doi.org/10.1139/f2011-171) | business_interruption | USD 8,700,000,000 (2010) | Seven-year present value of Gulf fisheries economic impact; a forecast |
| [Marsh, 100 Largest Losses in the Hydrocarbon Industry, 29th edition](https://assets-usa.mkt.dynamics.com/f8e4c16b-724b-4dd9-ab8b-d4814f7b9f23/digitalassets/docs/a78dd833-1329-f111-8342-7c1e5246c77a) | direct_damage | USD 830,000,000 (2025) | Property damage, debris removal and clean-up only; original loss US$560M; excludes business interruption, deaths, liability |
| [Transocean annual report 2010](https://www.sec.gov/Archives/edgar/data/1451505/000145150511000032/form10_k2010.htm) | insured | USD 560,000,000 (2010) | Hull insurance of the rig. |
| [NOAA, settlements explained](https://www.noaa.gov/explainers/deepwater-horizon-oil-spill-settlements-where-money-went) | settlement_compensation | USD 7,800,000,000 (2012) | BP's own forecast of March 2012 for the class settlement: economic, property and medical claims. The first claims fund had paid about $6.2B before. |
| [US District Court, Eastern District of Louisiana, MDL 2179](https://www.govinfo.gov/content/pkg/USCOURTS-laed-2_10-md-02179/pdf/USCOURTS-laed-2_10-md-02179-107.pdf) | settlement_compensation | USD 12,200,000,000 (2015) | Paid under the economic class settlement by July 2020. |
| [US Bureau of Ocean Energy Management, via NOAA](https://oceanservice.noaa.gov/education/tutorial-coastal/oil-spills/os05.html) | business_interruption | USD 7,500,000 to 141,100,000 (2010) | Lost revenue of fishers in the first eight months; far below what was paid in claims. |
| [US District Court, Eastern District of Louisiana, claims statistics of July 2017](https://storage.courtlistener.com/recap/gov.uscourts.laed.142011/gov.uscourts.laed.142011.23097.1.pdf) | settlement_compensation | USD 10,655,192,826 (2015) | Paid under the economic class settlement by claim type: seafood $2,234M, other lost earnings $7,245M, own catch $452M, property $441M, hired boats $283M. |
