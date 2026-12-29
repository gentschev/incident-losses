# Theranos

`theranos-2013` · fraud · started 2015-10 · confidence medium

A blood-testing company raised money on false claims about its technology.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $614M | $1.17B | $1.98B |
| Loss to society | $0 | $0 | $0 |
| Loss to those harmed, lives and injuries priced | $614M | $1.17B | $1.98B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Investors, partners and suppliers: victim_financial_loss | 614.0 | 1,174.9 | 1,983.1 | 0 | calculated |
| 2 | Lawyers and administration: legal_admin | not measured | not measured | not measured | 1 |  |

### 1. Investors, partners and suppliers

Central: $700 million from investors (regulator), $110 million net from Walgreens (BuzzFeed News), and $55 million of unpaid bills (company letter, 2018). Low: court restitution. High: all $945 million raised, plus Safeway's reported $350 million on shop clinics. Shareholders got nothing when the company closed.

| | Formula | Gives | Stored, USD of 2015 |
|---|---|---|---|
| low | `restitution` | 452,000,000 | 452,000,000 |
| central | `investors + (walgreens - walgreens_back) + (unpaid_bills - paid_out)` | 865,000,000 | 865,000,000 |
| high | `all_raised + safeway + (walgreens - walgreens_back) + (unpaid_bills - paid_out)` | 1,460,000,000 | 1,460,000,000 |

To 2025 US dollars: multiply by 1.3583 (US consumer prices).

### 2. Lawyers and administration

The cost of courts, lawyers and liquidators was not looked up. The other large frauds have such a row, so this total is a little too low beside them.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `restitution` | 452,000,000 | USD | [Associated Press](https://apnews.com/article/elizabeth-holmes-theranos-prison-e1f8ebdd48455d7e0c87f450d665a404) “ordered Holmes to pay $452 million in restitution to the victims of her crimes” |
| `investors` | 700,000,000 | USD | [US Securities and Exchange Commission, complaint](https://www.sec.gov/files/litigation/complaints/2018/comp-pr2018-41-theranos-holmes.pdf) “raised more than $700 million from late 2013 to 2015 while deceiving investors” |
| `all_raised` | 945,000,000 | USD | [KQED / NPR](https://www.kqed.org/news/11933218/how-silicon-valley-fervor-explains-elizabeth-holmes-11-year-prison-sentence) “It raised some $945 million” Since 2003. |
| `safeway` | 350,000,000 | USD | [BuzzFeed News](https://www.buzzfeednews.com/article/stephaniemlee/theranos-elizabeth-holmes-sec-charges) “Safeway broke off its deal after spending $350 million to build clinics” |
| `walgreens` | 140,000,000 | USD | [BuzzFeed News](https://www.buzzfeednews.com/article/stephaniemlee/theranos-elizabeth-holmes-sec-charges) “Walgreens sued Theranos, seeking $140 million to recover what it had put into the partnership” Paid to Theranos by Walgreens. |
| `walgreens_back` | 30,000,000 | USD | [BuzzFeed News](https://www.buzzfeednews.com/article/stephaniemlee/theranos-elizabeth-holmes-sec-charges) “the lawsuit was reportedly settled for less than $30 million” Settlement paid back to Walgreens. |
| `unpaid_bills` | 60,000,000 | USD | [Theranos letter to shareholders, September 2018, via Reuters](https://www.reuters.com/article/us-theranos-bankruptcy/embattled-blood-testing-firm-theranos-to-dissolve-wsj-idUSKCN1LL077/) “Theranos owes at least $60 million to unsecured creditors” |
| `paid_out` | 5,000,000 | USD | [Theranos letter to shareholders, September 2018, via Palo Alto Online](https://www.paloaltoonline.com/news/2018/09/05/theranos-shutting-down-permanently) Cash left for these creditors, about 5 million. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Investors, partners and suppliers | Walgreens and unpaid suppliers are counted as well as investors. | They also lost money to the false claims. | Count investors only. *Disputed:* A reviewer would note that the record passes $1 billion in 2025 dollars only because of them. With investors only it is about $0.95 billion. | −$224M |
| Investors, partners and suppliers | Only money raised from late 2013 is counted. | The regulator says that investors were deceived from then on. | Count all the money raised since 2003 and Safeway's clinics. | +$808M |
| Investors, partners and suppliers | The $9 billion valuation is not used. | It was never money invested. |  |  |
| Investors, partners and suppliers | Nothing counts as a loss to society. | No reason on record. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No direct deaths in the sources read. Suicides linked to the losses were not researched.

Serious injuries: not known (low / central / high). Not known. Wrong blood test results may have harmed patients, but no count was read.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The $9 billion valuation is often quoted; it was never money invested. Harm to patients from wrong results is not measured. Whether the total is above or below $1 billion depends on counting Walgreens and unpaid suppliers as well as investors. Dated by when it was found or collapsed; the conduct began in 2013.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Associated Press](https://apnews.com/article/elizabeth-holmes-theranos-prison-e1f8ebdd48455d7e0c87f450d665a404) | victim_financial_loss | USD 452,000,000 (2015) | Restitution ordered to the investors covered by the convictions. |
| [US Securities and Exchange Commission (complaint)](https://www.sec.gov/files/litigation/complaints/2018/comp-pr2018-41-theranos-holmes.pdf) | victim_financial_loss | USD 700,000,000 (2015) | Raised from investors while deceiving them. Nothing was left for shareholders. |
| [KQED / NPR](https://www.kqed.org/news/11933218/how-silicon-valley-fervor-explains-elizabeth-holmes-11-year-prison-sentence) | other | USD 945,000,000 (2015) | All money raised since 2003. |
| [BuzzFeed News](https://www.buzzfeednews.com/article/stephaniemlee/theranos-elizabeth-holmes-sec-charges) | other | USD 350,000,000 (2015) | Spent by Safeway on clinics in its shops for tests that never ran. |
