# Coupang customer data breach

`coupang-data-breach-2025` · cyber · started 2025-04 · confidence low

A former employee used a signing key he had kept to view details of about 33 million accounts at South Korea's largest online retailer.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $149M | $329M | $537M |
| Loss to society | $46.9M | $106M | $195M |
| Loss to those harmed, lives and injuries priced | $149M | $329M | $537M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Lost profit at the retail business: business_interruption | 136.3 | 296.7 | 457.2 | 0.25 | calculated |
| 2 | Investigation, notices and legal work: response_cleanup | 12.9 | 32.1 | 80.2 | 1 | assumed |

### 1. Lost profit at the retail business

Adjusted profit of the main retail business fell from $1,213 million to $740 million in the first half of 2026, which the company blames mainly on the incident. Vouchers are a transfer to customers and are taken out. The company does not say how many were used, but its cost of goods rose from 68.0 to 69.6 percent of sales, because of supply chain costs and customer discounts. If all of that were vouchers, they took off $332 million. Central takes half of that, low all, high nothing. Shoppers could use other online shops at once, so the share is 0.25.

| | Formula | Gives | Stored, USD of 2026 |
|---|---|---|---|
| low | `profit_h1_2025 - profit_h1_2026 - discounts_most` | 140,911,311 | 141,000,000 |
| central | `profit_h1_2025 - profit_h1_2026 - discounts_most * discount_share` | 306,955,656 | 307,000,000 |
| high | `profit_h1_2025 - profit_h1_2026` | 473,000,000 | 473,000,000 |

To 2025 US dollars: multiply by 0.9666 (US consumer prices).

### 2. Investigation, notices and legal work

Investigation, notices and legal work. No figure was published. 33.2 million users at an assumed $1 each. Low and high are the standard range for an amount that rests on our own assumption (0.4 and 2.5 times).

| | Formula | Gives | Stored, USD of 2026 |
|---|---|---|---|
| low | `(accounts * cost_per_account) * range_allowance_low` | 13,288,000 | 13,300,000 |
| central | `accounts * cost_per_account` | 33,220,000 | 33,200,000 |
| high | `(accounts * cost_per_account) * range_allowance_high` | 83,050,000 | 83,000,000 |

To 2025 US dollars: multiply by 0.9666 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `revenue_2026` | 14,601,000,000 | USD | [Coupang 10-Q, second quarter 2026](https://www.sec.gov/Archives/edgar/data/1834584/000183458426000073/0001834584-26-000073.txt) “Product Commerce $7,425 $7,334 $14,601 $14,204” Main retail business, first half 2026. Vouchers used are already taken off. |
| `revenue_2025` | 14,204,000,000 | USD | [Coupang 10-Q, second quarter 2026](https://www.sec.gov/Archives/edgar/data/1834584/000183458426000073/0001834584-26-000073.txt) “Product Commerce $7,425 $7,334 $14,601 $14,204” The same, first half 2025. |
| `goods_cost_2026` | 10,159,000,000 | USD | [Coupang 10-Q, second quarter 2026](https://www.sec.gov/Archives/edgar/data/1834584/000183458426000073/0001834584-26-000073.txt) “Product Commerce $5,157 $4,944 $10,159 $9,663” Cost of sales, first half 2026. |
| `goods_cost_2025` | 9,663,000,000 | USD | [Coupang 10-Q, second quarter 2026](https://www.sec.gov/Archives/edgar/data/1834584/000183458426000073/0001834584-26-000073.txt) “Product Commerce $5,157 $4,944 $10,159 $9,663” Cost of sales, first half 2025. |
| `discounts_most` | 332,088,689 | USD | `goods_cost_2026 / (goods_cost_2025 / revenue_2025) - revenue_2026` Most that vouchers can have taken off sales: the whole rise of the cost ratio from 68.0 to 69.6 percent. |
| `discount_share` | 0.5 | share | **Our judgement.** The company names two causes for the higher cost ratio: supply chain costs and customer discounts. Half is given to each. |
| `accounts` | 33,220,000 | accounts | [Personal Information Protection Commission of Korea](https://pipc.go.kr/eng/user/ltn/new/noticeDetail.do?nttId=3071) “About 33.22 million Coupang users” |
| `cost_per_account` | 1 | USD an account | **Our judgement.** Allowance. Investigation, notices and lawyers. Maximus booked about $3 a person after the MOVEit theft, but paid for letters and credit monitoring; Coupang informed users in its app and by message. |
| `profit_h1_2025` | 1,213,000,000 | USD | [Coupang 10-Q, second quarter 2026](https://www.sec.gov/Archives/edgar/data/1834584/000183458426000073/0001834584-26-000073.txt) “Product Commerce ... $ 740 $ 1,213 (39) %” Adjusted EBITDA of Product Commerce, first half 2025. |
| `profit_h1_2026` | 740,000,000 | USD | [Coupang 10-Q, second quarter 2026](https://www.sec.gov/Archives/edgar/data/1834584/000183458426000073/0001834584-26-000073.txt) “Product Commerce ... $ 740 $ 1,213 (39) %” The same, first half 2026. |

Standard values from `data/cost_model.toml`: `range_allowance_high` = 2.5, `range_allowance_low` = 0.4.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Lost profit at the retail business | Vouchers and fines are kept out of the central case. | Vouchers are a transfer to customers. Their size is read from the higher cost ratio. | Take the whole fall in profit. | +$160M |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in the sources read.

Serious injuries: 0 / 0 / 0 (low / central / high). No serious injuries reported in the sources read.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Reported as a billion-dollar breach, but the investigation found that data from only about 3,000 accounts were kept and then deleted. Almost all of the headline is compensation and fines.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Coupang 10-K, fiscal 2025](https://www.sec.gov/Archives/edgar/data/1834584/000183458426000024/cpng-20251231.htm) | settlement_compensation | USD 1,200,000,000 (2025) | Face value of vouchers offered to customers for later purchases. A price cut, usable only at Coupang, and not a measure of harm. The amount actually used was not published. |
| [Coupang 8-K, fine by the Korean privacy regulator](https://www.sec.gov/Archives/edgar/data/1834584/000183458426000056/cpng-20260610.htm) | fine_penalty | USD 278,000,000 (2026) | Fine for this breach, under appeal. Another $132 million fine the same day was for something else. |
