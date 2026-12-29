# Binance theft

`binance-theft-2026` · cyber · started 2026-10-29 · confidence medium

North Korean hackers reached an internal signing service at the largest crypto exchange and moved about $6.3 billion in four hours, the largest theft on record. Less than half was frozen, and about $28 million had been returned by mid-December 2026.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $3.33B | $6.1B | $6.19B |
| Loss to society | $0 | $0 | $0 |
| Loss to those harmed, lives and injuries priced | $3.33B | $6.1B | $6.19B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Coins taken less coins returned: victim_financial_loss | 3,325.1 | 6,099.3 | 6,186.2 | 0 | calculated |
| 2 | Closed withdrawals and rebuilding: business_interruption | not measured | not measured | not measured | not known |  |

### 1. Coins taken less coins returned

Binance's own figure of $6.34 billion at market value on 29 October 2026, less $27.8 million returned to it on 1 and 2 December 2026. About $2.6 billion was frozen by issuers and exchanges or claimed by US prosecutors on 15 December (CipherOwl) but had not been returned, so it still counts as lost. About $1.0 billion sat in watched wallets of the thieves and about $2.1 billion had been cashed out or lost from view. Low assumes all of the $2.9 billion that the US Department of Justice counts as frozen, seized or returned comes back. High starts from Elliptic's $6.43 billion.

| | Formula | Gives | Stored, USD of 2026 |
|---|---|---|---|
| low | `market_value - returned - (us_frozen - returned)` | 3,440,000,000 | 3,440,000,000 |
| central | `market_value - returned` | 6,312,175,961 | 6,310,000,000 |
| high | `elliptic_value - returned` | 6,402,175,961 | 6,400,000,000 |

To 2025 US dollars: multiply by 0.9666 (US consumer prices).

### 2. Closed withdrawals and rebuilding

Withdrawals were suspended from 29 October to 26 November 2026, and Binance paid for three outside reviews, a rebuild of its signing systems and court action. No source gives the lost fees or the spending.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `market_value` | 6,340,000,000 | USD | [Binance initial findings, 3 November 2026](https://www.binance.com/en/blog/community/3229153443759566763) “Approximately USD 6.34 billion in digital assets were impacted by the incident” Market value on 29 October 2026. |
| `returned` | 27,824,039 | USD | [Korea JoongAng Daily](https://www.koreajoongangdaily.com/korea/binance-claws-back-first-slice-of-63-billion-it-lost-in-north-korean-heistnbsp/13004718) “The frozen funds, totaling $27,824,039 in the USD1 stablecoin, were moved” Returned on 1 and 2 December 2026. |
| `us_frozen` | 2,900,000,000 | USD | [US Department of Justice, 23 November 2026](https://www.justice.gov/opa/pr/united-states-files-action-recover-more-1-billion-cryptocurrency-assets-stolen-north-korean) “the freezing, seizing, and/or the return of over $2.9 billion worth of cryptocurrency” Taken to include the $27.8 million already returned. |
| `elliptic_value` | 6,430,000,000 | USD | [Elliptic](https://www.elliptic.co/insights/how-north-korea-is-laundering-the-6-4-billion-stolen-from-binance/) “hackers linked to North Korea stole $6.43 billion in cryptoassets from Binance across 11 blockchains” Elliptic's own count of the coins taken. |
| `frozen_december` | 2,580,000,000 | USD | [CipherOwl, 16 December 2026](https://cipherowl.com/blog/strixwatch-2026-12-16) “$2.58 billion frozen: Largely unchanged since our last edition.” Used only for an alternative. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Coins taken less coins returned | Frozen and seized coins still count as lost. | They had not been returned when the record was written, less than two months after the theft. Courts still have to release most of them. | Take off all that the US Department of Justice counts as frozen, seized or returned. *Disputed:* A reviewer would say that the central amount is too high for the final loss, because much of the frozen money will probably come back. | −$2.77B |
| Coins taken less coins returned | The latest count of frozen coins is not used for the low amount. | No reason on record. | Take off the $2.58 billion that was frozen on 15 December and what was returned. | −$2.49B |
| Coins taken less coins returned | Nothing is a loss to society. | It is a transfer to North Korea. This is the rule for all thefts. | *Disputed:* A reviewer would say that money which goes to a weapons programme is not a neutral transfer. | not worked out |
| Closed withdrawals and rebuilding | The row is left blank. | No source gives the lost fees or the spending. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in the sources read.

Serious injuries: 0 / 0 / 0 (low / central / high). No serious injuries reported in the sources read.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Less than two months old, so recoveries may change. Frozen and seized assets still count as lost until they are returned; if all of them come back, the loss falls to about $3.4 billion. Binance paid from its own funds and users lost nothing. For the world it is a transfer to North Korea. Binance's report says the attackers used an internal AI tool to reach two other engineers. A later court claim says they uploaded a malicious version of an internal AI coding tool. Neither says that the way the AI worked was the cause.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Binance initial findings, 3 November 2026](https://www.binance.com/en/blog/community/3229153443759566763) | victim_financial_loss | USD 6,340,000,000 (2026) | Gross value of assets moved, before $2.85 billion frozen or intercepted. Market prices on the day. |
| [US Department of Justice, 23 November 2026 (frozen, seized or returned)](https://www.justice.gov/opa/pr/united-states-files-action-recover-more-1-billion-cryptocurrency-assets-stolen-north-korean) | other | USD 2,900,000,000 (2026) | Overlaps with the Binance figure for frozen assets. Courts still have to release most of it, so it is not yet a full recovery. |
| [Elliptic, via CoinDesk (still held by the thieves)](https://www.coindesk.com/policy/2026/11/24/u-s-seeks-usd1-1-billion-seized-in-binance-hack-as-north-korean-funds-keep-moving) | victim_financial_loss | USD 2,350,000,000 (2026) | Held in wallets linked to the theft in late November. The remainder of the unfrozen amount had already been moved on or lost value. |
| [Nest Clearing and Custody Limited, verified court claim](https://storage.courtlistener.com/recap/gov.uscourts.dcd.299123/gov.uscourts.dcd.299123.10.0_2.pdf) | victim_financial_loss | USD 6,280,000,000 (2026) | Gross value taken, stated by Binance's custodian under penalty of perjury |
| [Korea JoongAng Daily, returned to Binance by 2 December 2026](https://www.koreajoongangdaily.com/korea/binance-claws-back-first-slice-of-63-billion-it-lost-in-north-korean-heistnbsp/13004718) | other | USD 27,824,039 (2026) | Only amount shown as returned to Binance |
| [CipherOwl, frozen on 15 December 2026](https://cipherowl.com/blog/strixwatch-2026-12-16) | other | USD 2,580,000,000 (2026) | Frozen, not returned |
| [CipherOwl, cashed out or lost from view by 15 December 2026](https://cipherowl.com/blog/strixwatch-2026-12-16) | other | USD 2,060,000,000 (2026) | Valued at 29 October prices |
