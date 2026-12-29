# WorldCom accounting fraud and bankruptcy

`worldcom-2002` · fraud · started 2002-06-25 · confidence medium

A telephone company booked ordinary costs as investment, overstating profit by about $11 billion.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $14B | $21.6B | $40.3B |
| Loss to society | $1.01B | $1.4B | $2.38B |
| Loss to those harmed, lives and injuries priced | $14B | $21.6B | $40.3B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Creditors, fraud part, less fees: victim_financial_loss | 12,779.3 | 18,972.0 | 35,080.4 | 0 | calculated |
| 2 | Buyers of new shares: victim_financial_loss | 221.9 | 1,269.0 | 2,854.8 | 0 | calculated |
| 3 | Bankruptcy and accounting fees: legal_admin | 912.8 | 1,097.2 | 1,371.0 | 1 | adopted |
| 4 | Lawyers in the investors' case: legal_admin | 100.6 | 301.7 | 1,005.6 | 1 | assumed |

### 1. Creditors, fraud part, less fees

Creditors, fraud part only. Bonds of $17.4 billion sold in 2000 and 2001 on false accounts and still owed at the end of 2001 ($3.5 billion of May 2000, $2.0 billion of December 2000, $11.9 billion of May 2001), times the 64.3% that senior bonds lost (annual report 2001, court opinion 2004, plan of reorganization), less the fees below. Low: only the $11.9 billion of 2001. High: all creditors' loss of $20.4 billion, being $35.3 billion of claims less $14.9 billion of cash, new debt and shares.

| | Formula | Gives | Stored, USD of 2002 |
|---|---|---|---|
| low | `bonds_2001 * (1 - recovery) - (adv_2002 + adv_2003 + adv_2004 + restatement)` | 7,141,700,000 | 7,140,000,000 |
| central | `(bonds_may_2000 + bonds_dec_2000 + bonds_2001) * (1 - recovery) - fees_sought` | 10,575,200,000 | 10,600,000,000 |
| high | `(discharged - sec_claim) - (new_shares + new_debt + cash - sec_paid) - range_reported_high * fees_sought` | 19,621,750,000 | 19,600,000,000 |

To 2025 US dollars: multiply by 1.7898 (US consumer prices).

### 2. Buyers of new shares

Shares sold for cash to holders of options and warrants (2001 annual report): $124 million in 2001, $585 million in 2000 and $886 million in 1999. Low: 2001. Central: 2000 and 2001. High: all three. Shareholders got nothing from the estate.

| | Formula | Gives | Stored, USD of 2002 |
|---|---|---|---|
| low | `sold_2001` | 124,000,000 | 124,000,000 |
| central | `sold_2000 + sold_2001` | 709,000,000 | 709,000,000 |
| high | `sold_1999 + sold_2000 + sold_2001` | 1,595,000,000 | 1,595,000,000 |

To 2025 US dollars: multiply by 1.7898 (US consumer prices).

### 3. Bankruptcy and accounting fees

Fees and expenses that lawyers, accountants and other advisers asked the court for when the company left bankruptcy in 2004, $613 million (Accounting Today). It includes nearly $350 million for Deloitte and KPMG, who also corrected the accounts. No total of what was approved was found, but US judges approve almost all of what is asked. Low is what the company's annual report for 2004 shows: $210 million for bankruptcy advisers and about $300 million for correcting the accounts. High is the standard range for booked costs. Creditors paid these, so their row is lower by the same amount.

| | Formula | Gives | Stored, USD of 2002 |
|---|---|---|---|
| low | `adv_2002 + adv_2003 + adv_2004 + restatement` | 510,000,000 | 510,000,000 |
| central | `fees_sought` | 613,000,000 | 613,000,000 |
| high | `range_reported_high * fees_sought` | 766,250,000 | 766,000,000 |

To 2025 US dollars: multiply by 1.7898 (US consumer prices).

### 4. Lawyers in the investors' case

Assumption: lawyers in the investors' case at 1%, 3% and 10% of the $6.1 billion settlement. The settlement itself is not counted.

| | Formula | Gives | Stored, USD of 2005 |
|---|---|---|---|
| low | `legal_other_low * settlement` | 61,000,000 | 61,000,000 |
| central | `legal_other_central * settlement` | 183,000,000 | 183,000,000 |
| high | `legal_other_high * settlement` | 610,000,000 | 610,000,000 |

