# Boeing 737 MAX crashes (Lion Air 610, Ethiopian 302) and grounding

`boeing-737-max-2018` · transport · started 2018-10-29 · confidence low

Two crashes linked to the MCAS flight-control function killed 346 people and led to a worldwide grounding of about 20 months. The loss is mostly the cost of the grounding, because the aircraft type itself was faulty.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $19.3B | $23.3B | $31.4B |
| Loss to society | $13.9B | $17.6B | $24.2B |
| Loss to those harmed, lives and injuries priced | $20B | $25.1B | $36.3B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Two aircraft: property_damage | 125.9 | 136.0 | 151.1 | 1 | calculated |
| 2 | Investigations and sea search: response_cleanup | 12.8 | 21.4 | 36.4 | 1 | calculated |
| 3 | Airlines: lost profit from the grounding: business_interruption | 10,896.8 | 11,481.5 | 14,305.2 | 0.5 | calculated |
| 4 | Building aircraft at an abnormally low rate: other_loss | 4,975.7 | 5,771.8 | 6,219.7 | 1 | adopted |
| 5 | Storage, training and software: response_cleanup | 1,143.2 | 1,143.2 | 1,143.2 | 1 | adopted |
| 6 | Dearer production of aircraft on order: other_loss | 1,965.4 | 3,918.4 | 7,836.8 | 1 | adjusted |
| 7 | Lawyers: legal_admin | 205.2 | 837.2 | 1,666.9 | 1 | calculated |
| 8 | Payments to families: death_injury_compensation (beside the loss, not added) | 2,935.7 | 4,179.6 | 5,423.5 | 0 | calculated |

### 1. Two aircraft

Two nearly new aircraft at $50M to $60M each: hull insurance for the Ethiopian aircraft (Insurance Insider) and a new-aircraft market value of $52.7M in October 2018 (Aircraft Value Analysis Company). Low and high take both aircraft at the ends of the insurance range.

| | Formula | Gives | Stored, USD of 2019 |
|---|---|---|---|
| low | `2 * hull_low` | 100,000,000 | 100,000,000 |
| central | `mean(hull_low, hull_high) + market_value` | 107,700,000 | 108,000,000 |
| high | `2 * hull_high` | 120,000,000 | 120,000,000 |

To 2025 US dollars: multiply by 1.2593 (US consumer prices).

### 2. Investigations and sea search

Two investigations at the average Federal Aviation Administration cost of a major accident ($4.7M each in 2019 prices), $2.6M for the airline's search for the voice recorder off Java, and $5M as our allowance for Indonesia's sea search and recovery. Low and high are the standard range for our own calculation.

| | Formula | Gives | Stored, USD of 2019 |
|---|---|---|---|
| low | `(2 * investigation * cpi(2023, 2019) + recorder_search + sea_search) * range_estimate_low` | 10,215,203 | 10,200,000 |
| central | `(2 * investigation * cpi(2023, 2019) + recorder_search + sea_search)` | 17,025,338 | 17,000,000 |
| high | `(2 * investigation * cpi(2023, 2019) + recorder_search + sea_search) * range_estimate_high` | 28,943,075 | 28,900,000 |

To 2025 US dollars: multiply by 1.2593 (US consumer prices).

### 3. Airlines: lost profit from the grounding

Boeing's payments and price cuts to airlines for grounded and late aircraft: $6,110M first estimate plus changes of $2,649M in 2019, $498M in 2020, minus $14M in 2021 and minus $16M in 2022 (Boeing annual reports). They stand in for the airlines' lost profit. Southwest put its own at $828M and American at $540M for 2019. Low is the 2019 charge, with the $500M that insurers paid added back. High is the standard range for a booked cost, for losses Boeing did not cover. Share 0.5 because other flights and airlines carried part of the passengers.

| | Formula | Gives | Stored, USD of 2020 |
|---|---|---|---|
| low | `first_estimate + change_2019` | 8,759,000,000 | 8,760,000,000 |
| central | `first_estimate + change_2019 + change_2020 + change_2021 + change_2022` | 9,227,000,000 | 9,230,000,000 |
| high | `(first_estimate + change_2019 + change_2020 + change_2021 + change_2022) * range_reported_high` | 11,533,750,000 | 11,500,000,000 |

To 2025 US dollars: multiply by 1.2439 (US consumer prices).

