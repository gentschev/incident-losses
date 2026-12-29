# UBS unauthorised trading (Adoboli)

`ubs-adoboli-2011` · financial_market · started 2011-09-15 · confidence high

A trader on a UBS index desk hid unhedged bets behind false trades.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $3.29B | $3.29B | $3.3B |
| Loss to society | $657,868 | $1.97M | $6.58M |
| Loss to those harmed, lives and injuries priced | $3.29B | $3.29B | $3.3B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Trading loss of the bank: victim_financial_loss | 3,291.9 | 3,291.9 | 3,291.9 | 0 | adopted |
| 2 | Legal cost of the fine: legal_admin | 0.7 | 2.0 | 6.6 | 1 | assumed |

### 1. Trading loss of the bank

The bank's loss. The other side of the trades gained it, so it is a transfer at the level of society.

| | Formula | Gives | Stored, USD of 2011 |
|---|---|---|---|
| low | `trading_loss` | 2,300,000,000 | 2,300,000,000 |
| central | `trading_loss` | 2,300,000,000 | 2,300,000,000 |
| high | `trading_loss` | 2,300,000,000 | 2,300,000,000 |

To 2025 US dollars: multiply by 1.4312 (US consumer prices).

### 2. Legal cost of the fine

Rule of this data set for fines and settlements: 3 percent (1 to 10 percent) of the fine of 29.7M pounds for lawyers, investigations and administration. The fine itself is a transfer and is not counted.

| | Formula | Gives | Stored, GBP of 2012 |
|---|---|---|---|
| low | `fine*legal_other_low` | 297,000 | 297,000 |
| central | `fine*legal_other_central` | 891,000 | 891,000 |
| high | `fine*legal_other_high` | 2,970,000 | 2,970,000 |

To 2025 US dollars: divide by 0.633 GBP for a dollar, then multiply by 1.4022 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `trading_loss` | 2,300,000,000 | USD | [UK Financial Conduct Authority](https://www.fca.org.uk/news/press-releases/former-ubs-trader-banned-failings-related-us23-billion-unauthorised-trading) “undertook unauthorised trading which caused $2.3 billion in losses” |
| `fine` | 29,700,000 | GBP | [UK Financial Conduct Authority](https://www.fca.org.uk/news/press-releases/former-ubs-trader-banned-failings-related-us23-billion-unauthorised-trading) “UBS were fined £29.7 million” |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Legal cost of the fine | Base the legal cost on the UK fine alone | It is the only fine that was read. | Look up proceedings by other regulators and add their legal cost | not worked out |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No direct deaths in the sources read. Suicides linked to the losses were not researched.

Serious injuries: 0 / 0 / 0 (low / central / high). 0 because the kind of event rules it out: a money loss with no physical harm.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [UK Financial Conduct Authority](https://www.fca.org.uk/news/press-releases/former-ubs-trader-banned-failings-related-us23-billion-unauthorised-trading) | victim_financial_loss | USD 2,300,000,000 (2011) | Trading loss. |
| [UK Financial Conduct Authority (fine)](https://www.fca.org.uk/news/press-releases/former-ubs-trader-banned-failings-related-us23-billion-unauthorised-trading) | fine_penalty | GBP 29,700,000 (2012) | Fine on the bank. |
