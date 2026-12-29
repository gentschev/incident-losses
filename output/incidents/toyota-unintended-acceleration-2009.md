# Toyota unintended acceleration recalls

`toyota-unintended-acceleration-2009` · software_it · started 2009-08 · confidence medium

Crashes and complaints led to recalls of about 8 million vehicles; NASA found no electronic cause.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $3.18B | $4B | $8.31B |
| Loss to society | $1.95B | $2.36B | $6.14B |
| Loss to those harmed, lives and injuries priced | $3.19B | $4.02B | $9.58B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Recall repairs: response_cleanup | 1,345.6 | 1,682.0 | 5,130.0 | 1 | adopted |
| 2 | Lost sales in one quarter: business_interruption | 1,177.4 | 1,261.5 | 1,345.6 | 0.25 | adopted |
| 3 | Payments to car owners: victim_financial_loss | 345.5 | 691.0 | 1,160.9 | 0 | adopted |
| 4 | Lawyers: legal_admin | 313.7 | 363.5 | 677.2 | 1 | calculated |

### 1. Recall repairs

Toyota's own estimate in February 2010 of 100 billion yen for the recall repairs. High is the 380 billion yen of recall costs that a Toyota executive gave for the year to March 2010, less lost sales, and includes other recalls. Low is the standard range for costs booked by the company. Brake systems fitted from 2013, worth up to $399 million at retail prices, are not added because take-up is not published.

| | Formula | Gives | Stored, JPY of 2010 |
|---|---|---|---|
| low | `range_reported_low * repairs` | 80,000,000,000 | 80,000,000,000 |
| central | `repairs` | 100,000,000,000 | 100,000,000,000 |
| high | `year_recall_cost - mean(sales_low, sales_high)` | 305,000,000,000 | 305,000,000,000 |

To 2025 US dollars: divide by 87.78 JPY for a dollar, then multiply by 1.4764 (US consumer prices).

### 2. Lost sales in one quarter

Toyota's own estimate of lost sales in its operating profit forecast, 70 to 80 billion yen for the quarter to March 2010. Buyers could turn to other makers at once, so a quarter is a loss to society. Later lost sales are not published.

| | Formula | Gives | Stored, JPY of 2010 |
|---|---|---|---|
| low | `sales_low` | 70,000,000,000 | 70,000,000,000 |
| central | `mean(sales_low, sales_high)` | 75,000,000,000 | 75,000,000,000 |
| high | `sales_high` | 80,000,000,000 | 80,000,000,000 |

To 2025 US dollars: divide by 87.78 JPY for a dollar, then multiply by 1.4764 (US consumer prices).

### 3. Payments to car owners

Two cash funds of $250 million each in the 2013 settlement, one for owners who sold at a lower price and one for owners who were not offered the brake system. Low is the first fund alone. High uses the owners' expert's $590 million for lost resale value.

| | Formula | Gives | Stored, USD of 2013 |
|---|---|---|---|
| low | `fund_resale` | 250,000,000 | 250,000,000 |
| central | `fund_resale + fund_no_brake_fix` | 500,000,000 | 500,000,000 |
| high | `fund_no_brake_fix + expert_resale` | 840,000,000 | 840,000,000 |

To 2025 US dollars: multiply by 1.3820 (US consumer prices).

### 4. Lawyers

$227 million for the owners' lawyers and their costs, and 3 percent of the $1.2 billion penalty. Low is the owners' lawyers alone. High adds about as much again for Toyota's own lawyers, which is our assumption.

| | Formula | Gives | Stored, USD of 2013 |
|---|---|---|---|
| low | `owners_lawyers` | 227,000,000 | 227,000,000 |
| central | `owners_lawyers + legal_other_central * penalty` | 263,000,000 | 263,000,000 |
| high | `owners_lawyers * (1 + own_lawyers) + legal_other_central * penalty` | 490,000,000 | 490,000,000 |