### 4. Building aircraft at an abnormally low rate

Boeing's cost of making the 737 at an abnormally low rate and of the production stop: $2,567M in 2020, $1,887M in 2021 and $188M in 2022 (annual reports). Low is Boeing's forecast of January 2020, $4.0B, before the Covid-19 pandemic also cut demand. High is its forecast in the report for 2020, about $5B.

| | Formula | Gives | Stored, USD of 2020 |
|---|---|---|---|
| low | `abnormal_forecast` | 4,000,000,000 | 4,000,000,000 |
| central | `abnormal_2020 + abnormal_2021 + abnormal_2022` | 4,642,000,000 | 4,640,000,000 |
| high | `abnormal_forecast_2020` | 5,000,000,000 | 5,000,000,000 |

To 2025 US dollars: multiply by 1.2439 (US consumer prices).

### 5. Storage, training and software

Storage of parked aircraft, pilot training and the software correction: $328M in 2019, $416M in 2020 and $175M in 2021 (Boeing annual reports). This is repair of the faulty aircraft type.

| | Formula | Gives | Stored, USD of 2020 |
|---|---|---|---|
| low | `repair_2019 + repair_2020 + repair_2021` | 919,000,000 | 919,000,000 |
| central | `repair_2019 + repair_2020 + repair_2021` | 919,000,000 | 919,000,000 |
| high | `repair_2019 + repair_2020 + repair_2021` | 919,000,000 | 919,000,000 |

To 2025 US dollars: multiply by 1.2439 (US consumer prices).

### 6. Dearer production of aircraft on order

Boeing raised its estimate of the cost of building the aircraft on order by $6.3B because of the late return to service. The figure spreads fixed costs over a slower schedule, so part of it is accounting. Central takes half and low a quarter, which are our assumptions.

| | Formula | Gives | Stored, USD of 2020 |
|---|---|---|---|
| low | `programme_cost * real_low` | 1,575,000,000 | 1,580,000,000 |
| central | `programme_cost * real_central` | 3,150,000,000 | 3,150,000,000 |
| high | `programme_cost` | 6,300,000,000 | 6,300,000,000 |

To 2025 US dollars: multiply by 1.2439 (US consumer prices).

### 7. Lawyers

No total published. 25 percent (10 to 33) of the civil settlements with families beyond the two funds of 2019 and 2021, plus 3 percent (1 to 10) of the $1,770M airline fund and the $243.6M penalty in the 2021 agreement with the US Department of Justice. The settlements are confidential. The department says that the families were paid "several billion dollars"; we read that as $2B to $4B in all, with $3B in the middle, of which $550M came from the two funds.

| | Formula | Gives | Stored, USD of 2020 |
|---|---|---|---|
| low | `legal_injury_low * (paid_low - fund_justice - fund_boeing) + legal_other_low * agreement` | 165,136,000 | 165,000,000 |
| central | `legal_injury_central * (paid_central - fund_justice - fund_boeing) + legal_other_central * agreement` | 672,908,000 | 673,000,000 |
| high | `legal_injury_high * (paid_high - fund_justice - fund_boeing) + legal_other_high * agreement` | 1,339,860,000 | 1,340,000,000 |

To 2025 US dollars: multiply by 1.2439 (US consumer prices).

### 8. Payments to families

The US Department of Justice says that most families settled their suits and were together paid "several billion dollars" by May 2025. We read that as $2B to $4B, with $3B in the middle, or about $8.7M for each of the 346 people killed. It includes the $500M fund of the 2021 agreement and the $50M for families in Boeing's own fund. The $444.5M fund of the 2025 agreement comes on top.

| | Formula | Gives | Stored, USD of 2020 |
|---|---|---|---|
| low | `paid_low + fund_2025 * cpi(2025, 2020)` | 2,357,334,961 | 2,360,000,000 |
| central | `paid_central + fund_2025 * cpi(2025, 2020)` | 3,357,334,961 | 3,360,000,000 |
| high | `paid_high + fund_2025 * cpi(2025, 2020)` | 4,357,334,961 | 4,360,000,000 |

