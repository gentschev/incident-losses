# UK Post Office Horizon scandal

`post-office-horizon-1999` · software_it · started 1999 · confidence medium

Faults in the Horizon accounting system led to sub-postmasters being wrongly accused and prosecuted over many years.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $649M | $1.46B | $2.34B |
| Loss to society | at least $242M | at least $348M | at least $501M |
| Loss to those harmed, lives and injuries priced | $649M | $1.53B | $2.52B |

The loss to society is a minimum. For a part of the loss nobody knows how much of it others gained, and that part is left out of it.

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Money losses of sub-postmasters: victim_financial_loss | 407.0 | 1,113.7 | 1,838.3 | not known | calculated |
| 2 | Lawyers and public inquiry: legal_admin | 241.8 | 348.2 | 501.5 | 1 | calculated |
| 3 | Payments for distress and lost liberty: death_injury_compensation (beside the loss, not added) | 313.7 | 1,038.4 | 1,745.0 | 0 | calculated |

### 1. Money losses of sub-postmasters

Lost earnings, lost businesses and other money losses. In assessed claims of the main scheme, 89 percent of what was offered was for money losses, 39 thousand pounds a claim (Post Office heads of loss, October 2026). Central gives that average to the 9,044 people paid a fixed 75,000 pounds, 89 percent of the payments to the court claimants and on appeal, and, by our assumption, half of the 392 million pounds paid to people who had been convicted. It takes off 36 million pounds of false shortfalls that were repaid. Low leaves out the fixed payments and halves the assumed shares. High applies 89 percent to all but the convicted, for whom it takes three quarters.

| | Formula | Gives | Stored, GBP of 2026 |
|---|---|---|---|
| low | `(n_short*a_short + n_earn*a_earn + n_oth*a_oth) + paid_appeals * ((n_short*a_short + n_earn*a_earn + n_oth*a_oth) / (n_short*a_short + n_earn*a_earn + n_dist*a_dist + n_inj*a_inj + n_oth*a_oth)) + 0.5 * paid_court * ((n_short*a_short + n_earn*a_earn + n_oth*a_oth) / (n_short*a_short + n_earn*a_earn + n_dist*a_dist + n_inj*a_inj + n_oth*a_oth)) + 0.5 * share_convicted * paid_convicted - repaid_shortfalls` | 319,821,993 | 319,821,993 |
| central | `(n_short*a_short + n_earn*a_earn + n_oth*a_oth) + fixed_awards * ((n_short*a_short + n_earn*a_earn + n_oth*a_oth) / (offers_first + offers_late)) + paid_appeals * ((n_short*a_short + n_earn*a_earn + n_oth*a_oth) / (n_short*a_short + n_earn*a_earn + n_dist*a_dist + n_inj*a_inj + n_oth*a_oth)) + paid_court * ((n_short*a_short + n_earn*a_earn + n_oth*a_oth) / (n_short*a_short + n_earn*a_earn + n_dist*a_dist + n_inj*a_inj + n_oth*a_oth)) + share_convicted * paid_convicted - repaid_shortfalls` | 875,025,001 | 875,025,001 |
| high | `(paid_main + paid_appeals + paid_court) * ((n_short*a_short + n_earn*a_earn + n_oth*a_oth) / (n_short*a_short + n_earn*a_earn + n_dist*a_dist + n_inj*a_inj + n_oth*a_oth)) + share_convicted_high * paid_convicted - repaid_shortfalls` | 1,444,392,814 | 1,444,392,814 |

To 2025 US dollars: divide by 0.7595 GBP for a dollar, then multiply by 0.9666 (US consumer prices).

### 2. Lawyers and public inquiry

Legal cost of running the payment schemes 130.9 million pounds and claimants' professional fees 59.0 million to September 2026 (UK government), and the public inquiry 83.7 million to March 2026. Low leaves out the inquiry. High uses the 160 million that the Post Office itself gave for legal work on the schemes, and adds the 91 million that its main law firm got for other work since the group action began (freedom of information reply, Law Gazette, 2026). Past prosecutions are not included.

| | Formula | Gives | Stored, GBP of 2026 |
|---|---|---|---|
| low | `scheme_legal + claimants_fees` | 189,900,000 | 190,000,000 |
| central | `scheme_legal + claimants_fees + inquiry` | 273,639,770 | 273,600,000 |
| high | `redress_legal_all + claimants_fees + inquiry + (hsf_all - hsf_redress)` | 393,739,770 | 394,000,000 |

To 2025 US dollars: divide by 0.7595 GBP for a dollar, then multiply by 0.9666 (US consumer prices).

### 3. Payments for distress and lost liberty

The rest of the 1,727 million pounds paid to September 2026: distress, loss of liberty, and the part of the fixed payments above the average assessed money loss. The 36 million pounds of repaid shortfalls is left out. Recorded beside the loss.

