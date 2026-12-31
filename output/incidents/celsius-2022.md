# Celsius Network collapse

`celsius-2022` · fraud · started 2022-06-12 · confidence medium

A crypto lender promised bank-like safety while taking large risks, then froze withdrawals.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $633M | $1.26B | $2.24B |
| Loss to society | $394M | $394M | $499M |
| Loss to those harmed, lives and injuries priced | $633M | $1.26B | $2.24B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Customers, less fees: victim_financial_loss | 0.0 | 234.3 | 943.9 | 0 | calculated |
| 2 | Share investors of 2021: victim_financial_loss | 238.7 | 632.5 | 797.6 | 0 | calculated |
| 3 | Bankruptcy fees: legal_admin | 393.8 | 393.8 | 499.4 | 1 | calculated |

### 1. Customers, less fees

Customers. Claims of $4.7 billion, 72.1% paid by 2026 (plan administrator), less mining shares worth $740 million when handed over: $570 million, less the fees below. High gives the shares no value. Low: at the late 2026 price of about $55 a share against $20, customers were made whole.

| | Formula | Gives | Stored, USD of 2022 |
|---|---|---|---|
| low | `max(0, claims * (1 - share_paid) - mining_shares * price_2026 / price_2024)` | 0 | 0 |
| central | `claims * (1 - share_paid) - mining_shares - (fees_court + fees_plan)` | 213,023,725 | 213,000,000 |
| high | `claims * (1 - share_paid) - (fees_court + fees_plan + years_left * fees_plan / plan_years)` | 857,657,543 | 858,000,000 |

To 2025 US dollars: multiply by 1.1001 (US consumer prices).

### 2. Share investors of 2021

Share investors of late 2021: a $600 million claim, of which $25 million was paid (court opinion). High: $750 million, the size announced. Low takes the fees below from this row, for the case in which customers lost nothing.

| | Formula | Gives | Stored, USD of 2022 |
|---|---|---|---|
| low | `investors_claim - investors_paid - (fees_court + fees_plan)` | 216,723,725 | 217,000,000 |
| central | `investors_claim - investors_paid` | 575,000,000 | 575,000,000 |
| high | `round_announced - investors_paid` | 725,000,000 | 725,000,000 |

To 2025 US dollars: multiply by 1.1001 (US consumer prices).

### 3. Bankruptcy fees

$271 million of professional fees to January 2024 and $87 million spent by the plan administrator from then to October 2026. The sum is what was paid, so low is the same. High adds three more years at the yearly cost since 2024. Paid from the same estate, so the customers' row is lower by the same amount.

| | Formula | Gives | Stored, USD of 2022 |
|---|---|---|---|
| low | `(fees_court + fees_plan)` | 358,276,275 | 358,000,000 |
| central | `(fees_court + fees_plan)` | 358,276,275 | 358,000,000 |
| high | `(fees_court + fees_plan + years_left * fees_plan / plan_years)` | 453,642,457 | 454,000,000 |

