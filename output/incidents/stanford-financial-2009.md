# Stanford Financial Ponzi scheme

`stanford-financial-2009` · fraud · started 2009-02-17 · confidence medium

A Texas financier sold false certificates of deposit from his bank in Antigua.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $3.9B | $7.34B | $8.38B |
| Loss to society | $863M | $863M | $1.05B |
| Loss to those harmed, lives and injuries priced | $3.9B | $7.34B | $8.38B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Investors, less fees: victim_financial_loss | 3,038.8 | 3,368.9 | 4,216.8 | 0 | calculated |
| 2 | Banks, lawyers and brokers that paid: victim_financial_loss | 0.0 | 3,106.3 | 3,106.3 | 0 | calculated |
| 3 | Receiver's fees: legal_admin | 862.9 | 862.9 | 1,055.0 | 1 | adopted |

### 1. Investors, less fees

Investors: $5.0 billion of principal less $2.18 billion paid to them (court record, 2025), less the fees below. Low starts from the $4.78 billion of allowed claims. High is the standard range for amounts checked by a court.

| | Formula | Gives | Stored, USD of 2009 |
|---|---|---|---|
| low | `last_round / last_round_rate - paid - fees` | 2,024,744,368 | 2,025,000,000 |
| central | `principal - paid - fees` | 2,245,100,000 | 2,245,000,000 |
| high | `range_reported_high * (principal - paid - fees)` | 2,806,375,000 | 2,810,000,000 |

To 2025 US dollars: multiply by 1.5006 (US consumer prices).

### 2. Banks, lawyers and brokers that paid

Paid into the estate by others from their own money, so the loss moved to them and stays: five banks $1,602 million, insurance brokers $133 million, law firms $202 million, the auditor BDO $40 million, the investigation firm Kroll $24 million and the scheme's insurers $65 million. The receiver reports $2.35 billion from all lawsuits; we take the rest to be money won back from people who had received it from the scheme, which is a return. Low: all of it is treated as a recovery.

| | Formula | Gives | Stored, USD of 2009 |
|---|---|---|---|
| low | `zero_payers` | 0 | 0 |
| central | `payers` | 2,065,850,000 | 2,070,000,000 |
| high | `payers` | 2,065,850,000 | 2,070,000,000 |

To 2025 US dollars: multiply by 1.5006 (US consumer prices).

### 3. Receiver's fees

Receiver's lawyers and administration to August 2025, as reported to the court: $506.5 million of professional fees and $68.4 million of other costs. The sum is what was paid, so low is the same. High is everything that the estate received and did not pay to investors, which is the most that costs can still reach. Paid from the estate, so the investors' row is lower by the same amount.

| | Formula | Gives | Stored, USD of 2009 |
|---|---|---|---|
| low | `fees` | 574,900,000 | 575,000,000 |
| central | `fees` | 574,900,000 | 575,000,000 |
| high | `cash_start + inflows - paid` | 703,000,000 | 703,000,000 |

