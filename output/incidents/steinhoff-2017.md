# Steinhoff accounting fraud

`steinhoff-2017` · misconduct_legal · started 2017-12 · confidence low

A furniture retailer inflated profits through deals with companies linked to its managers.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $2.22B | $5.21B | $11.3B |
| Loss to society | $663M | $663M | $829M |
| Loss to those harmed, lives and injuries priced | $2.22B | $5.21B | $11.3B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Creditors, less fees: victim_financial_loss | 0.0 | 1,028.2 | 4,866.6 | 0 | calculated |
| 2 | Buyers of new shares: victim_financial_loss | 1,553.5 | 3,519.4 | 5,596.6 | 0 | calculated |
| 3 | Advisers and investigators: legal_admin | 663.2 | 663.2 | 829.4 | 1 | adopted |

### 1. Creditors, less fees

Creditors. Principal of about 10.2 billion euros at the 2019 deal, less 9.1 billion paid or still in hand by March 2026 (Moneyweb 2023, Ibex accounts 2026), less the fees below. High: the 10.4 billion owed in June 2023, with interest, less 6.6 billion. Low: principal recovered.

| | Formula | Gives | Stored, EUR of 2017 |
|---|---|---|---|
| low | `zero_low` | 0 | 0 |
| central | `(debt_2023 - interest_added + repaid_2023) - repaid_2023 - (repaid_2024 + debt_2025 + interest_2025 + debt_2026 + interest_2026 + in_hand) - advisers_all` | 693,000,000 | 693,000,000 |
| high | `owed_2023 - (repaid_2024 + debt_2025 + interest_2025 + debt_2026 + interest_2026 + in_hand) - range_reported_high * advisers_all` | 3,281,250,000 | 3,280,000,000 |

To 2025 US dollars: divide by 0.8852 EUR for a dollar, then multiply by 1.3134 (US consumer prices).

### 2. Buyers of new shares

New shares sold on false accounts: 2.45 billion euros in 2016 and 1.33 billion in the year to June 2015, less about 1.4 billion (24 billion rand) paid to claimants. Low: 2016 only. High: nothing deducted. Shares given in exchange for companies are left out.

| | Formula | Gives | Stored, EUR of 2017 |
|---|---|---|---|
| low | `shares_2016 - claimants_zar / fx("ZAR", 2022) * fx("EUR", 2022)` | 1,053,555,745 | 1,047,000,000 |
| central | `shares_2016 + shares_2015 - claimants_zar / fx("ZAR", 2022) * fx("EUR", 2022)` | 2,378,555,745 | 2,372,000,000 |
| high | `shares_2016 + shares_2015` | 3,772,000,000 | 3,772,000,000 |

To 2025 US dollars: divide by 0.8852 EUR for a dollar, then multiply by 1.3134 (US consumer prices).

### 3. Advisers and investigators

Advisers and investigators: 447 million euros from late 2017 to 2023, added up from the annual reports by Bloomberg. The reports that we read ourselves give 117, 158 and 58 million for 2018, 2019 and 2020. The sum is what was paid, so low is the same. High is the standard range for booked costs and leaves room for the years after 2022. The creditors' row is lower by the same amount.

| | Formula | Gives | Stored, EUR of 2017 |
|---|---|---|---|
| low | `advisers_all` | 447,000,000 | 447,000,000 |
| central | `advisers_all` | 447,000,000 | 447,000,000 |
| high | `range_reported_high * advisers_all` | 558,750,000 | 559,000,000 |