To 2025 US dollars: multiply by 1.2439 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `hull_low` | 50,000,000 | USD | [Insurance Insider 2019](https://www.insuranceinsider.com/article/2876fhy9ajjsuvpfo70cp/ethiopian-airlines-crash-to-cost-aviation-market-at-least-50mn) “in the region of $50mn-$60mn” Ethiopian Airlines aircraft. |
| `hull_high` | 60,000,000 | USD | [Insurance Insider 2019](https://www.insuranceinsider.com/article/2876fhy9ajjsuvpfo70cp/ethiopian-airlines-crash-to-cost-aviation-market-at-least-50mn) “in the region of $50mn-$60mn” |
| `market_value` | 52,700,000 | USD | [Aircraft Value Analysis Company, in Aviation Strategy, November 2018](https://aviationstrategy.aero/newsletter/Nov-2018/5/Jet-values-and-lease-rates) “737 MAX 8 \| 52.7” New aircraft, end of October 2018. |
| `investigation` | 5,616,743 | USD | [US Federal Aviation Administration, economic values, section 8](https://www.faa.gov/regulations_policies/policy_guidance/benefit_cost/econ-value-section-8-accident-investigation-costs.pdf) “$1,339,801 $4,019,404 $233,735 $5,616,743” Average major accident, public and private cost, 2023 prices. |
| `recorder_search` | 2,600,000 | USD | [Reuters, December 2018](https://www.reuters.com/article/us-indonesia-crash-blackbox/hunt-for-lion-air-jets-black-box-delayed-by-bad-weather-idUSKBN1OG04R/) “it was funding a 38 billion rupiah ($2.6 million) search effort” |
| `sea_search` | 5,000,000 | USD | **Our judgement.** Allowance. The search of the Indonesian state for the wreck, the victims and the recorders, with several ships and divers for about two weeks. The airline's own later search with one hired ship for ten days cost $2.6M, so about twice that. |
| `first_estimate` | 6,110,000,000 | USD | [Boeing, annual report 2020](https://www.sec.gov/Archives/edgar/data/12927/000001292721000011/R20.htm) “Initial liability recorded in the second quarter of 2019 $6,110” |
| `change_2019` | 2,649,000,000 | USD | [Boeing, annual report 2020](https://www.sec.gov/Archives/edgar/data/12927/000001292721000011/R20.htm) “Changes in estimates 498 2,649” With the first estimate $8,759M. The charge of $8,259M in the report for 2019 is after $500M from insurers. |
| `change_2020` | 498,000,000 | USD | [Boeing, annual report 2020](https://www.sec.gov/Archives/edgar/data/12927/000001292721000011/R20.htm) “Changes in estimates 498 2,649” |
| `change_2021` | -14,000,000 | USD | [Boeing, annual report 2022](https://www.sec.gov/Archives/edgar/data/12927/000001292723000007/ba-20221231.htm) “Changes in estimates \| (16) \| (14)” |
| `change_2022` | -16,000,000 | USD | [Boeing, annual report 2022](https://www.sec.gov/Archives/edgar/data/12927/000001292723000007/ba-20221231.htm) “Changes in estimates \| (16) \| (14)” |
| `abnormal_forecast` | 4,000,000,000 | USD | [Boeing, annual report 2019](https://www.sec.gov/Archives/edgar/data/12927/000001292720000014/a201912dec3110k.htm) “expected to result in approximately $4.0 billion of abnormal production costs in 2020 and 2021” Made before the pandemic. |
| `abnormal_2020` | 2,567,000,000 | USD | [Boeing, annual report 2021](https://www.sec.gov/Archives/edgar/data/12927/000001292722000010/ba-20211231.htm) “expensed abnormal production costs of $1,887 and $2,567” |
| `abnormal_2021` | 1,887,000,000 | USD | [Boeing, annual report 2021](https://www.sec.gov/Archives/edgar/data/12927/000001292722000010/ba-20211231.htm) “expensed abnormal production costs of $1,887 and $2,567” |
| `abnormal_2022` | 188,000,000 | USD | [Boeing, annual report 2022](https://www.sec.gov/Archives/edgar/data/12927/000001292723000007/ba-20221231.htm) “We expensed abnormal production costs of $188 million and $1,887 million” |
| `repair_2019` | 328,000,000 | USD | [Boeing, annual report 2021](https://www.sec.gov/Archives/edgar/data/12927/000001292722000010/R21.htm) “additional expenses of $175, $416, and $328” |
| `repair_2020` | 416,000,000 | USD | [Boeing, annual report 2021](https://www.sec.gov/Archives/edgar/data/12927/000001292722000010/R21.htm) “additional expenses of $175, $416, and $328” |
| `repair_2021` | 175,000,000 | USD | [Boeing, annual report 2021](https://www.sec.gov/Archives/edgar/data/12927/000001292722000010/R21.htm) “additional expenses of $175, $416, and $328” |
| `programme_cost` | 6,300,000,000 | USD | [Boeing, annual report 2019](https://www.sec.gov/Archives/edgar/data/12927/000001292720000014/a201912dec3110k.htm) “by approximately $6.3 billion, which will be recorded in program inventory” |
| `real_central` | 0.5 | share | **Our judgement.** Part of the figure is accounting: it spreads fixed costs over a slower schedule. No source divides it. |
| `real_low` | 0.25 | share | **Our judgement.** Half of the central share, for the same reason. |
| `fund_airlines` | 1,770,000,000 | USD | [Boeing, annual report 2020](https://www.sec.gov/Archives/edgar/data/12927/000001292721000011/R20.htm) “$1.77 billion to the Company's airline customers for harm incurred as a result of the grounding” |
| `penalty` | 243,600,000 | USD | [Boeing, annual report 2020](https://www.sec.gov/Archives/edgar/data/12927/000001292721000011/R20.htm) “a $243.6 million criminal monetary penalty” |
| `agreement` | 2,013,600,000 | USD | `fund_airlines + penalty` Agreement with the US Department of Justice, January 2021, without the fund for families. |
| `fund_justice` | 500,000,000 | USD | [Boeing, annual report 2020](https://www.sec.gov/Archives/edgar/data/12927/000001292721000011/R20.htm) “$500 million in additional compensation to the heirs and/or beneficiaries” |
| `fund_boeing` | 50,000,000 | USD | [Wikipedia, Financial impact of the Boeing 737 MAX groundings](https://en.wikipedia.org/wiki/Financial_impact_of_the_Boeing_737_MAX_groundings) “it would set aside $100 million to help families of victims” Half of the $100M. The other half was set aside for community projects. |
| `abnormal_forecast_2020` | 5,000,000,000 | USD | [Boeing, annual report 2020](https://www.sec.gov/Archives/edgar/data/12927/000001292721000011/R20.htm) “we expect to incur approximately $5 billion of abnormal production costs” Forecast after the start of the pandemic. |
| `paid_low` | 2,000,000,000 | USD | **Our judgement.** The Department of Justice says that the families were together "paid several billion dollars". Two billion is the least that these words allow. |
| `paid_high` | 4,000,000,000 | USD | **Our judgement.** The same words, read widely. About $12M for each of the 346 people killed. Single jury awards were higher, up to about $36M, but most families settled. |
| `fund_2025` | 444,500,000 | USD | [US Department of Justice, May 2025, via Reuters](https://www.investing.com/news/stock-market-news/us-asks-judge-to-dismiss-boeing-737-max-criminal-fraud-case-4071369) “agreed to pay an additional $444.5 million into a crash victims’ fund” Agreement of 2025, on top of what was paid before. |
| `paid_central` | 3,000,000,000 | USD | `mean(paid_low, paid_high)` $3.0B, about $8.7M for each person killed. |

Standard values from `data/cost_model.toml`: `legal_injury_central` = 0.25, `legal_injury_high` = 0.33, `legal_injury_low` = 0.1, `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01, `range_estimate_high` = 1.7, `range_estimate_low` = 0.6, `range_reported_high` = 1.25.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Airlines: lost profit from the grounding | The grounding counts as loss. | It was not a precaution about sound aircraft. The type itself was faulty. | Leave it out as a decision of regulators. | −$11.5B |
| Airlines: lost profit from the grounding | What Boeing paid stands for the lost profit of airlines. | It covers all airlines. Figures of single airlines (Southwest $828M, American $540M for 2019) are not added, because they are the same loss. | Use the first charge of 2019 only. | −$586M |
| Airlines: lost profit from the grounding | Half is a loss to society. | Other flights and airlines carried part of the passengers. |  |  |
| Dearer production of aircraft on order | Half of the $6.3B counts. | It spreads fixed costs over a slower schedule, so part of it is accounting. | Leave it out. *Disputed:* A reviewer would leave it out until Boeing shows what changed in real spending. The total would be about $18.7B in 2025 prices. | −$3.92B |
| Building aircraft at an abnormally low rate | All of the abnormal cost is put down to the grounding. | The accounts do not divide it. After spring 2020 the pandemic also cut demand, which is why the low case uses the forecast made before it. | Use the forecast. | −$796M |
| the whole record | The effect on US output, 0.25 to 0.4 percent of growth in a quarter, is left out. | The output was mostly shifted to later quarters. |  |  |
| Payments to families | "Several billion dollars" is read as $2B to $4B. | The settlements are confidential, and these are the only words of an official source on their total. | Count only the published funds. | −$3.05B |
| Lawyers | No lawyers' share is taken from the two funds. | They were paid out under the agreement with the government and not won in suits. |  |  |

## Lives and injuries

Deaths: 346 / 346 / 346 (low / central / high). two crashes

Serious injuries: not known (low / central / high). not sourced

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Rebuilt from Boeing's annual reports. Boeing's payments to airlines stand in for the airlines' lost profit, so airline figures are not added. The cost of building aircraft at a low rate after spring 2020 is partly due to the Covid-19 pandemic. Fines and payments to families are not in the loss. Estimates of the effect on US output (0.25 to 0.4 percent of quarterly growth) are left out because the output was mostly shifted to later quarters.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Boeing 10-K 2019](https://www.sec.gov/Archives/edgar/data/12927/000001292720000014/a201912dec3110k.htm) | settlement_compensation | USD 8,259,000,000 (2019) | Concessions to airline customers for the grounding (a proxy for airline losses). |
| [CNN (Boeing filings summed)](https://www.cnn.com/2020/11/17/business/boeing-737-max-grounding-cost) | policy_induced | USD 20,000,000,000 (2020) | Grounding cost to Boeing: $8.6B customer compensation, $5B abnormal production, $6.3B program cost. |
| [Boeing 10-K 2020](https://www.sec.gov/Archives/edgar/data/12927/000001292721000011/R20.htm) | fine_penalty | USD 2,510,000,000 (2021) | DOJ deferred prosecution agreement: $243.6M penalty, $500M victim families, $1.77B airlines (overlaps customer compensation). |
| [Southwest Airlines (CNBC)](https://www.cnbc.com/2020/01/23/southwest-luv-earnings-q4-beat-estimates.html) | policy_induced | USD 828,000,000 (2019) | One airline's 2019 operating income lost to the grounding, before Boeing compensation. |
| [American Airlines (CNN)](https://www.cnn.com/2019/10/24/business/american-airlines-southwest-boeing-737-max-costs) | policy_induced | USD 540,000,000 (2019) | One airline's 2019 forecast. |
| [Insurance Insider](https://www.insuranceinsider.com/article/2876fhy9ajjsuvpfo70cp/ethiopian-airlines-crash-to-cost-aviation-market-at-least-50mn) | insured | USD 50,000,000 to 60,000,000 (2019) | Hull of the Ethiopian Airlines aircraft only. |
| [Lion Air, voice recorder search](https://www.reuters.com/article/us-indonesia-crash-blackbox/hunt-for-lion-air-jets-black-box-delayed-by-bad-weather-idUSKBN1OG04R/) | response_cleanup | USD 2,600,000 (2018) | One search of ten days paid by the airline, 38 billion rupiah. Reported by Reuters. |
| [Boeing annual report 2021](https://www.sec.gov/Archives/edgar/data/12927/000001292722000010/ba-20211231.htm) | other | USD 4,454,000,000 (2020) | Abnormal production cost of the 737 in 2021 and 2020; $188M more followed in 2022. |
| [Boeing annual report 2019](https://www.sec.gov/Archives/edgar/data/12927/000001292720000014/a201912dec3110k.htm) | other | USD 6,300,000,000 (2020) | Higher estimated cost of the aircraft on order. Spreads fixed cost, so partly accounting. |
| [Boeing annual report 2020, customer concessions table](https://www.sec.gov/Archives/edgar/data/12927/000001292721000011/R20.htm) | settlement_compensation | USD 9,227,000,000 (2020) | Our sum of the first estimate and later changes, before $500M of insurance; includes changes of minus $14M in 2021 and minus $16M in 2022 from later reports. |
