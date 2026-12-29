# Marriott (Starwood) guest database breach

`marriott-starwood-breach-2018` · cyber · started 2018-11-30 · confidence medium

Marriott found that intruders had been inside the guest reservation system of the Starwood hotel group, which it had bought, for years. The start date used is the public disclosure.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $164M | $205M | $257M |
| Loss to society | $164M | $205M | $257M |
| Loss to those harmed, lives and injuries priced | $164M | $205M | $257M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Company expenses less UK fine: response_cleanup | 164.2 | 205.2 | 257.5 | 1 | adjusted |

### 1. Company expenses less UK fine

Expenses of $28 million in 2018, $148 million in 2019, minus $11 million in 2020 and $24 million in 2021, less about $24 million for the UK fine, because fines are never counted. Before insurance. Low and high are the standard range for booked costs (0.8 and 1.25 times).

| | Formula | Gives | Stored, USD of 2020 |
|---|---|---|---|
| low | `(exp_2018 + exp_2019 + exp_2020 + exp_2021 - fine_gbp / fx("GBP", 2020)) * range_reported_low` | 132,328,195 | 132,000,000 |
| central | `exp_2018 + exp_2019 + exp_2020 + exp_2021 - fine_gbp / fx("GBP", 2020)` | 165,410,244 | 165,000,000 |
| high | `(exp_2018 + exp_2019 + exp_2020 + exp_2021 - fine_gbp / fx("GBP", 2020)) * range_reported_high` | 206,762,805 | 207,000,000 |

To 2025 US dollars: multiply by 1.2439 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `exp_2018` | 28,000,000 | USD | [Marriott 10-K, fiscal 2018](https://www.sec.gov/Archives/edgar/data/1048286/000162828019002337/mar-q42018x10k.htm) “In 2018, we recorded $28 million of expenses related to the Data Security Incident” |
| `exp_2019` | 148,000,000 | USD | [Marriott 10-K, fiscal 2021](https://www.sec.gov/Archives/edgar/data/1048286/000162828022002666/0001628280-22-002666.txt) “in 2019, we recorded $148 million of expenses” |
| `exp_2020` | -11,000,000 | USD | [Marriott 10-K, fiscal 2021](https://www.sec.gov/Archives/edgar/data/1048286/000162828022002666/0001628280-22-002666.txt) “in 2020, we recorded an $11 million net reversal of expenses” |
| `exp_2021` | 24,000,000 | USD | [Marriott 10-K, fiscal 2021](https://www.sec.gov/Archives/edgar/data/1048286/000162828022002666/0001628280-22-002666.txt) “In 2021, we recorded $24 million of expenses” |
| `fine_gbp` | 18,400,000 | GBP | [Marriott 10-K, fiscal 2021](https://www.sec.gov/Archives/edgar/data/1048286/000162828022002666/0001628280-22-002666.txt) “the £18.4 million fine imposed by the Information Commissioner’s Office” |

Standard values from `data/cost_model.toml`: `range_reported_high` = 1.25, `range_reported_low` = 0.8.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Company expenses less UK fine | Insured costs are counted. | Insurance moves the cost, it does not remove it. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in the sources read.

Serious injuries: 0 / 0 / 0 (low / central / high). No serious injuries reported in the sources read.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Insurance covered most of the booked cost.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Marriott 10-K, fiscal 2021 (expense in 2019)](https://www.sec.gov/Archives/edgar/data/1048286/000162828022002666/0001628280-22-002666.txt) | total_economic | USD 148,000,000 (2019) | One year of expense, including a $65 million accrual for a UK fine later cut to £18.4 million. Our sum for 2018 to 2021 is about $189 million, most of it insured. |
