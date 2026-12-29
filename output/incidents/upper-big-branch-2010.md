# Upper Big Branch mine explosion

`upper-big-branch-2010` · industrial · started 2010-04-05 · confidence low

A coal dust explosion after systematic safety violations.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $168M | $275M | $483M |
| Loss to society | $149M | $236M | $375M |
| Loss to those harmed, lives and injuries priced | $229M | $422M | $897M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Mine and equipment destroyed: property_damage | 73.5 | 91.8 | 113.8 | 1 | adjusted |
| 2 | Rescue, recovery and investigation: response_cleanup | 55.5 | 104.8 | 153.5 | 1 | calculated |
| 3 | Lost margin on coal: business_interruption | 39.0 | 78.0 | 215.6 | 0.5 | calculated |
| 4 | Payments to families: death_injury_compensation (beside the loss, not added) | 66.6 | 124.5 | 191.8 | 0 | adopted |

### 1. Mine and equipment destroyed

Massey's $62.2M impairment for assets destroyed or probably lost: $34.0M of plant and mine development and $28.2M of longwall equipment. High adds $14.9M of nearby assets. Low is the standard range for a booked amount, because some equipment could be recovered later.

| | Formula | Gives | Stored, USD of 2010 |
|---|---|---|---|
| low | `impairment*range_reported_low` | 49,760,000 | 49,800,000 |
| central | `impairment` | 62,200,000 | 62,200,000 |
| high | `impairment+nearby_assets` | 77,100,000 | 77,100,000 |

To 2025 US dollars: multiply by 1.4764 (US consumer prices).

### 2. Rescue, recovery and investigation

Massey's charges for the accident after June 2010, $37.6M, were running costs of recovery, investigation and lawyers. That is the low value. The second quarter charge without the impairment, $66.7M, also holds benefits to families and provisions for claims. Half of it is taken as response (our assumption). High is all charges of 2010 without the impairment.

| | Formula | Gives | Stored, USD of 2010 |
|---|---|---|---|
| low | `charges_2010-charges_q2` | 37,600,000 | 37,600,000 |
| central | `charges_2010-charges_q2+response_part*(charges_q2-impairment)` | 70,950,000 | 71,000,000 |
| high | `charges_2010-impairment` | 104,300,000 | 104,000,000 |

To 2025 US dollars: multiply by 1.4764 (US consumer prices).

### 3. Lost margin on coal

1.6M tons planned for the rest of 2010 at $91 less about $58 average cash cost (Massey, 2010) = $53M. High is the full sales value. Low is half, because crews moved to other mines (our assumption). Share 0.5: other mines could supply part of the coal.

| | Formula | Gives | Stored, USD of 2010 |
|---|---|---|---|
| low | `coal_planned*(coal_price-cash_cost)*(1-moved_share)` | 26,400,000 | 26,400,000 |
| central | `coal_planned*(coal_price-cash_cost)` | 52,800,000 | 52,800,000 |
| high | `coal_planned*coal_price` | 145,600,000 | 146,000,000 |

To 2025 US dollars: multiply by 1.4764 (US consumer prices).

### 4. Payments to families

Central is the $87M Massey set aside for settlements. Low is the $46.5M restitution in the agreement with the Justice Department. High adds the two.

| | Formula | Gives | Stored, USD of 2011 |
|---|---|---|---|
| low | `restitution` | 46,500,000 | 46,500,000 |
| central | `settlement_provision` | 87,000,000 | 87,000,000 |
| high | `restitution+settlement_provision` | 133,500,000 | 134,000,000 |

