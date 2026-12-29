# Mt. Gox bitcoin theft

`mt-gox-theft-2011` · cyber · started 2011-09 · confidence low

The largest bitcoin exchange of its time lost about 850,000 bitcoins to thefts that ran for years unnoticed, and collapsed in February 2014. About 200,000 coins were later found.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $7.6M | $59.6M | $525M |
| Loss to society | $0 | $0 | $0 |
| Loss to those harmed, lives and injuries priced | $7.6M | $59.6M | $525M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Bitcoins taken, at theft prices: victim_financial_loss | 7.6 | 23.6 | 489.4 | 0 | calculated |
| 2 | Missing customer cash: victim_financial_loss | 0.0 | 35.9 | 35.9 | 0 | adopted |

### 1. Bitcoins taken, at theft prices

Market value at the time of the theft. 647,000 bitcoins (US Department of Justice) taken from September 2011 to mid-2013 (dates by the analyst group WizSec; prosecutors say to May 2014) at an even monthly rate and at each month's average price (Coin Metrics), about $26 each. Low assumes the flow fell by 15 percent a month, since WizSec found that several hundred thousand were gone by the end of 2011. High values the same 647,000 coins at the price on discovery in February 2014, about $556, in prices of 2012. No stolen coins came back. Repayments since July 2024 come from about 200,000 coins that were never stolen, so they are not deducted, and their later rise in price is not counted.

| | Formula | Gives | Stored, USD of 2012 |
|---|---|---|---|
| low | `coins * price_front_loaded` | 5,421,213 | 5,421,238 |
| central | `coins * price_even` | 16,848,204 | 16,848,212 |
| high | `coins * value_at_discovery / coins_at_discovery * cpi(2014, 2012)` | 349,174,665 | 349,000,000 |

To 2025 US dollars: multiply by 1.4022 (US consumer prices).

### 2. Missing customer cash

Gap of about 2.8 billion yen between cash that customers had deposited and cash in the company's bank accounts, stated by the company in February 2014. The cause was not explained, so low is zero.

| | Formula | Gives | Stored, JPY of 2014 |
|---|---|---|---|
| low | `zero_cash` | 0 | 0 |
| central | `cash_gap` | 2,800,000,000 | 2,800,000,000 |
| high | `cash_gap` | 2,800,000,000 | 2,800,000,000 |

To 2025 US dollars: divide by 105.9 JPY for a dollar, then multiply by 1.3599 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `coins` | 647,000 | bitcoins | [US Department of Justice charges of 2019, unsealed June 2023, as reported by Cryptolately](https://cryptolately.com/articles/kim-nilsson-traces-mt-goxs-missing-bitcoin-to-btc-e) “Prosecutors say the group took 647,000 bitcoins between September 2011 and May 2014.” WizSec counts 630,000 by mid-2013. Payments to creditors since July 2024 are not taken off, because they come from about 200,000 coins that were never stolen. |
| `price_even` | 26.0405 | USD per bitcoin | [Coin Metrics daily prices, our average](https://raw.githubusercontent.com/coinmetrics/data/master/csv/btc.csv) Plain average of the 22 monthly average prices from September 2011 to June 2013. This is the same as taking an equal number of coins each month. |
| `price_front_loaded` | 8.379 | USD per bitcoin | **Our judgement.** The same monthly prices, weighted so that the number of coins taken falls by 15 percent a month. The 15 percent is ours. WizSec found that several hundred thousand coins were gone by the end of 2011. |
| `value_at_discovery` | 473,000,000 | USD | [Associated Press, via Time](https://time.com/10657/mt-gox-bitcoin-bankruptcy/) “At current market prices for Bitcoin that's an estimated loss of $473 million” For 850,000 coins at the February 2014 price, before 200,000 coins were found. |
| `cash_gap` | 2,800,000,000 | JPY | [Mt. Gox announcement of 28 February 2014, via An Atlas of Money](https://atlasofmoney.org/entry/jp-mtgox-2014) “The amounts are still under investigation and may vary but they approximate JPY 2.8 billion.” Gap between customers' cash and the bank balances. |
| `zero_cash` | 0 | JPY | **Our judgement.** The cause of the gap was never explained, so the low case counts none of it. |
| `coins_at_discovery` | 850,000 | bitcoins | [Time, February 2014](https://time.com/10657/mt-gox-bitcoin-bankruptcy/) “At current market prices for Bitcoin that's an estimated loss of $473 million” Coins that the 473 million dollars stood for, before 200,000 of them were found. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Bitcoins taken, at theft prices | The coins are valued at the price when they were taken and not when the loss was found. | All crypto thefts in the list are valued on the day of the theft. | Use the value on discovery in February 2014. *Disputed:* A reviewer would say that customers thought they held the coins until 2014, so their loss is the 2014 value. | +$466M |
| Bitcoins taken, at theft prices | The coins are spread evenly over September 2011 to June 2013. | WizSec found that the balance was flat, near zero, from mid-2013. Nobody has published coins by month in a form that we used. | Assume that most coins went early, when they were cheap. | −$16M |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in the sources read.

Serious injuries: 0 / 0 / 0 (low / central / high). No serious injuries reported in the sources read.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Valued at the price when the coins were taken, mostly 2011 to 2013, as for the other crypto thefts. At the price on discovery in February 2014 the loss was about $473 million, which is the high value. Customers' accepted claims less the coins and cash found would give about $300 million. Repayments to creditors began in July 2024 from coins that were never stolen; the later rise in price is not counted.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Associated Press figure, via Time](https://time.com/10657/mt-gox-bitcoin-bankruptcy/) | victim_financial_loss | USD 473,000,000 (2014) | 850,000 coins at the February 2014 price. Before the 200,000 coins were found. |
| [Mt. Gox announcement, 28 February 2014, via An Atlas of Money](https://atlasofmoney.org/entry/jp-mtgox-2014) | victim_financial_loss | JPY 2,800,000,000 (2014) | Gap between customer cash and bank balances, cause not explained |
