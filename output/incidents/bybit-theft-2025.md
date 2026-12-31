# Bybit theft

`bybit-theft-2025` · cyber · started 2025-02-21 · confidence high

North Korean hackers altered a wallet provider's web page so that Bybit staff approved a transfer of ether to the thieves.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $1.38B | $1.41B | $1.5B |
| Loss to society | $0 | $0 | $0 |
| Loss to those harmed, lives and injuries priced | $1.38B | $1.41B | $1.5B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Coins taken less coins returned: victim_financial_loss | 1,380.0 | 1,412.0 | 1,500.0 | 0 | calculated |

### 1. Coins taken less coins returned

$1.46 billion at market value on 21 February 2025, less $48.4 million recovered by August 2026 (Bybit). $30.5 million was frozen but not returned and still counts as lost; low deducts it. High is the FBI's rounded figure.

| | Formula | Gives | Stored, USD of 2025 |
|---|---|---|---|
| low | `market_value - recovered - frozen` | 1,381,100,000 | 1,380,000,000 |
| central | `market_value - recovered` | 1,411,600,000 | 1,412,000,000 |
| high | `fbi_value` | 1,500,000,000 | 1,500,000,000 |

To 2025 US dollars: multiply by 1.0000 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `market_value` | 1,460,000,000 | USD | [RYA, account of the Bybit theft from the transaction record](https://rya-sge.github.io/access-denied/2026/10/30/bybit-hack-february-2025/) “roughly 1.46 billion USD” Market value on 21 February 2025. |
| `recovered` | 48,400,000 | USD | [Bybit press release, August 2026](https://www.bybit.com/en/press/post/bybit-sues-north-korea-and-lazarus-group-secures-preliminary-injunction-freezing-stolen-assets-in-landmark-crypto-asset) “Approximately US$48.4 million in stolen assets has been recovered.” |
| `frozen` | 30,500,000 | USD | [Bybit, via Cryptopolitan](https://www.cryptopolitan.com/bybit-sues-north-korea-lazarus-group/) “with a further $30.5 million frozen” Frozen by August 2026 and not returned. |
| `fbi_value` | 1,500,000,000 | USD | [US Federal Bureau of Investigation](https://www.fbi.gov/investigate/cyber/alerts/2025/north-korea-responsible-for-1-5-billion-bybit-hack) “the theft of approximately $1.5 billion USD in virtual assets from cryptocurrency exchange, Bybit” Rounded up from about $1.46 billion. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Coins taken less coins returned | Coins that are frozen but not returned still count as lost. | Courts must release them first. | Take them off. | −$30.5M |
| Coins taken less coins returned | The whole amount is a loss to those harmed and nothing is a loss to society. | The thieves gained what Bybit lost. This is the rule for all thefts. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in the sources read.

Serious injuries: 0 / 0 / 0 (low / central / high). No serious injuries reported in the sources read.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The company covered customers with loans and its own funds, so the loss fell on Bybit.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [US Federal Bureau of Investigation](https://www.fbi.gov/investigate/cyber/alerts/2025/north-korea-responsible-for-1-5-billion-bybit-hack) | victim_financial_loss | USD 1,500,000,000 (2025) | Market value on the day, rounded up from about $1.46 billion. Before recoveries. |
| [Bybit, recovered by August 2026](https://www.bybit.com/en/press/post/bybit-sues-north-korea-and-lazarus-group-secures-preliminary-injunction-freezing-stolen-assets-in-landmark-crypto-asset) | other | USD 48,400,000 (2025) | Recovered assets; a further $30.5 million was frozen |