To 2025 US dollars: multiply by 1.4312 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `impairment` | 62,200,000 | USD | [Massey Energy, second quarter 2010 (Form 10-Q)](https://www.sec.gov/Archives/edgar/data/37748/000003774810000036/form06301010q.htm) “we recorded an impairment charge of $62.2 million” $34.0 million of plant and mine development and $28.2 million of longwall equipment. |
| `nearby_assets` | 14,900,000 | USD | [Massey Energy, second quarter 2010 (Form 10-Q)](https://www.sec.gov/Archives/edgar/data/37748/000003774810000036/form06301010q.htm) “There was approximately $14.9 million of assets at or near the UBB mine that was not impaired” |
| `coal_planned` | 1,600,000 | tons | [Massey Energy, April 2010, via Global Energy Monitor](https://www.gem.wiki/Upper_Big_Branch_Mine_Disaster) “had planned to ship 1.6 million tonnes of coal from the mine in the remainder of 2010” |
| `coal_price` | 91 | USD a ton | [Massey Energy, April 2010, via Global Energy Monitor](https://www.gem.wiki/Upper_Big_Branch_Mine_Disaster) “the coal would have been sold for $91.00 per ton” |
| `cash_cost` | 58 | USD a ton | [Massey Energy, second quarter 2010 results](https://www.prnewswire.com/news-releases/massey-energy-reports-second-quarter-operating-results-99371814.html) “expected to be in the range of $56.00 to $60.00, excluding charges related to the Upper Big Branch mine tragedy” Average for all Massey mines. 58 is the middle of this forecast for 2010. The first half of the year came to $57.60. |
| `restitution` | 46,500,000 | USD | [US Department of Justice, December 2011](https://www.justice.gov/archive/usao/wvs/press_releases/December2011/attachments/120611Alpha_agreement.html) “the company will make restitution of a total of $46.5 million ($1.5 million each) to the families of the 29 miners” $46.5 million of restitution inside the $209 million agreement. |
| `settlement_provision` | 87,000,000 | USD | [Massey Energy, second quarter 2010 (Form 10-Q)](https://www.sec.gov/Archives/edgar/data/37748/000003774810000036/form06301010q.htm) “We have recorded an $87 million liability in Other accrued liabilities at June 30, 2010” For settlements and other contingencies. |
| `charges_2010` | 166,500,000 | USD | [Massey Energy, fourth quarter 2010 results](https://www.sec.gov/Archives/edgar/data/37748/000119312511021118/dex991.htm) “pretax charges of $23.1 million and $166.5 million” All charges for the accident in 2010, less insurance for claims. |
| `charges_q2` | 128,900,000 | USD | [Massey Energy, second quarter 2010 (Form 10-Q)](https://www.sec.gov/Archives/edgar/data/37748/000003774810000036/form06301010q.htm) “we have recognized a charge of $128.9 million” Second quarter: benefits to families, rescue and recovery, the impairment, legal and other contingencies. |
| `response_part` | 0.5 | share | **Our judgement.** Part of the second quarter charge, without the impairment, that was response. The filing names benefits to families, rescue and recovery, and legal contingencies, and does not split them. Half is our assumption. |
| `moved_share` | 0.5 | share | **Our judgement.** Low takes off half, because crews and machines moved to other Massey mines and made coal there. Our assumption. |

Standard values from `data/cost_model.toml`: `range_reported_low` = 0.8.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Lost margin on coal | Count only the rest of 2010 | The plan for the rest of 2010 is the only one read. | Count the years until another mine replaced the output | not worked out |
| Rescue, recovery and investigation | Count the charges after June 2010 and half of the earlier ones as response | The filing does not split them. The earlier ones also hold benefits to families and provisions for claims. | Count all charges without the impairment | +$49.2M |

## Lives and injuries

Deaths: 29 / 29 / 29 (low / central / high). DOJ

Serious injuries: 2 / 2 / 2 (low / central / high). DOJ

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Unit prices used in the build-up: https://www.gem.wiki/Upper_Big_Branch_Mine_Disaster, https://www.prnewswire.com/news-releases/massey-energy-reports-second-quarter-operating-results-99371814.html.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [US Department of Justice](https://www.justice.gov/archive/usao/wvs/press_releases/December2011/attachments/120611Alpha_agreement.html) | settlement_compensation | USD 209,000,000 (2011) | 80M safety (mitigation), 48M research, 46.5M restitution, 34.8M penalties |
| [Massey Energy 10-Q, second quarter 2010](https://www.sec.gov/Archives/edgar/data/37748/000003774810000036/form06301010q.htm) | direct_damage | USD 62,200,000 (2010) | Assets destroyed or probably lost. |
| [Massey Energy 10-Q, second quarter 2010](https://www.sec.gov/Archives/edgar/data/37748/000003774810000036/form06301010q.htm) | settlement_compensation | USD 87,000,000 (2010) | Provision for settlements and other contingencies. |
| [Massey Energy results, fourth quarter 2010](https://www.sec.gov/Archives/edgar/data/37748/000119312511021118/dex991.htm) | total_economic | USD 166,500,000 (2010) | All 2010 charges, including provisions for settlements. |
