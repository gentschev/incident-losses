# Target payment card breach

`target-data-breach-2013` · cyber · started 2013-11-27 · confidence medium

Criminals entered through a contractor's login and stole about 40 million payment card numbers from Target's tills during the holiday season.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $420M | $712M | $1.02B |
| Loss to society | $336M | $545M | $714M |
| Loss to those harmed, lives and injuries priced | $420M | $712M | $1.02B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Card replacement at banks: response_cleanup | 137.4 | 276.1 | 344.1 | 1 | adjusted |
| 2 | Target's own investigation and support: legal_admin | 171.4 | 213.5 | 266.5 | 1 | calculated |
| 3 | Lost margin on lost sales: business_interruption | 111.1 | 222.5 | 411.8 | 0.25 | calculated |
| 4 | Fraud on stolen card numbers: victim_financial_loss | not measured | not measured | not measured | 0 |  |

### 1. Card replacement at banks

Card replacement at banks and credit unions as reported by their trade bodies, $172 million and $31 million. Low halves it because many cards were due for renewal and the reporters were claimants. High adds a quarter, the standard for reported costs, because banks outside the two bodies are missing.

| | Formula | Gives | Stored, USD of 2014 |
|---|---|---|---|
| low | `mean_low_share * (cba_cards + cu_cards)` | 101,300,000 | 101,000,000 |
| central | `cba_cards + cu_cards` | 202,600,000 | 203,000,000 |
| high | `(cba_cards + cu_cards) * range_reported_high` | 253,250,000 | 253,000,000 |

To 2025 US dollars: multiply by 1.3599 (US consumer prices).

### 2. Target's own investigation and support

Target booked $292 million in all. Taken off are the payments to others: up to $67 million to Visa card issuers and $39.4 million to banks and MasterCard issuers (their costs are in the row above), $10 million to shoppers and $18.5 million to the states. What is left, $157 million, is investigation, lawyers of both sides and customer support. Low and high are the standard range for booked costs (0.8 and 1.25 times).

| | Formula | Gives | Stored, USD of 2014 |
|---|---|---|---|
| low | `(company_total - paid_visa - paid_banks - paid_shoppers - paid_states) * range_reported_low` | 125,680,000 | 126,000,000 |
| central | `company_total - paid_visa - paid_banks - paid_shoppers - paid_states` | 157,100,000 | 157,000,000 |
| high | `(company_total - paid_visa - paid_banks - paid_shoppers - paid_states) * range_reported_high` | 196,375,000 | 196,000,000 |

To 2025 US dollars: multiply by 1.3599 (US consumer prices).

### 3. Lost margin on lost sales

US comparable sales fell 2.5 percent in the fourth quarter of 2013 against company guidance of no change (Target, January and February 2014). On sales of $20.9 billion that is about $536 million. Margin 30 percent, the default for retail. Low halves it because some shoppers came back later. High is the cut in guided earnings of $0.30 a share on about 635 million shares, before 36 percent tax. Shoppers could buy elsewhere at once, so the share is 0.25.

| | Formula | Gives | Stored, USD of 2013 |
|---|---|---|---|
| low | `mean_low_share * q4_sales * comp_fall / (1 - comp_fall) * margin_retail` | 80,384,615 | 80,400,000 |
| central | `q4_sales * comp_fall / (1 - comp_fall) * margin_retail` | 160,769,231 | 161,000,000 |
| high | `eps_cut * shares / (1 - tax_rate)` | 297,656,250 | 298,000,000 |

To 2025 US dollars: multiply by 1.3820 (US consumer prices).

### 4. Fraud on stolen card numbers

