# TerraUSD and Luna collapse

`terra-luna-2022` · financial_market · started 2022-05-07 · confidence low

A stablecoin that kept its price through automatic conversion into a second token lost its peg, and both fell to near zero in days. Its founder was later sentenced for fraud.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $9.45B | $18.9B | $41.7B |
| Loss to society | $0 | $0 | $0 |
| Loss to those harmed, lives and injuries priced | $9.45B | $18.9B | $41.7B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Lost value of the tokens: victim_financial_loss | 9,449.7 | 18,888.3 | 41,736.9 | 0 | adopted |
| 2 | Lawyers and administration: legal_admin | not measured | not measured | not measured | 1 |  |

### 1. Lost value of the tokens

Lost value of the stablecoin, $17.2 billion (Federal Reserve Bank of New York), which holders had bought at about $1 each. Their money went to earlier sellers and to the issuer. Low is half of that, for holders who sold on the way down and the reserves spent on defending the price; the half is our judgement. High adds the second token, Luna, at its market price just before the crash. That is mostly a fall in price, so it is left out of the central figure.

| | Formula | Gives | Stored, USD of 2022 |
|---|---|---|---|
| low | `half * stablecoin` | 8,585,000,000 | 8,590,000,000 |
| central | `stablecoin` | 17,170,000,000 | 17,170,000,000 |
| high | `stablecoin + second_token` | 37,940,000,000 | 37,940,000,000 |

To 2025 US dollars: multiply by 1.1001 (US consumer prices).

### 2. Lawyers and administration

The cost of courts, lawyers and liquidators was not looked up. The other large frauds have such a row, so this total is a little too low beside them.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `stablecoin` | 17,170,000,000 | USD | [Federal Reserve Bank of New York, Liberty Street Economics](https://libertystreeteconomics.newyorkfed.org/2023/07/runs-on-stablecoins) “the crash wiped out $17.17 billion in Terra's market value and $20.77 billion in Luna's market value” TerraUSD, which holders had bought at about 1 dollar each. |
| `second_token` | 20,770,000,000 | USD | [Federal Reserve Bank of New York, Liberty Street Economics](https://libertystreeteconomics.newyorkfed.org/2023/07/runs-on-stablecoins) “the crash wiped out $17.17 billion in Terra's market value and $20.77 billion in Luna's market value” Luna, at its market price just before the crash. |
| `half` | 0.5 | share | **Our judgement.** Stands for holders who sold on the way down and for the reserves spent on defending the price. No source measures either. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Lost value of the tokens | The central amount counts the stablecoin only and leaves out Luna. | Holders paid about 1 dollar for each TerraUSD, so its lost value is close to money paid in. Most Luna was bought or mined at lower prices, so its fall is mostly a fall in price. | Count both tokens at market value, as the $40 billion headline does. | +$22.8B |
| Lost value of the tokens | The low amount is half of the stablecoin loss. | Some holders sold on the way down and reserves were spent on defending the price. The share is a judgement. No source measures it. |  |  |
| Lost value of the tokens | Nothing counts as a loss to society. | The money went to earlier sellers and to the issuer. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No direct deaths in the sources read. Suicides linked to the losses were not researched.

Serious injuries: not known (low / central / high). Not assessed.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The $40 billion headline is a market value. Holders' net cash loss has not been measured in any source read.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [US Attorney, Southern District of New York](https://www.justice.gov/usao-sdny/pr/crypto-enabled-fraudster-sentenced-orchestrating-40-billion-fraud) | victim_financial_loss | USD 40,000,000,000 (2022) | Peak market value of the two tokens. It is far above the cash investors put in, because most Luna was bought or mined at lower prices. |
| [Liu, Makarov and Schoar, NBER Working Paper 31160](http://www.nber.org/papers/w31160.pdf) | market_cap | USD 50,000,000,000 (2022) | Fall in market value. |
| [Federal Reserve Bank of New York, Liberty Street Economics](https://libertystreeteconomics.newyorkfed.org/2023/07/runs-on-stablecoins) | market_cap | USD 37,940,000,000 (2022) | Sum of the two figures in the quote, by us. |
