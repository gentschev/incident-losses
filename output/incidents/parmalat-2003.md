# Parmalat fraud

`parmalat-2003` · fraud · started 2003-12 · confidence medium

A dairy group invented a bank account and hid debts for more than a decade.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $8.82B | $19.8B | $29.1B |
| Loss to society | $548M | $633M | $792M |
| Loss to those harmed, lives and injuries priced | $8.82B | $19.8B | $29.1B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Creditors, less fees: victim_financial_loss | 8,274.9 | 17,024.8 | 24,012.9 | 0 | calculated |
| 2 | Banks and auditors that paid: victim_financial_loss | 0.0 | 2,128.0 | 4,255.9 | 0 | adjusted |
| 3 | Advisers and administration: legal_admin | 548.4 | 633.5 | 791.9 | 1 | calculated |

### 1. Creditors, less fees

Unsecured claims of 21.2 billion euros less 6.9 billion that repeat bonds through guarantees (2005 prospectus), less 1.78 billion new shares at 3.03 euros, less the fees below. All of this debt was held on false accounts. High values the shares at 1 euro. Low takes half, because the dairy group lost money of its own (our judgement).

| | Formula | Gives | Stored, EUR of 2003 |
|---|---|---|---|
| low | `0.5 * ((claims - (rep_a + rep_b + rep_c + rep_d)) - shares * price) - (advisers_2005 + legal_2007 + legal_2008)` | 4,182,550,000 | 4,180,000,000 |
| central | `(claims - (rep_a + rep_b + rep_c + rep_d)) - shares * price - (advisers_2005 + mean(legal_2006_low, legal_2006_high) + legal_2007 + legal_2008)` | 8,599,800,000 | 8,600,000,000 |
| high | `(claims - (rep_a + rep_b + rep_c + rep_d)) - shares * nominal - range_reported_high * (advisers_2005 + mean(legal_2006_low, legal_2006_high) + legal_2007 + legal_2008)` | 12,133,275,000 | 12,130,000,000 |

To 2025 US dollars: divide by 0.884 EUR for a dollar, then multiply by 1.7501 (US consumer prices).

### 2. Banks and auditors that paid

Paid to the new Parmalat company by banks and auditors after it sued them: about 2 billion euros by March 2011 (Bloomberg; 1.2 billion by early 2008, CFO magazine). As with Enron, the payments settled two things at once: money the banks had received before the collapse, which is a return, and their part in the fraud, which moves the loss to them. The split was not found; half is counted. Low: all of it was a return. High: all of it moved the loss. It does not repeat the row above, because the creditors' new shares are already valued at a price that included hoped-for wins in these lawsuits.

| | Formula | Gives | Stored, EUR of 2007 |
|---|---|---|---|
| low | `zero_banks` | 0 | 0 |
| central | `half_moved * settlements_2011` | 1,000,000,000 | 1,000,000,000 |
| high | `settlements_2011` | 2,000,000,000 | 2,000,000,000 |

To 2025 US dollars: divide by 0.7297 EUR for a dollar, then multiply by 1.5527 (US consumer prices).

### 3. Advisers and administration

