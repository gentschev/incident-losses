# Volkswagen diesel emissions cheating

`volkswagen-diesel-2015` · misconduct_legal · started 2015-09-18 · confidence low

Software in millions of diesel cars recognised official tests and cut emissions only then.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $13.8B | $21.9B | $39.5B |
| Loss to society | $4.5B | $6.26B | $12.9B |
| Loss to those harmed, lives and injuries priced | $16.4B | $28.2B | $94.2B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Repairs and destroyed cars: response_cleanup | 3,726.8 | 4,573.1 | 8,804.8 | 1 | calculated |
| 2 | Owners and Volkswagen, moved: victim_financial_loss | 7,691.2 | 12,828.6 | 21,826.4 | 0 | calculated |
| 3 | Write-offs and lost sales: business_interruption | 2,078.7 | 3,712.0 | 6,310.4 | 0.25 | calculated |
| 4 | Lawyers and administration: legal_admin | 253.9 | 761.7 | 2,539.0 | 1 | assumed |

### 1. Repairs and destroyed cars

Repairs to about 10.4 million cars outside the US at 70 euros each, 0.7 billion euros: 60 euros that Volkswagen paid a garage for the software (German Press Agency) and a part of 10 euros (Reuters). US cars bought back at about $15,400, which is the average price paid less the added payment, worked out with the formula in the settlement notice (20 percent of the value plus $2,986.73). 102,909 of them were destroyed by September 2018, 1.4 billion euros. About 263,000 were stored or resold after a year or more, with an assumed quarter of their value lost, 0.9 billion. Low counts only the garage's 60 euros and halves the lost value. High doubles the repair cost and assumes that all stored cars were destroyed.

| | Formula | Gives | Stored, EUR of 2016 |
|---|---|---|---|
| low | `(cars_all - cars_us) * garage_fee + scrapped + 0.5 * lost_value` | 2,514,438,282 | 2,510,000,000 |
| central | `repairs + scrapped + lost_value` | 3,076,753,299 | 3,080,000,000 |
| high | `2 * repairs + (reacquired - resold) * car_value * fx("EUR", 2016)` | 5,931,840,028 | 5,930,000,000 |

To 2025 US dollars: divide by 0.9034 EUR for a dollar, then multiply by 1.3414 (US consumer prices).

### 2. Owners and Volkswagen, moved

Volkswagen charged 10.4 billion euros for repairs and buy-backs from 2015 to 2019 (7.8, 0.4, 2.2 and 0.3 billion less 0.3 billion released). Less the 3.1 billion above, 7.3 billion went to US owners as compensation and buy-back prices above resale value. Plus about 1.0 billion paid to owners in Germany, the UK and Italy and 0.3 billion paid by Bosch in the US. Low and high are the standard range for our own calculation from published numbers. Owners elsewhere got nothing, and their loss is not measured; the high amount leaves room for it.

| | Formula | Gives | Stored, EUR of 2016 |
|---|---|---|---|
| low | `range_estimate_low * (charges - (repairs + scrapped + lost_value) + paid_elsewhere + bosch * fx("EUR", 2016))` | 5,184,107,079 | 5,180,000,000 |
| central | `charges - (repairs + scrapped + lost_value) + paid_elsewhere + bosch * fx("EUR", 2016)` | 8,640,178,465 | 8,640,000,000 |
| high | `range_estimate_high * (charges - (repairs + scrapped + lost_value) + paid_elsewhere + bosch * fx("EUR", 2016))` | 14,688,303,390 | 14,700,000,000 |

To 2025 US dollars: divide by 0.9034 EUR for a dollar, then multiply by 1.3414 (US consumer prices).

### 3. Write-offs and lost sales

Volkswagen's write-offs of 1.4 billion euros on stock, plant and development, and 1.1 billion of sales support in 2015 and 2016. Buyers could turn to other makers at once, so a quarter is a loss to society. Low is the write-offs alone. High is the standard upper range for an estimate, because Volkswagen did not publish the profit on sales lost after 2016.

