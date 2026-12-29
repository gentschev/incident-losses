# CDK Global ransomware

`cdk-global-ransomware-2024` · cyber · started 2024-06-19 · confidence medium

Two attacks on a software company shut down sales and repair systems at about 15,000 car dealers for up to two weeks.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $628M | $1.05B | $1.56B |
| Loss to society | $314M | $523M | $780M |
| Loss to those harmed, lives and injuries priced | $628M | $1.05B | $1.56B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Lost dealer earnings and extra costs: business_interruption | 628.1 | 1,046.8 | 1,560.0 | 0.5 | adopted |

### 1. Lost dealer earnings and extra costs

Anderson Economic Group's estimate of lost earnings and extra cost at about 15,000 dealers. Low assumes 40 percent was sold later by the same dealer. High scales up company statements. AutoNation lost $1.55 a share, of which $0.79 was $42.8 million of one-time cost, so $84 million before tax in all; Sonic lost about $30 million; Asbury lost $0.95 to $1.15 a share, about $28 million before tax. That is $142 million on yearly sales of $56 billion. Half of the US dealer market of $1.2 trillion at that rate gives $1.5 billion. About half of all dealers had the same system down, so rivals could replace only part and the share is 0.5. CDK's own recovery cost is unpublished and small beside this.

| | Formula | Gives | Stored, USD of 2024 |
|---|---|---|---|
| low | `aeg * (1 - sold_later)` | 612,000,000 | 612,000,000 |
| central | `aeg` | 1,020,000,000 | 1,020,000,000 |
| high | `(an_hit + sonic_hit + asbury_hit) / group_sales * us_dealer_sales * affected_share` | 1,520,085,666 | 1,520,000,000 |

To 2025 US dollars: multiply by 1.0263 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `an_one_time` | 42,800,000 | USD | [AutoNation, second quarter 2024](https://investors.autonation.com/press-releases/news-details/2024/AutoNation-Reports-Second-Quarter-2024-Results/default.aspx) One-time costs before tax, equal to $0.79 a share. |
| `an_one_time_share` | 0.79 | USD a share | [AutoNation, second quarter 2024](https://investors.autonation.com/press-releases/news-details/2024/AutoNation-Reports-Second-Quarter-2024-Results/default.aspx) |
| `an_all_share` | 1.55 | USD a share | [AutoNation, second quarter 2024](https://investors.autonation.com/press-releases/news-details/2024/AutoNation-Reports-Second-Quarter-2024-Results/default.aspx) Whole effect, one-time costs included. |
| `asbury_share` | 1.05 | USD a share | [Asbury Automotive, second quarter 2024](https://investors.asburyauto.com/press-releases/20611) “negatively impacted between $0.95 and $1.15 per diluted share” Middle of the range. |
| `asbury_shares` | 20,200,000 | shares | [Asbury Automotive, second quarter 2024, via StockSavvy](https://stocksavvy.ai/filings/asbury-automotive-group-inc-nyse/asbury-automotive-group-reports-mixed-q2-results-amid-cyber-incident-impact) “$129 million, or $6.40 per diluted share” $129 million divided by $6.40. |
| `tax_rate` | 0.25 | share | **Our judgement.** Rounded: US federal and state tax on company profit. |
| `an_sales` | 26,950,000,000 | USD a year | [AutoNation, results for 2023](https://www.prnewswire.com/news-releases/autonation-reports-fourth-quarter-and-full-year-results-302060105.html) “Revenue \| $ 26,948.9” |
| `sonic_sales` | 14,400,000,000 | USD a year | [Sonic Automotive, results for 2023](https://ir.sonicautomotive.com/news-events/press-releases/detail/314/sonic-automotive-reports-fourth-quarter-and-full-year) “All-Time Record Annual Revenues of $14.4 Billion” |
| `asbury_sales` | 14,800,000,000 | USD a year | **Our judgement.** Sales of Asbury in 2023, rounded. No page kept. |
| `an_hit` | 83,974,684 | USD | `an_one_time * an_all_share / an_one_time_share` AutoNation, whole effect before tax. |
| `asbury_hit` | 28,280,000 | USD | `asbury_share * asbury_shares / (1 - tax_rate)` Asbury, whole effect before tax. |
| `group_sales` | 56,150,000,000 | USD a year | `an_sales + sonic_sales + asbury_sales` Sales of the three groups in 2023. |
| `aeg` | 1,020,000,000 | USD | [Anderson Economic Group](https://www.andersoneconomicgroup.com/dealer-losses-due-to-cdk-cyberattack-reach-1-02-billion/) “AEG estimates that total direct losses to franchised auto dealers in the three calendar weeks that included June 19 and ran through July 5” Three weeks to 5 July 2024, about 15,000 dealers. |
| `sold_later` | 0.4 | share | **Our judgement.** Low assumes 40 percent was sold later by the same dealer. |
| `sonic_hit` | 30,000,000 | USD | [Sonic Automotive, second quarter 2024](https://d1io3yog0oux5.cloudfront.net/_dd91aed93fcff5f8b524882b97548628/sonicautomotive/news/2024-08-05_Sonic_Automotive_Reports_Second_Quarter_2024_319.pdf) “Reduced Second Quarter GAAP Income Before Taxes By Approximately $30.0 Million” |
| `us_dealer_sales` | 1,200,000,000,000 | USD | [NADA Data 2023](https://www.rab.com/Unusual/pdfs/June2024/2023%20NADA%20Data%20Full-Year.pdf) “Total light-vehicle dealership sales topped $1.2 trillion.” Franchised dealers, 2023. |
| `affected_share` | 0.5 | share | **Our judgement.** About half of all dealers had the same system down. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Lost dealer earnings and extra costs | Anderson Economic Group's estimate is adopted as the central case. | It is the only estimate for all dealers. Statements by three listed dealer groups support it. | Scale up the three listed groups. | +$513M |
| Lost dealer earnings and extra costs | Half is a loss to society. | About half of all dealers had the same system down, so rivals could replace only part. |  |  |
| the whole record | A reported $25 million ransom is left out. | It was not confirmed in a source we opened. |  |  |
| the whole record | CDK's own recovery cost is left out. | It is unpublished and small beside dealer losses. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in the sources read.

Serious injuries: 0 / 0 / 0 (low / central / high). No serious injuries reported in the sources read.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

A reported $25 million ransom was not confirmed in a source we opened, so it is left out. The class above $1 billion rests on one consultancy estimate; statements by three listed dealer groups support it.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Anderson Economic Group](https://www.andersoneconomicgroup.com/dealer-losses-due-to-cdk-cyberattack-reach-1-02-billion/) | business_interruption | USD 1,020,000,000 (2024) | Lost dealer earnings on about 56,200 new-car sales, used cars and repairs, plus extra staff and interest. Counts only sales it thinks were not made up in the period. Excludes CDK itself, buyers and ransom. |