To 2025 US dollars: divide by 0.8852 EUR for a dollar, then multiply by 1.3134 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `debt_2023` | 10,600,000,000 | EUR | [Moneyweb, 2023](https://www.moneyweb.co.za/moneyweb-opinion/columnists/finally-some-moves-at-steinhoff/) “amounts due to the creditors have ballooned to €10.6 billion” Debt in 2023 with interest. |
| `interest_added` | 2,900,000,000 | EUR | [Moneyweb, 2023](https://www.moneyweb.co.za/moneyweb-opinion/columnists/finally-some-moves-at-steinhoff/) “the interest during that period was €2.9 billion” Interest added to the debt since the 2019 deal. |
| `repaid_2023` | 2,500,000,000 | EUR | [Moneyweb, 2023](https://www.moneyweb.co.za/moneyweb-opinion/columnists/finally-some-moves-at-steinhoff/) “Steinhoff has managed to pay €2.5 billion to the creditors” Repaid by 2023. With the two amounts above it gives principal of 10.2 billion at the 2019 deal. |
| `repaid_2024` | 57,000,000 | EUR | [Ibex Topco annual accounts 2025](https://ibexholdings.co.za/downloads/2026/Ibex%20Topco%20BV%20Annual%20Financial%20Statements%2030%20Sept%202025.pdf) Debt 56 million and interest 1 million, year to September 2024. |
| `debt_2025` | 2,163,000,000 | EUR | [Ibex Topco annual accounts 2025](https://ibexholdings.co.za/downloads/2026/Ibex%20Topco%20BV%20Annual%20Financial%20Statements%2030%20Sept%202025.pdf) “Repayment of debt (167) (556) (1 440) (2 163) Repayment of interest (11) (415) (860) (1 286)” Year to September 2025. |
| `interest_2025` | 1,286,000,000 | EUR | [Ibex Topco annual accounts 2025](https://ibexholdings.co.za/downloads/2026/Ibex%20Topco%20BV%20Annual%20Financial%20Statements%2030%20Sept%202025.pdf) “Repayment of debt (167) (556) (1 440) (2 163) Repayment of interest (11) (415) (860) (1 286)” Year to September 2025. |
| `debt_2026` | 225,000,000 | EUR | [Ibex Topco half-year accounts, March 2026](https://ibexholdings.co.za/downloads/2026/Ibex-Topco-BV-Q2-2026.pdf) “Repayments of borrowings 2.3 (225) (964) Interest paid 2.3 (213) (328)” Half year to March 2026. |
| `interest_2026` | 213,000,000 | EUR | [Ibex Topco half-year accounts, March 2026](https://ibexholdings.co.za/downloads/2026/Ibex-Topco-BV-Q2-2026.pdf) “Repayments of borrowings 2.3 (225) (964) Interest paid 2.3 (213) (328)” Half year to March 2026. |
| `in_hand` | 2,616,000,000 | EUR | [Ibex Topco half-year accounts, March 2026](https://ibexholdings.co.za/downloads/2026/Ibex-Topco-BV-Q2-2026.pdf) Assets still in hand at the end of March 2026. |
| `owed_2023` | 10,400,000,000 | EUR | [Amsterdam District Court, 2023](https://www.lexboost.com/rechtspraak/ECLI:NL:RBAMS:2023:4152) “De schuldeisers, met een belang van ongeveer € 10,4 miljard” Owed in June 2023, with interest. |
| `zero_low` | 0 | EUR | **Our judgement.** The low case assumes that creditors get all their principal back. |
| `shares_2016` | 2,447,000,000 | EUR | [Steinhoff annual report 2016](https://ir-api.eqs.com/media/document/ec9cf346-22f4-4975-8053-424db5bc92b8/assets/NL0011375019-JA-2015-EQ-E-02.pdf?disposition=inline) “Total gross proceeds to Steinhoff N.V. from the above transactions were €2 447 million” Sold in September 2016. |
| `shares_2015` | 1,325,000,000 | EUR | [Steinhoff annual report 2016, cash flow statement](https://ir-api.eqs.com/media/document/ec9cf346-22f4-4975-8053-424db5bc92b8/assets/NL0011375019-JA-2015-EQ-E-02.pdf?disposition=inline) “Proceeds of ordinary shares issued 1 683 1 325” Second figure, year to June 2015. |
| `claimants_zar` | 24,000,000,000 | ZAR | [Business Report (IOL), 2023](https://iol.co.za/business-report/companies/2023-03-24-once-mighty-steinhoff-nears-end-of-days-after-shareholders-reject-debt-plan) “the company reached a R24bn settlement with creditors” Settlement with claimants, about 1.4 billion euros. |
| `adv_2018` | 117,000,000 | EUR | [Steinhoff annual report 2018](https://static.pmg.org.za/190904STEINHOFF-ANNUAL-REPORT-2018.pdf) “Advisory fees for the Reporting Period amounted to €117 million” From the annual report. Used as a check on the total: the three years read add to 333 million. |
| `adv_2019` | 158,000,000 | EUR | [Steinhoff annual report 2020](https://www.eqs-news.com/media/document/5aa7988f-774e-4ecb-b8d4-a37a76a0032d/assets/NL0011375019-JA-2019-EQ-E-00.pdf) “Advisory fees for the Reporting Period amounted to €58 million (2019: €158 million)” From the annual report. Used as a check on the total: the three years read add to 333 million. |
| `adv_2020` | 58,000,000 | EUR | [Steinhoff annual report 2020](https://www.eqs-news.com/media/document/5aa7988f-774e-4ecb-b8d4-a37a76a0032d/assets/NL0011375019-JA-2019-EQ-E-00.pdf) “Advisory fees for the Reporting Period amounted to €58 million (2019: €158 million)” From the annual report. Used as a check on the total: the three years read add to 333 million. |
| `advisers_all` | 447,000,000 | EUR | [Bloomberg, July 2023](https://news.bloomberglaw.com/esg/steinhoffs-end-comes-as-advisers-collect-495-million-in-fees) “outside parties have received €447 million ($495 million) since late 2017, according to annual reports” Late 2017 to the last annual report before July 2023. |

Standard values from `data/cost_model.toml`: `range_reported_high` = 1.25.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Creditors, less fees | Creditors' loss is measured on principal and not on the debt with interest. | Interest added after the collapse is not money lent. | Start from what was owed in June 2023. *Disputed:* A reviewer would say that payments labelled as interest are taken off the principal, so the loss is too low. | +$4.01B |
| Creditors, less fees | Assets still in hand count as paid. | They belong to the creditors and are being sold. | Do not count them. | +$3.88B |
| Buyers of new shares | Only shares sold for cash are counted. | Their buyers paid money in on false accounts. Shares given in exchange for companies are left out. |  |  |
| Buyers of new shares | The settlement with claimants is taken off. | It came from the company, which did the wrong. | Do not take it off. | +$2.08B |
| the whole record | The fall in the share price and the €6.5 billion of false transactions are not counted. | The first is a fall in market value. The second is the size of the false accounts. |  |  |
| Advisers and investigators | The total for all years comes from a news report that added up the annual reports. | We read only the first three years ourselves. They fit the total. | Count only those three years. | −$169M |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No direct deaths in the sources read. Suicides linked to the losses were not researched.

Serious injuries: 0 / 0 / 0 (low / central / high). Zero by type of event: a loss of money with no accident or violence. Illness from stress was not researched.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The company was wound up and its assets passed to creditors in 2023; sales were still going on in 2026. Banks that financed the main shareholder's purchase of new shares lost about 1 billion euros, which is inside the figure for new shares. The fall in the share price is not counted. Dated by when it was found or collapsed; the conduct began in 2009.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Moneyweb / Reuters on the PwC report](https://www.moneyweb.co.za/news/companies-and-deals/steinhoff-deals-come-back-to-haunt-it-in-pwc-investigation) | other | EUR 6,500,000,000 (2017) | Size of the false transactions. Not a loss. |
| [Business Report (IOL)](https://iol.co.za/business-report/companies/2023-03-24-once-mighty-steinhoff-nears-end-of-days-after-shareholders-reject-debt-plan) | settlement_compensation | ZAR 24,000,000,000 (2022) | Settlement with claimants. |
| [Financial Mail](https://www.businesslive.co.za/fm/features/cover-story/2025-02-06-inside-the-pwc-report-what-really-brought-steinhoff-to-its-knees) | market_cap | ZAR 230,000,000,000 (2017) | Fall in market value within days. The earlier price rested on false profits. |
| [Amsterdam District Court](https://www.lexboost.com/rechtspraak/ECLI:NL:RBAMS:2023:4152) | victim_financial_loss | EUR 4,300,000,000 (2023) | Creditors' shortfall if they had seized the assets, including interest. |
| [Steinhoff annual report 2016](https://ir-api.eqs.com/media/document/ec9cf346-22f4-4975-8053-424db5bc92b8/assets/NL0011375019-JA-2015-EQ-E-02.pdf?disposition=inline) | other | EUR 2,447,000,000 (2016) | New shares sold in September 2016. An exposure, not a loss. |
| [Ibex Topco annual accounts 2025](https://ibexholdings.co.za/downloads/2026/Ibex%20Topco%20BV%20Annual%20Financial%20Statements%2030%20Sept%202025.pdf) | settlement_compensation | EUR 3,449,000,000 (2025) | Debt and interest repaid to creditors in the year to September 2025, in millions; the sum of the two is ours. Ibex took over Steinhoff's assets in 2023. |
| [Steinhoff annual report 2020](https://www.eqs-news.com/media/document/5aa7988f-774e-4ecb-b8d4-a37a76a0032d/assets/NL0011375019-JA-2019-EQ-E-00.pdf) | other | EUR 216,000,000 (2020) | Advisers' and investigators' fees in 2020 and 2019; the sum is ours. They were 117 million in 2018. |