Fraud on about 40 million stolen card numbers, borne by banks and shops. No reliable figure was found.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `mean_low_share` | 0.5 | share | **Our judgement.** Low halves: many cards were due for renewal and reporters were claimants; some shoppers came back later. |
| `cba_cards` | 172,000,000 | USD | [Consumer Bankers Association and Credit Union National Association, via Tedrick Group](https://tedrickgroup.com/target-data-breach-more-on-the-numbers/) “CBA estimates the cost of card replacements for its members have reached $172 million” Member banks of the Consumer Bankers Association. |
| `cu_cards` | 30,600,000 | USD | [Consumer Bankers Association and Credit Union National Association, via Tedrick Group](https://tedrickgroup.com/target-data-breach-more-on-the-numbers/) Credit unions (Credit Union National Association). |
| `q4_sales` | 20,900,000,000 | USD | [Target Corporation press release, fourth quarter 2013](https://corporate.target.com/press/release/2014/02/target-reports-fourth-quarter-and-full-year-2013-earnings) “In fourth quarter 2013, sales decreased 6.6 percent to $20.9 billion from $22.4 billion last year, reflecting the impact of an additional accounting week” |
| `comp_fall` | 0.025 | share | [Target update, January 2014](https://corporate.target.com/press/release/2014/01/target-provides-update-on-data-breach-and-financial-performance) “comparable sales decline of approximately (2.5)%, compared with prior guidance of approximately flat” Against guidance of no change. |
| `company_total` | 292,000,000 | USD | [Target 10-K, fiscal 2016, via Mintz](https://www.mintz.com/insights-center/viewpoints/2826/2017-05-25-target-reaches-185-million-dollar-settlement-data-breach) “through the end of 2016 Target had incurred $292 million of cumulative expenses related to the data breach” Before $90 million of insurance. The expected payment to the states is inside. |
| `paid_visa` | 67,000,000 | USD | [Reuters, December 2015](https://www.investing.com/news/stock-market-news/target-in-$39.4-million-settlement-with-banks-over-data-breach-374094) “Target agreed to pay Visa Inc (N:V) card issuers as much as $67 million” A maximum. |
| `paid_banks` | 39,400,000 | USD | [Reuters, December 2015](https://www.investing.com/news/stock-market-news/target-in-$39.4-million-settlement-with-banks-over-data-breach-374094) “agreed to pay $39.4 million to resolve claims by banks and credit unions” $20.25 million to banks and $19.11 million for MasterCard issuers. |
| `paid_shoppers` | 10,000,000 | USD | [Reuters, December 2015](https://www.investing.com/news/stock-market-news/target-in-$39.4-million-settlement-with-banks-over-data-breach-374094) “reached a $10 million settlement with shoppers” |
| `paid_states` | 18,500,000 | USD | [Mintz, May 2017](https://www.mintz.com/insights-center/viewpoints/2826/2017-05-25-target-reaches-185-million-dollar-settlement-data-breach) “Target Reaches $18.5 Million Dollar Settlement in Data Breach with States” |
| `eps_cut` | 0.3 | USD a share | [Target update, January 2014](https://corporate.target.com/press/release/2014/01/target-provides-update-on-data-breach-and-financial-performance) “adjusted EPS of $1.20 to $1.30, compared with prior guidance of $1.50 to $1.60” |
| `shares` | 635,000,000 | shares | **Our judgement.** Shares of Target at the end of 2013, rounded. |
| `tax_rate` | 0.36 | share | **Our judgement.** Rounded from the effective tax rate of the company in those years. |

Standard values from `data/cost_model.toml`: `margin_retail` = 0.3, `range_reported_high` = 1.25, `range_reported_low` = 0.8.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Lost margin on lost sales | Lost sales are measured against the company's own guidance. | Guidance of flat sales is the expected path. Other trends may also have pushed sales down. |  |  |
| Fraud on stolen card numbers | Left unmeasured. | No reliable figure was found. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in the sources read.

Serious injuries: 0 / 0 / 0 (low / central / high). No serious injuries reported in the sources read.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Fraud losses on stolen cards are missing because no reliable figure was found. Lost sales are measured against the company's own guidance, which other trends may also have pushed down.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Target Corporation 10-K, fiscal 2016](https://www.sec.gov/Archives/edgar/data/27419/000002741917000008/R28.htm) | other | USD 292,000,000 (2015) | Gross cost to Target. Mostly settlements with card networks, banks, states and customers, which repay costs already counted at the banks. Net of $90 million insurance it is $202 million. |
| [Consumer Bankers Association and Credit Union National Association, via Tedrick Group](https://tedrickgroup.com/target-data-breach-more-on-the-numbers/) | response_cleanup | USD 202,600,000 (2014) | Cost of replacing cards at member banks ($172 million) and credit unions ($30.6 million). From trade bodies seeking compensation. Excludes fraud on the cards. |
| [Target Corporation press release, fourth quarter 2013](https://corporate.target.com/press/release/2014/02/target-reports-fourth-quarter-and-full-year-2013-earnings) | other | USD 20,900,000,000 (2013) | Sales of the US segment in the quarter with the breach. Used with the fall of 2.5 percent in comparable sales to compute lost sales. It is not a loss. |