| | Formula | Gives | Stored, GBP of 2026 |
|---|---|---|---|
| low | `paid_total - repaid_shortfalls - ((paid_main + paid_appeals + paid_court) * ((n_short*a_short + n_earn*a_earn + n_oth*a_oth) / (n_short*a_short + n_earn*a_earn + n_dist*a_dist + n_inj*a_inj + n_oth*a_oth)) + share_convicted_high * paid_convicted - repaid_shortfalls)` | 246,507,186 | 246,507,186 |
| central | `paid_total - repaid_shortfalls - ((n_short*a_short + n_earn*a_earn + n_oth*a_oth) + fixed_awards * ((n_short*a_short + n_earn*a_earn + n_oth*a_oth) / (offers_first + offers_late)) + paid_appeals * ((n_short*a_short + n_earn*a_earn + n_oth*a_oth) / (n_short*a_short + n_earn*a_earn + n_dist*a_dist + n_inj*a_inj + n_oth*a_oth)) + paid_court * ((n_short*a_short + n_earn*a_earn + n_oth*a_oth) / (n_short*a_short + n_earn*a_earn + n_dist*a_dist + n_inj*a_inj + n_oth*a_oth)) + share_convicted * paid_convicted - repaid_shortfalls)` | 815,874,999 | 815,874,999 |
| high | `paid_total - repaid_shortfalls - ((n_short*a_short + n_earn*a_earn + n_oth*a_oth) + paid_appeals * ((n_short*a_short + n_earn*a_earn + n_oth*a_oth) / (n_short*a_short + n_earn*a_earn + n_dist*a_dist + n_inj*a_inj + n_oth*a_oth)) + 0.5 * paid_court * ((n_short*a_short + n_earn*a_earn + n_oth*a_oth) / (n_short*a_short + n_earn*a_earn + n_dist*a_dist + n_inj*a_inj + n_oth*a_oth)) + 0.5 * share_convicted * paid_convicted - repaid_shortfalls)` | 1,371,078,007 | 1,371,078,007 |