To 2025 US dollars: multiply by 1.1001 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `claims` | 4,700,000,000 | USD | [US Attorney, Southern District of New York](https://www.justice.gov/usao-sdny/pr/founder-celsius-sentenced-12-years-fraud-and-market-manipulation) “hundreds of thousands of Celsius customers had $4.7 billion in inaccessible assets” |
| `share_paid` | 0.721 | share of claims | [Celsius plan administrator, 2026](https://cases.stretto.com/public/x191/11749/PLEADINGS/1174901222680000000088.pdf) “equal to approximately 72.1% of the value of such creditor's Claims” Paid in cash and crypto, 72.1 percent. |
| `mining_shares` | 740,000,000 | USD | [Ionic Digital registration statement, 2024](https://www.sec.gov/Archives/edgar/data/2007691/000110465924054931/tm243976-2_1012ba.htm) “for an aggregate value of approximately $740 million (equivalent to $20.00 per share)” |
| `price_2024` | 20 | USD per share | [Ionic Digital registration statement, 2024](https://www.sec.gov/Archives/edgar/data/2007691/000110465924054931/tm243976-2_1012ba.htm) “for an aggregate value of approximately $740 million (equivalent to $20.00 per share)” |
| `price_2026` | 55.26 | USD per share | [Exa market data, Ionic Digital, December 2026](https://exa.ai/library/markets/stocks/IOND) “IONIC DIGITAL INC (IOND) is currently at $55.26” |
| `investors_claim` | 600,000,000 | USD | [US Bankruptcy Court, opinion on the preferred shares](https://www.nysb.uscourts.gov/sites/default/files/opinions/312902_3074_opinion.pdf) “estimated $600 million dollar claim” |
| `investors_paid` | 25,000,000 | USD | [US Bankruptcy Court, opinion on the preferred shares](https://www.nysb.uscourts.gov/sites/default/files/opinions/312902_3074_opinion.pdf) “aggregate amount of $25,000,000.00” |
| `round_announced` | 750,000,000 | USD | [Yahoo Finance, November 2021](https://finance.yahoo.com/news/celsius-network-series-b-expands-043532341.html) Size of the share sale that Celsius announced. |
| `fees_court` | 270,857,275 | USD | [Celsius post-confirmation report](https://cases.stretto.com/public/x191/11749/PLEADINGS/1174904232480000000080.pdf) “All professional fees and expenses (debtor & committees) $2,943,348 $270,857,275” |
| `fees_plan` | 87,419,000 | USD | [Celsius plan administrator, October 2026](https://cases.stretto.com/public/x191/11749/PLEADINGS/1174912102680000000107.pdf) “Total Disbursements** \| \| **(3,689)** \| **(87,419)**” Spent since the plan started, to 31 October 2026. |
| `plan_years` | 2.75 | years | **Our judgement.** From the start of the plan on 31 January 2024 to 31 October 2026. |
| `years_left` | 3 | years | **Our judgement.** Time until the estate is closed. Lawsuits to win back money are still open. The three years are ours, the same as for Madoff. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Customers, less fees | Shares in the mining company count at the $20 set when they were handed over in 2024. | That was their value to customers on the day they got them. | Value them at the price of December 2026. *Disputed:* A reviewer would use the later price. Customers would then be made whole and the total would be about $0.6 billion. | −$628M |
| Customers, less fees | Claims are counted at the prices of mid-2022. | The court fixed them at the date of the bankruptcy. A later rise in crypto prices is a forgone gain. |  |  |
| Customers, less fees | The fees are taken off this row and counted in the last one. | They were paid from the same estate. In the low case customers lost nothing, so the fees are taken off the investors' row. |  |  |
| Share investors of 2021 | The claim estimated in court is used and not the size of the sale that was announced. | No reason on record. | Use the $750 million announced. | +$165M |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No direct deaths in the sources read. Suicides linked to the losses were not researched.

Serious injuries: 0 / 0 / 0 (low / central / high). Zero by type of event: a loss of money with no accident or violence. Illness from stress was not researched.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Claims were fixed at mid-2022 prices. Shares in the mining company are valued at the $20 set when they were handed over in 2024. They traded near $55 in December 2026; at that price customers got back more than their claims, and the total would be about $0.6 billion.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [US Attorney, Southern District of New York](https://www.justice.gov/usao-sdny/pr/founder-celsius-sentenced-12-years-fraud-and-market-manipulation) | victim_financial_loss | USD 4,700,000,000 (2022) | Customer assets frozen, before recoveries. |
| [The Block](https://www.theblock.co/news/business/2024-11-28-celsius-to-distribute-127-million-to-creditors-in-second-bankruptcy-payout-328645) | settlement_compensation | USD 2,000,000,000 (2024) | First payout, in crypto. |
| [Celsius plan administrator (October 2026)](https://cases.stretto.com/public/x191/11749/PLEADINGS/1174912102680000000107.pdf) | settlement_compensation | USD 3,480,000,000 (2026) | Cash and crypto paid to customers. Shares in the mining company are not included. |
| [Ionic Digital registration statement](https://www.sec.gov/Archives/edgar/data/2007691/000110465924054931/tm243976-2_1012ba.htm) | settlement_compensation | USD 740,000,000 (2024) | Mining company shares given to customers, at $20 each. They traded at about $55 to $60 in late 2026. |
| [US Bankruptcy Court (share investors)](https://www.nysb.uscourts.gov/sites/default/files/opinions/312902_3074_opinion.pdf) | other | USD 600,000,000 (2022) | Claim of the investors who bought shares in late 2021. They received $25 million. |
| [Celsius post-confirmation report](https://cases.stretto.com/public/x191/11749/PLEADINGS/1174904232480000000080.pdf) | other | USD 270,857,275 (2023) | Professional fees approved up to March 2024. |