| | Formula | Gives | Stored, EUR of 2016 |
|---|---|---|---|
| low | `write_offs` | 1,400,000,000 | 1,400,000,000 |
| central | `write_offs + sales_2015 + sales_2016` | 2,500,000,000 | 2,500,000,000 |
| high | `range_estimate_high * (write_offs + sales_2015 + sales_2016)` | 4,250,000,000 | 4,250,000,000 |

To 2025 US dollars: divide by 0.9034 EUR for a dollar, then multiply by 1.3414 (US consumer prices).

### 4. Lawyers and administration

Not published on its own. 3 percent of about 17.1 billion euros of fines and other settlements, which is the 30 billion total less repairs, buy-backs, write-offs and sales support. Range 1 to 10 percent.

| | Formula | Gives | Stored, EUR of 2016 |
|---|---|---|---|
| low | `legal_other_low * fines_and_rest` | 171,000,000 | 171,000,000 |
| central | `legal_other_central * fines_and_rest` | 513,000,000 | 513,000,000 |
| high | `legal_other_high * fines_and_rest` | 1,710,000,000 | 1,710,000,000 |

To 2025 US dollars: divide by 0.9034 EUR for a dollar, then multiply by 1.3414 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `cars_all` | 11,000,000 | cars | [Reuters, via Investing.com, November 2016](https://www.investing.com/news/stock-market-news/volkswagen-receives-clearance-for-fix-on-another-2.6-million-cars-437628) “8.5 million cars of nearly 11 million vehicles worldwide are affected” |
| `cars_us` | 590,000 | cars | [US Department of Justice, January 2017](https://www.justice.gov/archives/opa/pr/volkswagen-ag-agrees-plead-guilty-and-pay-43-billion-criminal-and-civil-penalties-six) “approximately 590,000 diesel vehicles in the U.S.” Taken off to leave the 10.4 million cars outside the US that the basis names. |
| `buyback` | 21,465 | USD per car | [Claims Supervisor report, November 2018](https://vwcourtsettlement.com/wp-content/uploads/2018/11/Volkswagen-2.0-Liter-November-2018-Report-of-the-Claims-Supervisor.pdf) “Owner – Buyback \| $21,465.21 \| $5,225.00 \| $45,407.93” Average price paid to an owner, with the added payment. |
| `reacquired` | 366,411 | cars | [Claims Supervisor report, November 2018](https://vwcourtsettlement.com/wp-content/uploads/2018/11/Volkswagen-2.0-Liter-November-2018-Report-of-the-Claims-Supervisor.pdf) “Volkswagen had reacquired 366,411 Eligible Vehicles through the Claims Program, resold 44,776 Eligible Vehicles, and destroyed 102,909 Eligible Vehicles.” |
| `destroyed` | 102,909 | cars | [Claims Supervisor report, November 2018](https://vwcourtsettlement.com/wp-content/uploads/2018/11/Volkswagen-2.0-Liter-November-2018-Report-of-the-Claims-Supervisor.pdf) “Volkswagen had reacquired 366,411 Eligible Vehicles through the Claims Program, resold 44,776 Eligible Vehicles, and destroyed 102,909 Eligible Vehicles.” |
| `resold` | 44,776 | cars | [Claims Supervisor report, November 2018](https://vwcourtsettlement.com/wp-content/uploads/2018/11/Volkswagen-2.0-Liter-November-2018-Report-of-the-Claims-Supervisor.pdf) “Volkswagen had reacquired 366,411 Eligible Vehicles through the Claims Program, resold 44,776 Eligible Vehicles, and destroyed 102,909 Eligible Vehicles.” The rest, about 218,700 cars, were in storage. |
| `quarter` | 0.25 | share of value | **Our judgement.** Value lost by cars that were stored or resold after a year or more. |
| `charge_2015` | 7,800,000,000 | EUR | [Volkswagen annual report 2015](https://annualreport2015.volkswagenag.com/notes/basis-of-presentation/key-events.html) “provisions for field activities (service measures and recalls) and for repurchases in the amount of €7.8 billion” |
| `charge_2016` | 400,000,000 | EUR | [Volkswagen annual report 2016](https://annualreport2016.volkswagenag.com/servicepages/downloads/files/entire_vw_ar16.pdf) “higher warranty costs amounting to €0.4 billion” |
| `charge_2017` | 2,200,000,000 | EUR | [Volkswagen AG annual financial statements 2017, auditor's report](https://uploads.vw-mms.de/system/production/documents/cws/002/397/file_en/3fcc7af735f00ecde10f5b6a1ca1cd858568fd6a/Y_2017_e.pdf?1687879327=) “further additions to reserves for field activities and repurchases (EUR 2.2 billion) as well as legal risks (EUR 1.0 billion)” |
| `gross_before_2018` | 46,600,000,000 | EUR | [Volkswagen annual report 2018, results of operations](https://annualreport2018.volkswagenag.com/group-management-report/results-of-operations.html) “gross profit amounted to €46.6 (45.8) billion” Gross profit before special items. The gap to gross profit is the 0.3 billion booked for repairs in 2018. |
| `gross_2018` | 46,300,000,000 | EUR | [Volkswagen annual report 2018, results of operations](https://annualreport2018.volkswagenag.com/group-management-report/results-of-operations.html) “Gross profit was up on 2017 at €46.3 (43.5) billion” Gross profit. |
| `released_2019` | 300,000,000 | EUR | [Volkswagen annual report 2019](https://annualreport2019.volkswagenag.com/servicepages/downloads/files/entire_vw_ar19.pdf) “The reversal of provisions for technical measures had an offsetting effect (€0.3 billion).” |
| `germany` | 770,000,000 | EUR | [Volkswagen annual report 2020](https://annualreport2020.volkswagenag.com/servicepages/downloads/files/entire-vw-ar20.pdf) “individual settlements in the reporting year with some 245 thousand customers in an aggregate amount of roughly €770 million” |
| `uk_gbp` | 193,000,000 | GBP | [Volkswagen UK press release, 25 May 2022](https://www.vwpress.co.uk/view/releases/4763) “a payment of £193m is being made to the claimants by the Volkswagen Group” |
| `italy` | 50,000,000 | EUR | [Reuters, via WION, May 2024](https://www.wionews.com/business-economy/volkswagen-settles-dieselgate-legal-battle-in-italy-for-eur-50-mn-721966) “The settlement amounting to 50 millions euro, will be paid to more than 60,000 Italian consumers” |
| `bosch` | 300,000,000 | USD | [US Federal Trade Commission, final report, July 2020](https://search.ftc.gov/system/files/documents/cases/1623006vwfinalstatusreport.pdf) “This figure does not include more than $300 million Bosch also paid to consumers.” |
| `writeoff_2015` | 800,000,000 | EUR | [Volkswagen annual report 2015](https://annualreport2015.volkswagenag.com/notes/basis-of-presentation/key-events.html) “impairment losses of €0.8 billion were recognized for assets and expenses of €0.6 billion were recognized for the sales programs” |
| `sales_2015` | 600,000,000 | EUR | [Volkswagen annual report 2015](https://annualreport2015.volkswagenag.com/notes/basis-of-presentation/key-events.html) “impairment losses of €0.8 billion were recognized for assets and expenses of €0.6 billion were recognized for the sales programs” |
| `stock_2016` | 300,000,000 | EUR | [Volkswagen annual report 2016](https://annualreport2016.volkswagenag.com/servicepages/downloads/files/entire_vw_ar16.pdf) “impairment losses on inventories amounting to €0.3 billion” |
| `plant_2016` | 300,000,000 | EUR | [Volkswagen annual report 2016](https://annualreport2016.volkswagenag.com/servicepages/downloads/files/entire_vw_ar16.pdf) “impairment losses on intangible assets and property, plant and equipment amounting to €0.3 billion” Write-offs on intangible assets, property, plant and equipment. |
| `sales_2016` | 500,000,000 | EUR | [Volkswagen annual report 2016](https://annualreport2016.volkswagenag.com/servicepages/downloads/files/entire_vw_ar16.pdf) “specific sales programs amounting to €0.5 billion” |
| `all_costs` | 30,000,000,000 | EUR | [Deutsche Welle, January 2020](https://www.dw.com/en/canada-fines-vw-over-dieselgate-deceit-pollution-violations/a-52115851) “has so far cost Volkswagen more than €30 billion in legal fees, fines and compensation” |
| `extra_share` | 0.2 | share of car value | [Notice to owners, 2016 settlement](https://www.audicourtsettlement.com/en/docs/PSC/Approved%20Exhibit%203%20-%20Long%20Form%20Notice.pdf) The added payment to an owner is 20 percent of the value of the car plus the fixed sum below. |
| `extra_fixed` | 2,987 | USD per car | [Notice to owners, 2016 settlement](https://www.audicourtsettlement.com/en/docs/PSC/Approved%20Exhibit%203%20-%20Long%20Form%20Notice.pdf) Fixed part of the added payment. |
| `garage_fee` | 60 | EUR per car | [German Press Agency (dpa), quoted by the law firm Decker & Böse](https://www.db-anwaelte.de/aktuelles/abgasskandal/vw-software-update) “Laut der Deutschen-Presseagentur zahlt der Autobauer seinen Partnerwerkstätten dafür gerade einmal 60 Euro pro Fahrzeug.” What Volkswagen paid a garage for one software update. |
| `part_cost` | 10 | EUR per car | [Reuters, November 2015](https://ca.finance.yahoo.com/news/vw-diesel-recall-cost-much-less-expected-magazine-184000763--finance.html) “require installing a 10-euro ($10.74) sensor inside the air filter and a software update” Needed only in cars with the 1.6 litre engine. It is counted for all cars, which leaves a little for letters and handling. |
| `car_value` | 15,399 | USD per car | `(buyback - extra_fixed) / (1 + extra_share)` Value of a bought-back car without the added payment, about 15,400 dollars. |
| `repairs` | 728,700,000 | EUR | `(cars_all - cars_us) * (garage_fee + part_cost)` Repairs outside the US. |
| `scrapped` | 1,431,623,265 | EUR | `destroyed * car_value * fx("EUR", 2016)` Value of the cars that were destroyed. |
| `lost_value` | 916,430,034 | EUR | `quarter * (reacquired - destroyed) * car_value * fx("EUR", 2016)` Value lost by cars that were stored or resold. |
| `charges` | 10,400,000,000 | EUR | `charge_2015 + charge_2016 + charge_2017 + (gross_before_2018 - gross_2018) - released_2019` Booked by Volkswagen for repairs and buy-backs, 2015 to 2019. |
| `paid_elsewhere` | 1,045,905,333 | EUR | `germany + uk_gbp / fx("GBP", 2022) * fx("EUR", 2022) + italy` Paid to owners in Germany, the UK and Italy. |
| `write_offs` | 1,400,000,000 | EUR | `writeoff_2015 + stock_2016 + plant_2016` Stock, plant and development written off. |
| `fines_and_rest` | 17,100,000,000 | EUR | `all_costs - charges - (write_offs + sales_2015 + sales_2016)` Fines and other settlements. |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01, `range_estimate_high` = 1.7, `range_estimate_low` = 0.6.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Repairs and destroyed cars | Cars that were stored or resold are taken to have lost a quarter of their value. | They stood for a year or more. No source gives the loss. | Assume that all stored cars were destroyed. | +$3.15B |
| Owners and Volkswagen, moved | What US owners got above the resale value of their cars counts as a loss that moved to Volkswagen. It is not a loss to society. | Owners gained what Volkswagen paid. | *Disputed:* A reviewer would say that the payments to owners exceed what the owners lost. | not worked out |
| the whole record | Fines and the payments into environmental funds are not counted. | They are transfers to governments. |  |  |
| the whole record | Health harm is recorded as deaths only. | The two health studies use values per death that differ almost five times. |  |  |
| Write-offs and lost sales | A quarter of the lost sales and write-offs is a loss to society. | Buyers could turn to other makers at once. |  |  |
| Repairs and destroyed cars | Each repair is counted at 70 euros. | 60 euros is what garages were paid, by a report of the German Press Agency seen in a second source, and 10 euros is the price of the part. | Count the 60 euros alone. *Disputed:* A reviewer would add Volkswagen's own cost of writing and testing the software, which is not published. It would move money from the next row to this one. | −$159M |

## Lives and injuries

Deaths: not known / 1259 / 3859 (low / central / high). Modelled early deaths: 1,200 in Europe (cars sold in Germany only) plus 59 in the US. High adds the 2,600 expected in Europe without a recall. No lower bound was read.

Serious injuries: not known (low / central / high). Not assessed.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Repairs and destroyed cars are a loss to society; most of the money paid to US owners is a transfer. Fines and the payments into environmental funds are not counted. The two health studies use values per death that differ almost five times, so their totals cannot be compared. Health harm is recorded as deaths only. If the cars had never been recalled, the MIT study expects 2,600 more deaths.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Deutsche Welle](https://www.dw.com/en/canada-fines-vw-over-dieselgate-deceit-pollution-violations/a-52115851) | other | EUR 30,000,000,000 (2019) | Volkswagen's own cost to January 2020: fines, buy-backs, repairs, compensation and lawyers. Mostly transfers to owners and governments. |
| [Volkswagen, 2017 investor conference](https://www.volkswagen-group.com/en/publications/speeches/annual-media-conference-investor-conference-2017-part-ii-1835/download?disposition=attachment) | other | EUR 22,600,000,000 (2016) | Charges in 2015 (16.2) and 2016 (6.4); the sum is ours. Adding later annual reports (about 3.2, 3.2, 2.3, 0.9, 0.75 and 0.3) gives about 33 billion to 2022. |
| [MIT / Chossiere and others, Europe](http://news.mit.edu/2017/volkswagen-emissions-premature-deaths-europe-0303) | health | EUR 1,900,000,000 (2015) | Health harm in Europe from cars sold in Germany in 2008-15, almost all of it a value placed on early deaths. About 1.6 million euros a death by our division. |
| [Barrett and others 2015, United States (via CarComplaints)](https://www.carcomplaints.com/news/2017/illegal-vw-emissions-1200-deaths.shtml) | health | USD 450,000,000 (2015) | Health harm in the US, almost all of it a value placed on 59 early deaths. About $7.6 million a death by our division. |
| [Volkswagen annual report 2015, repairs and buy-backs](https://annualreport2015.volkswagenag.com/notes/basis-of-presentation/key-events.html) | response_cleanup | EUR 7,800,000,000 (2015) | Provision made in 2015. Later years add 2.6 billion: 0.4 in 2016, 2.2 in 2017 and 0.3 in 2018, less 0.3 released in 2019. |
| [US Federal Trade Commission, final report](https://search.ftc.gov/system/files/documents/cases/1623006vwfinalstatusreport.pdf) | settlement_compensation | USD 9,500,000,000 (2017) | US owners, including the price of cars bought back; not counting $300 million from Bosch |
| [Volkswagen annual report 2020, German owners](https://annualreport2020.volkswagenag.com/servicepages/downloads/files/entire-vw-ar20.pdf) | settlement_compensation | EUR 770,000,000 (2020) | About 245,000 owners in the group action |
