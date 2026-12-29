# Coincheck NEM theft

`coincheck-theft-2018` · cyber · started 2018-01-26 · confidence high

Thieves took 523 million NEM tokens that the exchange kept in an internet-connected wallet.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $538M | $673M | $673M |
| Loss to society | $0 | $0 | $0 |
| Loss to those harmed, lives and injuries priced | $538M | $673M | $673M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Tokens taken, at detection price: victim_financial_loss | 537.6 | 673.4 | 673.4 | 0 | adopted |

### 1. Tokens taken, at detection price

523 million NEM valued by Coincheck at 58 billion yen at the rate when the theft was detected, the same day. Nothing was reported returned. Low is what Coincheck paid its customers, 46.3 billion yen, at a lower price it set later. The company bore that part and customers the rest.

| | Formula | Gives | Stored, JPY of 2018 |
|---|---|---|---|
| low | `paid_to_customers` | 46,300,000,000 | 46,300,000,000 |
| central | `value_at_detection` | 58,000,000,000 | 58,000,000,000 |
| high | `value_at_detection` | 58,000,000,000 | 58,000,000,000 |

To 2025 US dollars: divide by 110.4 JPY for a dollar, then multiply by 1.2821 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `value_at_detection` | 58,000,000,000 | JPY | [Coincheck, via BBC](https://www.bbc.com/news/world-asia-42850194) “It's worth 58bn yen based on the calculation at the rate when detected” 523 million NEM tokens. |
| `paid_to_customers` | 46,300,000,000 | JPY | [Coincheck, via Wall Street Journal](https://www.wsj.com/articles/hacked-japanese-cryptocurrency-exchange-pays-back-customers-1520917328) “spent ¥46.3 billion ($435 million) to compensate 260,000 customers” Paid at a lower price that Coincheck set later. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Tokens taken, at detection price | The full market value on the day counts. | Same rule as for the other crypto thefts. | Count what the company paid its customers. *Disputed:* A reviewer would say that so many thinly traded tokens could not have been sold at the market price. | −$136M |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in the sources read.

Serious injuries: 0 / 0 / 0 (low / central / high). No serious injuries reported in the sources read.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

No meaningful recovery reported.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Coincheck, via BBC](https://www.bbc.com/news/world-asia-42850194) | victim_financial_loss | JPY 58,000,000,000 (2018) | Market value at the moment of discovery, about $534 million. NEM was thinly traded, so the coins could not have been sold at that price. |
| [Coincheck repayment to customers, via Wall Street Journal](https://www.wsj.com/articles/hacked-japanese-cryptocurrency-exchange-pays-back-customers-1520917328) | settlement_compensation | JPY 46,300,000,000 (2018) | What the company paid 260,000 customers, at a lower average price. The loss moved from customers to the company. |