To 2025 US dollars: multiply by 1.3820 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `repairs` | 100,000,000,000 | JPY | [Toyota, via France 24 and Reuters](https://www.france24.com/en/20100204-toyota-profits-offer-respite-amid-mounting-recall-storm) “an estimated 100 billion yen in costs for the recalls and a further 70-80 billion yen in lost sales” January to March 2010. |
| `year_recall_cost` | 380,000,000,000 | JPY | [Toyota executive at the shareholders meeting of June 2010, via the Journal of Japanese Law](https://www.zjapanr.de/index.php/zjapanr/article/download/343/361/635) “costs related to recalls for the fiscal year ending in March 2010 totaled ¥380 billion” Covers all recalls of the year, and includes lost sales. |
| `sales_low` | 70,000,000,000 | JPY | [Toyota, via France 24 and Reuters](https://www.france24.com/en/20100204-toyota-profits-offer-respite-amid-mounting-recall-storm) “an estimated 100 billion yen in costs for the recalls and a further 70-80 billion yen in lost sales” |
| `sales_high` | 80,000,000,000 | JPY | [Toyota, via France 24 and Reuters](https://www.france24.com/en/20100204-toyota-profits-offer-respite-amid-mounting-recall-storm) “an estimated 100 billion yen in costs for the recalls and a further 70-80 billion yen in lost sales” |
| `fund_resale` | 250,000,000 | USD | [US District Court, final order on the settlement of owners' money claims](https://www.cacd.uscourts.gov/sites/default/files/Final%20Order%20Granting%20Approval%20EL%20Settlement%20and%20Atty%20Fee%203933.pdf) “This fund consists of a $250 million allocated to cash payments for diminished value” |
| `fund_no_brake_fix` | 250,000,000 | USD | [US District Court, final order on the settlement of owners' money claims](https://www.cacd.uscourts.gov/sites/default/files/Final%20Order%20Granting%20Approval%20EL%20Settlement%20and%20Atty%20Fee%203933.pdf) “cash payments (totaling another $250 million) in lieu of such installation” |
| `expert_resale` | 590,000,000 | USD | [Expert for the owners, in the same court order](https://www.cacd.uscourts.gov/sites/default/files/Final%20Order%20Granting%20Approval%20EL%20Settlement%20and%20Atty%20Fee%203933.pdf) “Plaintiffs' expert estimates total economic losses caused by the alleged diminished value to be $590 million.” |
| `owners_lawyers` | 227,000,000 | USD | [Settlement website](https://www.toyotaelsettlement.com/faq.aspx) “The Court has awarded Class Counsel attorneys’ fees of $200 million, plus an additional $27 million in costs and expenses.” |
| `penalty` | 1,200,000,000 | USD | [US Department of Justice, via CNN](https://www.cnn.com/2014/03/19/us/toyota-settlement-justice-department) “require the auto giant to pay $1.2 billion for admittedly misleading consumers and the government” Not counted as a loss. Used only to estimate legal cost. |
| `own_lawyers` | 1 | times the owners' lawyers | **Our judgement.** Cost of Toyota's own lawyers in the high case, taken as about as much again. Our assumption. |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `range_reported_low` = 0.8.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Recall repairs | Toyota's own estimate of February 2010 is used and later recalls are left out. | It is the only amount for these repairs alone. | Use the executive's amount for the year, which includes other recalls. *Disputed:* A reviewer would say that press totals of $2 billion for repairs and lost sales, and $5 billion with fines and settlements, are higher. | +$3.45B |
| the whole record | The record stays in the software group. | The recalls began because people blamed the electronics. | *Disputed:* A reviewer would say that NASA found no electronic cause, so this is a mechanical recall. | not worked out |
| Lost sales in one quarter | A quarter of the lost sales is a loss to society. | Buyers could turn to other makers at once. |  |  |
| Payments to car owners | Brake systems fitted from 2013, worth up to $399 million at retail prices, are left out. | Nobody has published how many owners took them. |  |  |
| Lost sales in one quarter | Only the quarter to March 2010 is counted. | Later lost sales are not published. |  |  |

## Lives and injuries

Deaths: 4 / 5 / 89 (low / central / high). Low is the August 2009 San Diego family; 89 is an unverified complaint tally.

Serious injuries: not known (low / central / high). Not established.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Mostly not a software failure. $1.2B DOJ penalty excluded.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [CNN citing DOJ case](https://www.cnn.com/2014/03/19/us/toyota-settlement-justice-department) | direct_damage | USD 2,000,000,000 (2010) | Repair costs and lost sales before legal settlements |
| [LA Times](https://www.latimes.com/business/autos/la-fi-toyota-settlement-20140320-story.html) | other | USD 5,000,000,000 (2014) | Fines, settlements, repairs and lost sales together |
| [Court final order](https://www.cacd.uscourts.gov/sites/default/files/Final%20Order%20Approving%20Class%20Action%20Settlement%203928.pdf) | settlement_compensation | USD 1,600,000,000 (2013) | Economic-loss class settlement |
| [Toyota estimate, repairs, via France 24 and Reuters](https://www.france24.com/en/20100204-toyota-profits-offer-respite-amid-mounting-recall-storm) | response_cleanup | JPY 100,000,000,000 (2010) | January to March 2010 |
| [Owners' expert, lost resale value](https://www.cacd.uscourts.gov/sites/default/files/Final%20Order%20Granting%20Approval%20EL%20Settlement%20and%20Atty%20Fee%203933.pdf) | victim_financial_loss | USD 590,000,000 (2013) | Plaintiffs' expert |