Advisers of about 170 million euros up to 2005 (The Lawyer), then legal costs of 40 to 45 million in 2006, 55 million in 2007 and 52 million in 2008 (MilanoFinanza and the company's results). Low leaves out the figure for 2006, because the money paid in 2007 includes bills for 2006. High is the standard range for booked costs. Costs after 2008 were not found. Creditors bore these, so their row is lower by the same amount.

| | Formula | Gives | Stored, EUR of 2003 |
|---|---|---|---|
| low | `advisers_2005 + legal_2007 + legal_2008` | 277,200,000 | 277,000,000 |
| central | `advisers_2005 + mean(legal_2006_low, legal_2006_high) + legal_2007 + legal_2008` | 319,700,000 | 320,000,000 |
| high | `range_reported_high * (advisers_2005 + mean(legal_2006_low, legal_2006_high) + legal_2007 + legal_2008)` | 399,625,000 | 400,000,000 |

To 2025 US dollars: divide by 0.884 EUR for a dollar, then multiply by 1.7501 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `claims` | 21,214,400,000 | EUR | [Parmalat prospectus 2005 (Borsa Italiana)](https://www.borsaitaliana.it/mediasource/borsa/db/altreammis/prospetti/754pros_1_20050509_it.pdf) “Totale \| 26.692,7 \| 21.214,4” Unsecured claims of outsiders. |
| `rep_a` | 5,427,800,000 | EUR | [Parmalat prospectus 2005 (Borsa Italiana)](https://www.borsaitaliana.it/mediasource/borsa/db/altreammis/prospetti/754pros_1_20050509_it.pdf) First of four amounts in the table that repeat bonds of finance companies through guarantees. |
| `rep_b` | 335,100,000 | EUR | [Parmalat prospectus 2005 (Borsa Italiana)](https://www.borsaitaliana.it/mediasource/borsa/db/altreammis/prospetti/754pros_1_20050509_it.pdf) “Parmalat Capital Netherlands \| BV \| 335,1 \| 335,1 \| 0,0 \| 17,7” Second of the four repeated amounts. |
| `rep_c` | 573,800,000 | EUR | [Parmalat prospectus 2005 (Borsa Italiana)](https://www.borsaitaliana.it/mediasource/borsa/db/altreammis/prospetti/754pros_1_20050509_it.pdf) “Parmalat Soparfi SA \| \| 806,4 \| 573,8 \| 232,6 \| 169,5” Third of the four repeated amounts. |
| `rep_d` | 564,800,000 | EUR | [Parmalat prospectus 2005 (Borsa Italiana)](https://www.borsaitaliana.it/mediasource/borsa/db/altreammis/prospetti/754pros_1_20050509_it.pdf) “Parmalat Netherlands BV \| \| 857,7 \| 564,8 \| 292,9 \| 54,9” Fourth of the four repeated amounts. |
| `shares` | 1,780,000,000 | shares | [Parmalat prospectus 2005 (Borsa Italiana)](https://www.borsaitaliana.it/mediasource/borsa/db/altreammis/prospetti/754pros_1_20050509_it.pdf) “Totale \| 1.780,0 \| 100%” New shares for creditors, one for each euro recovered. |
| `price` | 3.03 | EUR per share | [The Irish Times, October 2005](https://www.irishtimes.com/business/parmalat-shares-make-confident-return-1.502361) “Parmalat has a market value of €4.8 billion” Price on the first day of trading. |
| `nominal` | 1 | EUR per share | [Parmalat prospectus 2005 (Borsa Italiana)](https://www.borsaitaliana.it/mediasource/borsa/db/altreammis/prospetti/754pros_1_20050509_it.pdf) One share was given for each euro recovered. |
| `advisers_2005` | 170,000,000 | EUR | [The Lawyer, April 2005](https://www.thelawyer.com/litigation-pushes-parmalat-legal-expenses-to-e100m-2/) “total advisers’ fees could hit €170m” To the relisting of the company in 2005. |
| `legal_2006_low` | 40,000,000 | EUR | [MilanoFinanza, 2006](https://www.milanofinanza.it/news/caro-parcella-per-parmalat-nel-2006-40-45-mln-ai-legali-1270127) “stimata intorno ai 40-45 milioni di euro per la fine” Lower end for 2006. |
| `legal_2006_high` | 45,000,000 | EUR | [MilanoFinanza, 2006](https://www.milanofinanza.it/news/caro-parcella-per-parmalat-nel-2006-40-45-mln-ai-legali-1270127) “stimata intorno ai 40-45 milioni di euro per la fine” Upper end for 2006. |
| `legal_2007` | 55,000,000 | EUR | [Parmalat, results for 2007](https://www.marketpress.info/notiziario_det.php?art=59638) “esborsi per spese legali per 55 milioni di euro” Paid in 2007. It includes some bills for 2006. |
| `legal_2008` | 52,200,000 | EUR | [MilanoFinanza, 2009](https://www.milanofinanza.it/news/dividendo-da-0-173-euro-per-parmalat-1595372) “52,2 milioni di spese legali” |
| `settlements_2011` | 2,000,000,000 | EUR | [Bloomberg, 31 March 2011](https://www.bloomberg.com/news/articles/2011-03-31/parmalat-s-bondi-turns-to-banks-he-sued-to-ward-off-lactalis) “reaping about 2 billion euros ($2.8 billion) from suing former creditors, including the nation’s biggest lenders” All that banks and auditors had paid to the company by March 2011. |
| `settlements_2008` | 1,200,000,000 | EUR | [CFO magazine, 2008](https://www.cfo.com/news/the-spill-over-effect/672804/) “The company has collected €1.2 billion in legal proceeds to date” Used only for an alternative. |
| `half_moved` | 0.5 | share | **Our judgement.** The payments settled two things at once: money the banks had received before the collapse, and their part in the fraud. The split was not found, so half is counted as a loss that moved to them, as for Enron. |
| `zero_banks` | 0 | EUR | **Our judgement.** The low case treats all that the banks paid as a return of money they had received. |

Standard values from `data/cost_model.toml`: `range_reported_high` = 1.25.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Creditors, less fees | Claims that repeat bonds through guarantees are taken off. | They would count one debt twice. |  |  |
| Creditors, less fees | The new shares are valued at the price of the first day of trading. | It is what a creditor could sell for. The price included hoped-for wins in lawsuits against banks. | Value them at 1 euro. | +$7.15B |
| Creditors, less fees | The low amount takes half. | The dairy group lost money of its own. The share is a judgement. |  |  |
| Creditors, less fees | All unsecured debt is treated as caused by the fraud. | All of this debt was held on false accounts. |  |  |
| Banks and auditors that paid | Half of what the banks and auditors paid counts as a loss that moved to them. | They settled two things at once and the split was not found. The same rule is used for Enron. | Use the 1.2 billion euros collected by early 2008. *Disputed:* A reviewer would say that suits to win back old payments brought in much of the money, so less than half moved the loss. | −$851M |

This record is also in `data/scope_tests.csv`: Payments by banks and advisers to victims of fraud taken off. The half that is counted treated as a return

This record is also in `data/scope_tests.csv`: Long-running frauds dated by their start. False accounts for more than a decade

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No direct deaths in the sources read. Suicides linked to the losses were not researched.

Serious injuries: 0 / 0 / 0 (low / central / high). Zero by type of event: a loss of money with no accident or violence. Illness from stress was not researched.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Creditors were given shares in the relisted company, valued here at the first day's price of 3.03 euros. That price included hoped-for wins in lawsuits against banks. Losses of people who bought shares in earlier years were not found.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [BBC News](http://news.bbc.co.uk/2/hi/business/7790803.stm) | victim_financial_loss | EUR 14,000,000,000 (2003) | Hole in the accounts, before recoveries. |
| [DairyReporter](https://www.dairyreporter.com/Article/2005/04/01/Parmalat-suffers-public-floatation-setback) | other | EUR 20,000,000,000 (2005) | Creditor claims a judge admitted, against 14 billion proposed by the administrator. |
| [Parmalat prospectus 2005 (Borsa Italiana)](https://www.borsaitaliana.it/mediasource/borsa/db/altreammis/prospetti/754pros_1_20050509_it.pdf) | other | EUR 21,214,400,000 (2003) | Unsecured claims of outsiders, in millions, in the second column. About 6.9 billion repeats bonds of finance companies through guarantees. |
| [The Irish Times](https://www.irishtimes.com/business/parmalat-shares-make-confident-return-1.502361) | settlement_compensation | EUR 4,800,000,000 (2005) | Value of the new shares given to creditors on the first day of trading. A recovery, not a loss. |
| [The Lawyer](https://www.thelawyer.com/litigation-pushes-parmalat-legal-expenses-to-e100m-2/) | other | EUR 170,000,000 (2005) | Advisers' fees expected in the rescue. |
| [Ferrarini and Giudici, European Corporate Governance Institute](https://www.ecgi.global/sites/default/files/2026-10/law-040-2005_financial_scandals_and_the_role_of_private_enforcement_the_p.pdf) | other | EUR 14,200,000,000 (2003) | Money used up by the group from 1990 to the collapse, of which 5.3 billion was interest and fees. |