To 2025 US dollars: multiply by 1.6485 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `bonds_may_2000` | 3,500,000,000 | USD | [WorldCom annual report for 2001, table of long-term debt](https://www.sec.gov/Archives/edgar/data/723527/000100547702001226/0001005477-02-001226.txt) “7.88% - 8.25% Notes Due 2003-2010” 7.88 to 8.25 percent notes sold in May 2000 and still owed at the end of 2001. |
| `bonds_dec_2000` | 2,000,000,000 | USD | [WorldCom annual report for 2001, table of long-term debt](https://www.sec.gov/Archives/edgar/data/723527/000100547702001226/0001005477-02-001226.txt) 7.38 percent notes sold in December 2000. |
| `bonds_2001` | 11,900,000,000 | USD | [US District Court, In re WorldCom Securities Litigation](https://www.courtlistener.com/opinion/2568801/in-re-worldcom-inc-securities-litigation/) “WorldCom issued $11.9 billion worth of notes” Sold in May 2001. The annual report shows 11,940 million still owed. |
| `recovery` | 0.357 | share of the claim | [WorldCom plan of reorganization](https://www.nysb.uscourts.gov/sites/default/files/pdf/wcplan.pdf) “New Notes in a principal amount equal to .357 multiplied by the Allowed amount” Recovery of senior bonds. |
| `discharged` | 37,532,000,000 | USD | [MCI annual report for 2004](https://www.sec.gov/Archives/edgar/data/723527/000119312505052451/d10k.htm) “Discharge of liabilities subject to compromise \| $37,532” |
| `sec_claim` | 2,250,000,000 | USD | [US Securities and Exchange Commission, 2003](https://www.sec.gov/newsroom/press-releases/2003-81-honorable-jed-rakoff-approves-settlement-secs-claim-civil-penalty-against-worldcom) “for a civil penalty in the amount of $2,25 billion” Penalty inside the discharged debts. A penalty is not a loss. |
| `sec_paid` | 750,000,000 | USD | [US Securities and Exchange Commission, 2003](https://www.sec.gov/newsroom/press-releases/2003-81-honorable-jed-rakoff-approves-settlement-secs-claim-civil-penalty-against-worldcom) “payment of $500 million in cash and by its transfer of common stock in the reorganized company having a value of $250 million” What was handed over for the penalty. |
| `new_shares` | 8,472,000,000 | USD | [MCI annual report for 2004](https://www.sec.gov/Archives/edgar/data/723527/000119312505052451/d10k.htm) “Issuance of new common stock \| ( 8,472)” New shares given to creditors. |
| `new_debt` | 5,552,000,000 | USD | [MCI annual report for 2004](https://www.sec.gov/Archives/edgar/data/723527/000119312505052451/d10k.htm) “Issuance of new debt, net of a $114 discount \| ( 5,552)” New debt given to creditors. |
| `cash` | 1,620,000,000 | USD | [MCI annual report for 2004](https://www.sec.gov/Archives/edgar/data/723527/000119312505052451/d10k.htm) “Accrual of amounts to be settled in cash \| ( 1,620)” Cash given to creditors. |
| `adv_2002` | 43,000,000 | USD | [MCI annual report for 2004](https://www.sec.gov/Archives/edgar/data/723527/000119312505052451/d10k.htm) “Professional fees \| (125) \| (43)” Bankruptcy advisers in 2002. |
| `adv_2003` | 125,000,000 | USD | [MCI annual report for 2004](https://www.sec.gov/Archives/edgar/data/723527/000119312505052451/d10k.htm) “Professional fees \| (125) \| (43)” Bankruptcy advisers in 2003. |
| `adv_2004` | 42,000,000 | USD | [MCI annual report for 2004](https://www.sec.gov/Archives/edgar/data/723527/000119312505052451/d10k.htm) “For 2004, the amounts of such expenses were $42 million and were for professional services” Bankruptcy advisers in 2004. |
| `restatement` | 300,000,000 | USD | [MCI annual report for 2004](https://www.sec.gov/Archives/edgar/data/723527/000119312505052451/d10k.htm) “increased professional services fees of $0.3 billion related to the engagement of several professional services firms” Cost of correcting the accounts, about 300 million. |
| `sold_1999` | 886,000,000 | USD | [WorldCom annual report for 2001](https://www.sec.gov/Archives/edgar/data/723527/000100547702001226/0001005477-02-001226.txt) “common stock issuances of $886 million in 1999, $585 million in 2000 and $124 million in 2001” Cash from holders of options and warrants. |
| `sold_2000` | 585,000,000 | USD | [WorldCom annual report for 2001](https://www.sec.gov/Archives/edgar/data/723527/000100547702001226/0001005477-02-001226.txt) “common stock issuances of $886 million in 1999, $585 million in 2000 and $124 million in 2001” Cash from holders of options and warrants. |
| `sold_2001` | 124,000,000 | USD | [WorldCom annual report for 2001](https://www.sec.gov/Archives/edgar/data/723527/000100547702001226/0001005477-02-001226.txt) “common stock issuances of $886 million in 1999, $585 million in 2000 and $124 million in 2001” Cash from holders of options and warrants. |
| `settlement` | 6,100,000,000 | USD | [CBS News](https://www.cbsnews.com/news/worldcom-settles-with-investors) “will return more than $6.1 billion to investors who lost money” |
| `fees_sought` | 613,000,000 | USD | [Accounting Today, 19 August 2004](https://www.accountingtoday.com/news/deloitte-kpmg-seek-nearly-350m-for-worldcom-work) “are seeking $613 million in fees and expenses” All advisers up to April 2004, with nearly 350 million for Deloitte and KPMG. US judges approve almost 99 percent of what is asked (LoPucki and Doherty, 2011). |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01, `range_reported_high` = 1.25.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Creditors, fraud part, less fees | Only bonds sold in 2000 and 2001, while the accounts were false, are counted as caused by the fraud. | The other debts were older. The rest of the creditors' loss, about $9.2 billion, is put down to the collapse of the telecoms market. | Count the loss of all creditors. | +$16.4B |
| Creditors, fraud part, less fees | The recovery of senior bonds is applied to all bonds sold in 2000 and 2001. | The plan of reorganization sets one rate for these bonds. |  |  |
| Creditors, fraud part, less fees | The low amount counts only the bonds of May 2001. | It is the largest sale and the one closest to the collapse, so it is the surest to have rested on false accounts. This reason is ours. |  |  |
| the whole record | The $11 billion of false entries is not counted. | It is the size of the false accounts, not a loss. |  |  |
| Lawyers in the investors' case | The settlement itself is not counted. | It moved the loss from investors to banks and does not add to it. |  |  |

This record is also in `data/scope_tests.csv`: Long-running frauds dated by their start. False accounts from 1999

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No direct deaths in the sources read. Suicides linked to the losses were not researched.

Serious injuries: 0 / 0 / 0 (low / central / high). Zero by type of event: a loss of money with no accident or violence. Illness from stress was not researched.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Only bonds and shares sold while the accounts were false are treated as caused by the fraud. The rest of the creditors' loss, about $9.5 billion, is put down to the collapse of the telecoms market and appears only in the high value. The $11 billion of false entries is not a loss.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [CBS News](https://www.cbsnews.com/news/worldcom-settles-with-investors) | settlement_compensation | USD 6,100,000,000 (2005) | Paid to share and bond holders, mainly by banks. |
| [NBC News / Associated Press](https://www.nbcnews.com/id/wbna4785653) | victim_financial_loss | USD 35,000,000,000 (2004) | Debt cancelled in bankruptcy. Creditors received shares in the new company, so their loss was smaller. |
| [US Securities and Exchange Commission](https://www.sec.gov/newsroom/press-releases/2003-81-honorable-jed-rakoff-approves-settlement-secs-claim-civil-penalty-against-worldcom) | fine_penalty | USD 750,000,000 (2003) | $500 million in cash and $250 million in shares, in place of a $2.25 billion penalty. Passed on to investors. |
| [MCI annual report for 2004](https://www.sec.gov/Archives/edgar/data/723527/000119312505052451/d10k.htm) | other | USD 37,532,000,000 (2002) | Debts settled in the bankruptcy, in millions, including the $2.25 billion penalty. Creditors received new shares of $8,472 million, new debt of $5,552 million and cash of $1,620 million. |
| [US District Court, In re WorldCom Securities Litigation](https://www.courtlistener.com/opinion/2568801/in-re-worldcom-inc-securities-litigation/) | other | USD 11,900,000,000 (2001) | Bonds sold in May 2001 on accounts later found false. An exposure, not a loss. |
| [WorldCom annual report for 2001](https://www.sec.gov/Archives/edgar/data/723527/000100547702001226/0001005477-02-001226.txt) | other | USD 1,595,000,000 (2001) | Cash from shares sold to holders of options and warrants; the sum is ours. |