To 2025 US dollars: divide by 0.7595 GBP for a dollar, then multiply by 0.9666 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `n_short` | 3,208 | claimants offered | [Post Office, Horizon Shortfall Scheme data at 31 October 2026, table 4](http://www.corporate.postoffice.co.uk/en/horizon-scandal-pages/horizon-shortfall-scheme-information-and-data/) “Shortfall \| 3,208 \| £22,858” |
| `a_short` | 22,858 | GBP each | [Post Office, Horizon Shortfall Scheme data at 31 October 2026, table 4](http://www.corporate.postoffice.co.uk/en/horizon-scandal-pages/horizon-shortfall-scheme-information-and-data/) “Shortfall \| 3,208 \| £22,858” |
| `n_earn` | 457 | claimants offered | [Post Office, Horizon Shortfall Scheme data at 31 October 2026, table 4](http://www.corporate.postoffice.co.uk/en/horizon-scandal-pages/horizon-shortfall-scheme-information-and-data/) “Loss of Earnings \| 457 \| £100,271” |
| `a_earn` | 100,271 | GBP each | [Post Office, Horizon Shortfall Scheme data at 31 October 2026, table 4](http://www.corporate.postoffice.co.uk/en/horizon-scandal-pages/horizon-shortfall-scheme-information-and-data/) “Loss of Earnings \| 457 \| £100,271” |
| `n_dist` | 1,959 | claimants offered | [Post Office, Horizon Shortfall Scheme data at 31 October 2026, table 4](http://www.corporate.postoffice.co.uk/en/horizon-scandal-pages/horizon-shortfall-scheme-information-and-data/) “D&I \| 1,959 \| £4,561” Distress and inconvenience. |
| `a_dist` | 4,561 | GBP each | [Post Office, Horizon Shortfall Scheme data at 31 October 2026, table 4](http://www.corporate.postoffice.co.uk/en/horizon-scandal-pages/horizon-shortfall-scheme-information-and-data/) “D&I \| 1,959 \| £4,561” |
| `n_inj` | 117 | claimants offered | [Post Office, Horizon Shortfall Scheme data at 31 October 2026, table 4](http://www.corporate.postoffice.co.uk/en/horizon-scandal-pages/horizon-shortfall-scheme-information-and-data/) “Personal Injury \| 117 \| £69,772” |
| `a_inj` | 69,772 | GBP each | [Post Office, Horizon Shortfall Scheme data at 31 October 2026, table 4](http://www.corporate.postoffice.co.uk/en/horizon-scandal-pages/horizon-shortfall-scheme-information-and-data/) “Personal Injury \| 117 \| £69,772” |
| `n_oth` | 467 | claimants offered | [Post Office, Horizon Shortfall Scheme data at 31 October 2026, table 4](http://www.corporate.postoffice.co.uk/en/horizon-scandal-pages/horizon-shortfall-scheme-information-and-data/) “Other \| 467 \| £37,375” Counted as money losses. |
| `a_oth` | 37,375 | GBP each | [Post Office, Horizon Shortfall Scheme data at 31 October 2026, table 4](http://www.corporate.postoffice.co.uk/en/horizon-scandal-pages/horizon-shortfall-scheme-information-and-data/) “Other \| 467 \| £37,375” |
| `offers_first` | 2,417 | offers | [Post Office, Horizon Shortfall Scheme data at 31 October 2026, table 2](http://www.corporate.postoffice.co.uk/en/horizon-scandal-pages/horizon-shortfall-scheme-information-and-data/) “Settlement offers sent to date \| 2,417” |
| `offers_late` | 1,094 | offers | [Post Office, Horizon Shortfall Scheme data at 31 October 2026, table 3](http://www.corporate.postoffice.co.uk/en/horizon-scandal-pages/horizon-shortfall-scheme-information-and-data/) “Full assessment settlement offers sent to date \| 1,094” |
| `fixed_awards` | 9,044 | payments of 75,000 pounds | [Post Office, Horizon Shortfall Scheme data at 31 October 2026, table 5](http://www.corporate.postoffice.co.uk/en/horizon-scandal-pages/horizon-shortfall-scheme-information-and-data/) “£75k fixed sum payments made to date \| 9,044 \| £678m” |
| `paid_total` | 1,727,000,000 | GBP | [UK government, Horizon redress data at 30 September 2026](https://www.gov.uk/government/publications/post-office-horizon-financial-redress-and-legal-costs-data-for-2026/post-office-horizon-financial-redress-data-as-of-30-september-2026) “approximately £1,727 million has been paid to over 14,000 claimants” |
| `paid_main` | 1,080,000,000 | GBP | [UK government, Horizon redress data at 30 September 2026](https://www.gov.uk/government/publications/post-office-horizon-financial-redress-and-legal-costs-data-for-2026/post-office-horizon-financial-redress-data-as-of-30-september-2026) “Horizon Shortfall Scheme (HSS): £1,080 million total value of all payments” |
| `paid_appeals` | 18,000,000 | GBP | [UK government, Horizon redress data at 30 September 2026](https://www.gov.uk/government/publications/post-office-horizon-financial-redress-and-legal-costs-data-for-2026/post-office-horizon-financial-redress-data-as-of-30-september-2026) “Horizon Shortfall Scheme Appeals (HSSA): £18 million total value of all payments” |
| `paid_court` | 237,000,000 | GBP | [UK government, Horizon redress data at 30 September 2026](https://www.gov.uk/government/publications/post-office-horizon-financial-redress-and-legal-costs-data-for-2026/post-office-horizon-financial-redress-data-as-of-30-september-2026) “Group Litigation Order (GLO) Scheme: £237 million total value of all payments” |
| `paid_convicted` | 392,000,000 | GBP | [UK government, Horizon redress data at 30 September 2026](https://www.gov.uk/government/publications/post-office-horizon-financial-redress-and-legal-costs-data-for-2026/post-office-horizon-financial-redress-data-as-of-30-september-2026) “Horizon Convictions Redress Scheme (HCRS): £324 million total value of all payments” 324 million plus 68 million from the earlier Overturned Convictions scheme. |
| `share_convicted` | 0.5 | share | **Our judgement.** Part of the payments to convicted people that stands for lost money and not for lost liberty. Our assumption. No split is published. The low case halves it. |
| `share_convicted_high` | 0.75 | share | **Our judgement.** High case for the same share. Our assumption. |
| `repaid_shortfalls` | 36,100,000 | GBP | [Post Office, freedom of information reply FOI2024/00003](http://corporate.postoffice.co.uk/media/dccfwsrh/3-foia-response_foi2024_00003_redacted.pdf) “received from postmasters as a result of shortfalls which were potentially caused by Horizon errors, totals £36.1m” Best estimate at February 2024. Probably too low. |
| `scheme_legal` | 130,900,000 | GBP | [UK government, legal cost of the schemes at 30 September 2026](https://www.gov.uk/government/publications/post-office-horizon-financial-redress-and-legal-costs-data-for-2026/post-office-horizon-redress-legal-costs-data-as-of-30-september-2026) “a total of £130.9 million has been paid in legal costs to administer the schemes” |
| `claimants_fees` | 59,000,000 | GBP | [UK government, professional fees of claimants at 30 September 2026](https://www.gov.uk/government/publications/post-office-horizon-financial-redress-and-legal-costs-data-for-2026/post-office-horizon-redress-legal-costs-data-as-of-30-september-2026) “the total professional fees paid was £59 million” |
| `inquiry` | 83,739,770 | GBP | [Post Office Horizon IT Inquiry financial report](https://www.postofficehorizoninquiry.org.uk/sites/default/files/2026-08/Post_Office_Horizon_IT_Inquiry_Financial_Report_1_April_2025_-_31_March_2026.pdf) “from its start up to the end of FY25/26 is £83,739,770.28 (excluding VAT)” |
| `redress_legal_all` | 160,000,000 | GBP | [Law Gazette, September 2026, freedom of information reply](https://www.lawgazette.co.uk/news/post-office-pays-another-25m-to-law-firms-for-redress-work/5127982.article) “the legal costs of the remediation unit to establish and manage the various redress schemes is around £160m” Wider than the 130.9 million in the government data. |
| `hsf_all` | 202,000,000 | GBP | [Law Gazette, September 2026, freedom of information reply](https://www.lawgazette.co.uk/news/post-office-pays-another-25m-to-law-firms-for-redress-work/5127982.article) “Herbert Smith Freehills has been paid £202m for its work on behalf of the organisation” Over 12 years, since the group action began. |
| `hsf_redress` | 111,000,000 | GBP | [Law Gazette, September 2026, freedom of information reply](https://www.lawgazette.co.uk/news/post-office-pays-another-25m-to-law-firms-for-redress-work/5127982.article) “of which Herbert Smith Freehills (£111m) and Peters & Peters (£45m) have been paid the bulk” Part of the 202 million that is already in the 160 million. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Money losses of sub-postmasters | Payments are split into money losses and distress with the published heads of loss of the main scheme. | It is the only scheme that publishes the split. Money losses are 89 percent of what was offered. |  |  |
| Money losses of sub-postmasters | People who took the fixed 75,000 pounds are given the average assessed money loss of 39,000 pounds. | Most took the fixed sum because their own claim was smaller, but nobody has published their losses. | Count all of the fixed payments at the 89 percent share, as in the high case. *Disputed:* A reviewer would say that people who chose the fixed sum lost less than the average, so the amount is too high. | +$600M |
| Money losses of sub-postmasters | Half of the 392 million pounds paid to people who had been convicted counts as lost money. | Our assumption. No split is published. | Count three quarters. | +$125M |
| Money losses of sub-postmasters | False shortfalls that were repaid are taken off. | That money is no longer lost. | Leave them in. | +$45.9M |
| Payments for distress and lost liberty | Recorded beside the loss. | Payments for distress are not a loss of money. | Add them to the loss, which gives everything that was paid. | +$1.04B |
| Lawyers and public inquiry | Past prosecutions are left out. The group action of 2019 is only in the high amount. | No amount is on record for prosecutions. The main law firm's other work since the group action began cost 91 million pounds, and part of it may have nothing to do with the case. |  |  |

## Lives and injuries

Deaths: 0 / 13 / 13 (low / central / high). Families named 13 people who took their own lives; the inquiry could not determine causation. Attempts are not counted as injuries.

Serious injuries: 0 / 0 / 0 (low / central / high). None reported in sources opened.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The split between money losses and distress is estimated from the published heads of loss of one scheme. Payments for distress and wrongful imprisonment are recorded beside the loss. The cost of past prosecutions and of the 2019 group action is not included.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [UK government redress data](https://www.gov.uk/government/publications/post-office-horizon-financial-redress-and-legal-costs-data-for-2026/post-office-horizon-financial-redress-data-as-of-30-september-2026) | settlement_compensation | GBP 1,727,000,000 (2026) | Paid to date to 30 September 2026 |
| [UK government, legal cost of the schemes](https://www.gov.uk/government/publications/post-office-horizon-financial-redress-and-legal-costs-data-for-2026/post-office-horizon-redress-legal-costs-data-as-of-30-september-2026) | response_cleanup | GBP 130,900,000 (2026) | To 30 September 2026 |
| [UK government, claimants' professional fees](https://www.gov.uk/government/publications/post-office-horizon-financial-redress-and-legal-costs-data-for-2026/post-office-horizon-redress-legal-costs-data-as-of-30-september-2026) | response_cleanup | GBP 59,000,000 (2026) | To 30 September 2026 |
| [Post Office Horizon IT Inquiry financial report](https://www.postofficehorizoninquiry.org.uk/sites/default/files/2026-08/Post_Office_Horizon_IT_Inquiry_Financial_Report_1_April_2025_-_31_March_2026.pdf) | response_cleanup | GBP 83,739,770 (2026) | Start of the inquiry to March 2026, without VAT |
| [Post Office, shortfalls paid by postmasters](http://corporate.postoffice.co.uk/media/dccfwsrh/3-foia-response_foi2024_00003_redacted.pdf) | victim_financial_loss | GBP 36,100,000 (2024) | Best estimate at February 2024; likely too low |