To 2025 US dollars: multiply by 1.5006 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `principal` | 5,000,000,000 | USD | [Houston Chronicle, 2023](https://www.houstonchronicle.com/business/article/stanford-ponzi-settlement-tdbank-hsbc-independent-17808045.php) “investors were defrauded of $5 billion in actual investments and another $3 billion in paper or projected losses” |
| `paid` | 2,180,000,000 | USD | [Crowdfunded Wealth, citing the court record](https://www.crowdfundedwealth.com/articles/what-happened-to-stanford-financial-group-receivership-final-distribution-2026) “Total payments to Investor CD Claimants, per the court \| $2.18 billion” |
| `last_round` | 339,354,750 | USD | [Crowdfunded Wealth, citing the court record](https://www.crowdfundedwealth.com/articles/what-happened-to-stanford-financial-group-receivership-final-distribution-2026) “the $339,354,750.15 schedule divided by 7.10% implies about $4.78 billion of allowed claims in that round” Paid in the last round. |
| `last_round_rate` | 0.071 | share of allowed claims | [Crowdfunded Wealth, citing the court record](https://www.crowdfundedwealth.com/articles/what-happened-to-stanford-financial-group-receivership-final-distribution-2026) “the $339,354,750.15 schedule divided by 7.10% implies about $4.78 billion of allowed claims in that round” With the amount paid it gives allowed claims of 4.78 billion. |
| `banks` | 1,602,000,000 | USD | [Baker Botts, 2024](https://www.bakerbotts.com/news/2024/07/baker-botts-client-stanford-receiver-collects-%241-point-3-billion-from-bank-litigation-settlements) “bringing the total settlements to $1.602 billion” Five banks. |
| `willis` | 120,000,000 | USD | [Stanford Financial Receivership website](https://stanfordfinancialreceivership.com/) “The Willis and BMB settlements, respectively, require payments to the Receiver of $120 million and $12.85 million.” |
| `bmb` | 12,850,000 | USD | [Stanford Financial Receivership website](https://stanfordfinancialreceivership.com/) “The Willis and BMB settlements, respectively, require payments to the Receiver of $120 million and $12.85 million.” |
| `proskauer` | 63,000,000 | USD | [Law360, via Yahoo Finance](https://finance.yahoo.com/news/greenberg-traurig-immune-stanford-ponzi-062030618.html) Law firm. Also on the receivership website. |
| `chadbourne` | 35,000,000 | USD | [Law360, via Yahoo Finance](https://finance.yahoo.com/news/greenberg-traurig-immune-stanford-ponzi-062030618.html) Law firm. |
| `greenberg` | 65,000,000 | USD | [Stanford Financial Receivership website](https://stanfordfinancialreceivership.com/) Greenberg Traurig, law firm. |
| `insurers` | 65,000,000 | USD | [Stanford Financial Receivership website](https://stanfordfinancialreceivership.com/) “Underwriters will pay the Receiver the total sum of $65 million” |
| `zero_payers` | 0 | USD | **Our judgement.** The low case treats these payments as a recovery. |
| `fees_professional` | 506,500,000 | USD | [Crowdfunded Wealth, citing the court record](https://www.crowdfundedwealth.com/articles/what-happened-to-stanford-financial-group-receivership-final-distribution-2026) “$506.5 million of professional fees and expenses and $68.4 million of other administrative expenses” Professional fees to August 2025. |
| `fees_admin` | 68,400,000 | USD | [Crowdfunded Wealth, citing the court record](https://www.crowdfundedwealth.com/articles/what-happened-to-stanford-financial-group-receivership-final-distribution-2026) “$506.5 million of professional fees and expenses and $68.4 million of other administrative expenses” Administration to August 2025. |
| `hunton` | 34,000,000 | USD | [Motion to approve the settlement, August 2017](https://www.stanfordfinancialclaims.com/media/1043125/02.a_motion_to_approve_settlement__english_.pdf) “Hunton has agreed to pay $34 million to the Receiver for distribution to customers” Law firm Hunton & Williams. |
| `bdo` | 40,000,000 | USD | [Receiver, claims website](https://www.stanfordfinancialclaims.com) “BDO USA, LLP, will pay over to the Receivership Estate $40.0 million” Auditor. |
| `kroll` | 24,000,000 | USD | [Motion to approve the settlement, 2016](https://storage.courtlistener.com/recap/gov.uscourts.txnd.184049/gov.uscourts.txnd.184049.2280.0.pdf) “Kroll will transmit or cause the transmission to the Receiver via wire of $24 million” Investigation firm. |
| `adams_reese` | 5,000,000 | USD | [Law360, July 2015](https://www.law360.com/tax-authority/cases/4d2b98eeeaefe408ca000006/articles?page=3) “approve a $5 million settlement reached with Adams and Reese LLP, Breazeale Sachse & Wilson LLP and others” Two law firms and others. |
| `cash_start` | 63,000,000 | USD | [Receiver's report of August 2025, quoted by Crowdfunded Wealth](https://www.crowdfundedwealth.com/articles/what-happened-to-stanford-financial-group-receivership-final-distribution-2026) “Cash at the start (February 2009) \| A little more than $63 million” |
| `inflows` | 2,820,000,000 | USD | [Receiver's report of August 2025, quoted by Crowdfunded Wealth](https://www.crowdfundedwealth.com/articles/what-happened-to-stanford-financial-group-receivership-final-distribution-2026) “Total cash inflows to August 2025 \| About $2.82 billion” |
| `payers` | 2,065,850,000 | USD | `banks + willis + bmb + proskauer + chadbourne + greenberg + hunton + bdo + kroll + adams_reese + insurers` All settlements paid by others from their own money. |
| `fees` | 574,900,000 | USD | `fees_professional + fees_admin` To August 2025. |

Standard values from `data/cost_model.toml`: `range_reported_high` = 1.25.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Banks, lawyers and brokers that paid | What banks, law firms, brokers, the auditor and the insurers paid still counts as a loss. | They paid from their own money, so the loss moved to them. The rule here is that money from a wrongdoer or stolen money is a return, and money from any other payer moves the loss. | Take it off as a recovery. *Disputed:* A reviewer would say that the banks served the scheme and earned from it. The total would be about $4.2 billion in 2025 dollars. | −$3.11B |
| Investors, less fees | The $3 billion of paper profit is left out. | It was never paid in. |  |  |
| Investors, less fees | The fees are taken off this row and counted in the last one. | They were paid from the estate. |  |  |

This record is also in `data/scope_tests.csv`: Payments by banks and advisers to victims of fraud taken off. Payments by banks and advisers treated as a return

This record is also in `data/scope_tests.csv`: Long-running frauds dated by their start. Certificates sold for about two decades

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No direct deaths in the sources read. Suicides linked to the losses were not researched.

Serious injuries: 0 / 0 / 0 (low / central / high). Zero by type of event: a loss of money with no accident or violence. Illness from stress was not researched.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

About $1.9 billion of the recovery came from banks, law firms and brokers that served the scheme, so it moved the loss and did not remove it. If it were deducted, the total would be about $4.2 billion.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Houston Chronicle](https://www.houstonchronicle.com/business/article/stanford-ponzi-settlement-tdbank-hsbc-independent-17808045.php) | victim_financial_loss | USD 5,000,000,000 (2009) | Money actually put in and lost. A further $3 billion was paper profit. |
| [Houston Chronicle (recovered)](https://www.houstonchronicle.com/business/article/stanford-ponzi-settlement-tdbank-hsbc-independent-17808045.php) | settlement_compensation | USD 2,700,000,000 (2023) | Recovered by the receiver before fees, mostly from banks. |
| [Baker Botts (bank settlements)](https://www.bakerbotts.com/news/2024/07/baker-botts-client-stanford-receiver-collects-%241-point-3-billion-from-bank-litigation-settlements) | settlement_compensation | USD 1,602,000,000 (2024) | Paid by five banks that served the scheme. It moved the loss to them. |
| [Crowdfunded Wealth, citing the court record](https://www.crowdfundedwealth.com/articles/what-happened-to-stanford-financial-group-receivership-final-distribution-2026) | settlement_compensation | USD 2,180,000,000 (2025) | Paid to investors in total. Fees and other costs of the estate were $575 million. |
