# Enron accounting fraud and bankruptcy

`enron-2001` · fraud · started 2001-10 · confidence medium

An energy trader hid debts in off-balance-sheet companies until it collapsed.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $14B | $28.5B | $46B |
| Loss to society | $2.41B | $2.41B | $2.97B |
| Loss to those harmed, lives and injuries priced | $14B | $28.5B | $46B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Creditors, less fees: victim_financial_loss | 9,454.6 | 20,272.9 | 34,182.1 | 0 | calculated |
| 2 | Banks that paid the estate: victim_financial_loss | 0.0 | 2,158.3 | 4,332.1 | 0 | adjusted |
| 3 | Buyers of new shares: victim_financial_loss | 2,107.3 | 3,683.7 | 4,554.6 | 0 | calculated |
| 4 | Bankruptcy fees: legal_admin | 1,376.4 | 1,376.4 | 1,945.5 | 1 | adopted |
| 5 | Lawyers of the class action: legal_admin | 1,028.8 | 1,028.8 | 1,028.8 | 1 | adopted |

### 1. Creditors, less fees

Creditors. Allowed claims of $41.4 billion less $8.0 billion that repeat the same debts through guarantees, less $21.6 billion paid by October 2011 (estate's reports, 2010 and 2011): $11.9 billion, less the fees below. High keeps the repeated claims. Low takes half: part of the money was lost in failed projects (our judgement).

| | Formula | Gives | Stored, USD of 2001 |
|---|---|---|---|
| low | `0.5 * (claims - repeated_guaranty - repeated_joint - (paid - paid_interest)) - fees_court` | 5,197,050,000 | 5,200,000,000 |
| central | `(claims - repeated_guaranty - repeated_joint - (paid - paid_interest)) - fees_court` | 11,151,100,000 | 11,150,000,000 |
| high | `claims - (paid - paid_interest) - (fees_2005 + fees_2006)` | 18,820,700,000 | 18,800,000,000 |

To 2025 US dollars: multiply by 1.8182 (US consumer prices).

### 2. Banks that paid the estate

Paid into the estate by eleven banks, 2005 to 2008. The settlements are reported at $3.42 billion, of which $0.63 billion was claims given up by JPMorgan and is not counted. The rest, $2.79 billion (high), settled two things at once: money the banks had received before the collapse, which is a return, and their part in the fraud, which moves the loss to them. The split is not published for the eleven together; half is counted. Low: all of it was a return.

| | Formula | Gives | Stored, USD of 2007 |
|---|---|---|---|
| low | `zero_banks` | 0 | 0 |
| central | `half_moved * (banks_total - (jpm_listed - jpm_cash))` | 1,394,000,000 | 1,390,000,000 |
| high | `banks_total - (jpm_listed - jpm_cash)` | 2,788,000,000 | 2,790,000,000 |

To 2025 US dollars: multiply by 1.5527 (US consumer prices).

### 3. Buyers of new shares

Shares sold for cash on false accounts, from the 2000 annual report: $307, $852 and $867 million in 2000, 1999 and 1998. Shareholders got nothing back from the estate. Low: 1999 and 2000 only. High adds sales of the company's own held shares.

| | Formula | Gives | Stored, USD of 2001 |
|---|---|---|---|
| low | `issued_1999 + issued_2000` | 1,159,000,000 | 1,159,000,000 |
| central | `issued_1998 + issued_1999 + issued_2000` | 2,026,000,000 | 2,026,000,000 |
| high | `issued_1998 + issued_1999 + issued_2000 + own_1998 + own_1999 + own_2000` | 2,505,000,000 | 2,505,000,000 |

To 2025 US dollars: multiply by 1.8182 (US consumer prices).

### 4. Bankruptcy fees

Bankruptcy fees and expenses approved by the court, $757 million (Lynn LoPucki, who collects the fees of large bankruptcies). The amount is final, so low is the same. High is the more than $1 billion that he gave for all such fees in 2005 (NBC News), plus the company's budget for 2006. Creditors paid these, so their row is lower by the same amount.

| | Formula | Gives | Stored, USD of 2001 |
|---|---|---|---|
| low | `fees_court` | 757,000,000 | 757,000,000 |
| central | `fees_court` | 757,000,000 | 757,000,000 |
| high | `fees_2005 + fees_2006` | 1,068,000,000 | 1,070,000,000 |

To 2025 US dollars: multiply by 1.8182 (US consumer prices).

### 5. Lawyers of the class action

Lawyers of the shareholders' class action (Houston Chronicle, 2008). The settlement itself is not counted.

| | Formula | Gives | Stored, USD of 2008 |
|---|---|---|---|
| low | `class_lawyers` | 688,000,000 | 688,000,000 |
| central | `class_lawyers` | 688,000,000 | 688,000,000 |
| high | `class_lawyers` | 688,000,000 | 688,000,000 |

To 2025 US dollars: multiply by 1.4953 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `claims` | 41,447,700,000 | USD | [Enron Creditors Recovery Corporation, Schedule A, November 2010](http://bankrupt.com/misc/Enron_NovDistSchedA.pdf) “Totals $ 21,371.8 40.0 $ 41,447.7” Allowed unsecured claims of outsiders. |
| `repeated_guaranty` | 7,552,000,000 | USD | [Enron Creditors Recovery Corporation, Schedule A, November 2010](http://bankrupt.com/misc/Enron_NovDistSchedA.pdf) Guarantee claims for debts already counted once. |
| `repeated_joint` | 428,600,000 | USD | [Enron Creditors Recovery Corporation, Schedule A, November 2010](http://bankrupt.com/misc/Enron_NovDistSchedA.pdf) Joint claims for debts already counted once. |
| `paid` | 21,826,000,000 | USD | [Crowdfunded Wealth, citing the final status report of October 2011](https://www.crowdfundedwealth.com/articles/enron-scandal-sec-filings-10-k-restatement-bankruptcy-recoveries) “Approximately $21,826,000,000, of which $267,000,000 is interest, capital gains and dividends” |
| `paid_interest` | 267,000,000 | USD | [Crowdfunded Wealth, citing the final status report of October 2011](https://www.crowdfundedwealth.com/articles/enron-scandal-sec-filings-10-k-restatement-bankruptcy-recoveries) “Approximately $21,826,000,000, of which $267,000,000 is interest, capital gains and dividends” Not a repayment of the debt. |
| `fees_2005` | 1,000,000,000 | USD | [Associated Press, via NBC News, 2005](https://www.nbcnews.com/id/wbna10054693) “such fees in Enron's bankruptcy surpassed $1 billion” To the end of 2005. Used in the high amount. |
| `fees_2006` | 68,000,000 | USD | [Enron budget, via NBC News, 2003](https://www.nbcnews.com/id/wbna3475286) “$112 million in 2005 and $68 million in 2006” The company's budget. Used in the high amount. |
| `banks_total` | 3,420,000,000 | USD | [Illinois Business Law Journal, 2008](https://publish.illinois.edu/illinoisblj/2008/04/16/enron-and-citigroup-settle-megaclaims-litigation-comes-to-an-end) “These settlements resulted in a total of $3.42 billion for Enron creditors.” Eleven banks, 2005 to 2008. |
| `jpm_listed` | 982,000,000 | USD | [Illinois Business Law Journal, 2008](https://publish.illinois.edu/illinoisblj/2008/04/16/enron-and-citigroup-settle-megaclaims-litigation-comes-to-an-end) “August 2005, JP Morgan Chase, $982 million” Cash and claims given up. No money was paid for the claims. |
| `jpm_cash` | 350,000,000 | USD | [JPMorgan Chase quarterly report, third quarter of 2005](https://www.sec.gov/Archives/edgar/data/19617/000095012305013293/y14221e10vq.htm) “JPMorgan Chase will pay $350 million to the bankrupt estate and will give up certain contested claims” |
| `half_moved` | 0.5 | share | **Our judgement.** The banks settled two things at once: money they had received before the collapse, and their part in the fraud. The split is not published, so half is counted as a loss that moved to them. |
| `zero_banks` | 0 | USD | **Our judgement.** The low case treats all that the banks paid as a return of money they had received. |
| `issued_2000` | 307,000,000 | USD | [Enron annual report for 2000, cash flow statement](https://www.sec.gov/Archives/edgar/data/1024401/000102440101500010/ene10-k.txt) “Issuance of common stock 307 852 867” |
| `issued_1999` | 852,000,000 | USD | [Enron annual report for 2000, cash flow statement](https://www.sec.gov/Archives/edgar/data/1024401/000102440101500010/ene10-k.txt) “Issuance of common stock 307 852 867” |
| `issued_1998` | 867,000,000 | USD | [Enron annual report for 2000, cash flow statement](https://www.sec.gov/Archives/edgar/data/1024401/000102440101500010/ene10-k.txt) “Issuance of common stock 307 852 867” |
| `own_2000` | 327,000,000 | USD | [Enron annual report for 2000, cash flow statement](https://www.sec.gov/Archives/edgar/data/1024401/000102440101500010/ene10-k.txt) “Net disposition of treasury stock 327 139 13” Sales of the company's own held shares. |
| `own_1999` | 139,000,000 | USD | [Enron annual report for 2000, cash flow statement](https://www.sec.gov/Archives/edgar/data/1024401/000102440101500010/ene10-k.txt) “Net disposition of treasury stock 327 139 13” Sales of the company's own held shares. |
| `own_1998` | 13,000,000 | USD | [Enron annual report for 2000, cash flow statement](https://www.sec.gov/Archives/edgar/data/1024401/000102440101500010/ene10-k.txt) “Net disposition of treasury stock 327 139 13” Sales of the company's own held shares. |
| `class_lawyers` | 688,000,000 | USD | [Houston Chronicle, 2008](https://www.chron.com/business/enron/article/Enron-settlement-7-2-billion-to-shareholders-1643123.php) “will get $688 million” The lawyers' share of the 7.2 billion dollar settlement. |
| `fees_court` | 757,000,000 | USD | [Lynn LoPucki, bankruptcy researcher, quoted in 2008](https://www.lawfuel.com/fees-could-reach-a-record-1-4-billion-for-lawyers-accountants-and-other-professionals-working-on-the-lehman-brothers-holdings-inc-bankruptcy-the-largest-in-u-s-history) “court- approved expenses for the bankruptcy of Enron [...] totaled $757 million” Total approved by the court. From his data on fees paid in 101 large bankruptcies. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| the whole record | The loss is what creditors and buyers of new shares did not get back. The fall in market value of $68 billion is left out. | The peak price itself rested on false accounts. The $44 billion claimed by shareholders and their $7.2 billion settlement are left out too. |  |  |
| Creditors, less fees | Claims that repeat the same debt through a guarantee or jointly are taken off. | They would count one debt twice. | Keep them, as the total of allowed claims does. | +$14.5B |
| Creditors, less fees | The low amount takes half of the creditors' loss. | Part of the money was lost in failed projects and not through the fraud. The share is a judgement. |  |  |
| Banks that paid the estate | Half of what the banks paid counts as a loss that moved to them. | They settled two things at once and the split is not published. | Count none of it. *Disputed:* A reviewer would want the settlements split bank by bank. One bank did publish its split: Toronto-Dominion paid $50 million for its part in the fraud, $20 million for payments it had received, and $60 million so that claims it had sold would be honoured. Taking off all of the settlements would lower the total by about $2.2 billion. | −$2.16B |
| Buyers of new shares | Only shares that the company sold for cash in 1998 to 2000 are counted. | These buyers paid money in on false accounts. Shares traded between investors moved money from one to another. |  |  |
| Bankruptcy fees | Only fees approved by the court are in the central amount. | They are the measured total, and the same measure is used for WorldCom. | Use the more than $1 billion reported in 2005 and the budget for 2006. *Disputed:* A reviewer would say that creditors also paid fees that needed no approval. We read the gap between the two figures that way; no source says so. | +$565M |

This record is also in `data/scope_tests.csv`: Payments by banks and advisers to victims of fraud taken off. The half that is counted treated as a return

This record is also in `data/scope_tests.csv`: Long-running frauds dated by their start. False accounts from 1997

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No direct deaths in the sources read. Suicides linked to the losses were not researched.

Serious injuries: 0 / 0 / 0 (low / central / high). Zero by type of event: a loss of money with no accident or violence. Illness from stress was not researched.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The loss is what creditors and buyers of new shares did not get back. The fall in market value of $68 billion, the $44 billion claimed by shareholders and their $7.2 billion settlement are not counted. Half of what banks paid into the estate is deducted, because part of it returned money they had received before the collapse. Deducting all of it would lower the total by about $2 billion.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Houston Chronicle](https://www.chron.com/business/enron/article/Enron-settlement-7-2-billion-to-shareholders-1643123.php) | settlement_compensation | USD 7,200,000,000 (2008) | Paid to shareholders, mostly by banks. The lawyers' share was $688 million. |
| [CBS News](https://www.cbsnews.com/news/enron-creditors-will-get-pennies) | other | USD 67,000,000,000 (2001) | Claims filed against the company, which include claims between Enron companies and duplicates. Creditors were told in 2003 to expect 14 to 18 cents on the dollar; $11.5 billion had been paid by late 2006. |
| [BBC News](http://news.bbc.co.uk/1/hi/business/2218613.stm) | market_cap | USD 68,000,000,000 (2001) | Fall in market value from its peak. The peak itself rested on false accounts. |
| [Enron Creditors Recovery Corporation (Schedule A, November 2010)](http://bankrupt.com/misc/Enron_NovDistSchedA.pdf) | other | USD 41,447,700,000 (2001) | Allowed unsecured claims of outsiders. Includes $7,980.6 million of guarantee and joint claims for debts already counted once. |
| [Crowdfunded Wealth, citing the final status report of October 2011](https://www.crowdfundedwealth.com/articles/enron-scandal-sec-filings-10-k-restatement-bankruptcy-recoveries) | settlement_compensation | USD 21,826,000,000 (2011) | Paid to creditors. A recovery, not a loss. Bank settlements paid into the estate are part of it. |
| [NBC News / Associated Press (bankruptcy fees)](https://www.nbcnews.com/id/wbna10054693) | other | USD 1,000,000,000 (2005) | Professional fees in the bankruptcy. |
| [Enron annual report for 2000](https://www.sec.gov/Archives/edgar/data/1024401/000102440101500010/ene10-k.txt) | other | USD 2,026,000,000 (2001) | Cash from new shares in 2000, 1999 and 1998, in millions; the sum is ours. |
| [Illinois Business Law Journal, on the claims against eleven banks](https://publish.illinois.edu/illinoisblj/2008/04/16/enron-and-citigroup-settle-megaclaims-litigation-comes-to-an-end) | settlement_compensation | USD 3,420,000,000 (2007) | Settlements of eleven banks with the Enron estate, 2005 to 2008. Includes claims given up by two banks. |
