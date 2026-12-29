# Fen-phen diet drugs (Pondimin, Redux)

`fen-phen-1996` · product_health · started 1996 · confidence low

Diet drugs taken by millions of Americans caused heart valve damage and rare fatal lung hypertension.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $4.42B | $10.5B | $15.6B |
| Loss to society | $4.29B | $10.3B | $15.3B |
| Loss to those harmed, lives and injuries priced | $4.59B | $12.5B | $55B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Lawyers and courts: legal_admin | 3,579.4 | 9,033.6 | 11,931.2 | 1 | calculated |
| 2 | Valve operations and heart tests: health_care | 378.4 | 802.8 | 2,778.3 | 1 | calculated |
| 3 | Withdrawal of the drugs: response_cleanup | 288.8 | 361.0 | 451.3 | 1 | adopted |
| 4 | Lost profit on the two drugs: business_interruption | 168.5 | 280.8 | 477.3 | 0.25 | adjusted |
| 5 | Payments for injury claims: death_injury_compensation (beside the loss, not added) | 23,692.0 | 35,964.0 | 35,964.0 | 0 | adopted |

### 1. Lawyers and courts

A quarter (10 to 33 percent) of $21.1B of charges for US injury claims. The company does not itemise its own defence cost.

| | Formula | Gives | Stored, USD of 2004 |
|---|---|---|---|
| low | `charges * legal_injury_low` | 2,110,000,000 | 2,100,000,000 |
| central | `charges * legal_injury_central` | 5,275,000,000 | 5,300,000,000 |
| high | `charges * legal_injury_high` | 6,963,000,000 | 7,000,000,000 |

To 2025 US dollars: multiply by 1.7045 (US consumer prices).

### 2. Valve operations and heart tests

Valve operations and heart tests. About 5,000 operations: 6 million users, 35 in 10,000 with a newly found valve disorder after four months of use or more (Jick 1998), and 24 percent of reported cases needing surgery (27 of 113, CDC 1997). An operation costs about $42,000: the middle of repair and replacement in US hospitals plus a quarter for doctors. Heart tests for 298,000 people, 204,684 paid by the settlement fund and 93,643 claimants, at $800 (US District Court). Low takes the rate after less than four months of use, 7.1 in 10,000, and only the tests of the fund. High takes the 0.44 percent of operations found among patients of one clinic (Dahl 2008), 26,400, and tests for one user in ten.

| | Formula | Gives | Stored, USD of 2004 |
|---|---|---|---|
| low | `users * valve_rate_short * surgery_share * cost_operation + tests_programme * cost_test * cpi(2000, 2004)` | 222,141,849 | 222,000,000 |
| central | `operations * cost_operation + (tests_programme + tests_claimants) * cost_test * cpi(2000, 2004)` | 471,441,237 | 471,000,000 |
| high | `users * operation_rate_high * cost_operation + users * tested_share * cost_test * cpi(2000, 2004)` | 1,629,591,243 | 1,630,000,000 |

To 2025 US dollars: multiply by 1.7045 (US consumer prices).

### 3. Withdrawal of the drugs

American Home Products took special charges of $180M in 1997 for the withdrawal: returned and destroyed stock and closing costs (Form 10-K). The amount is before tax. Low and high are the standard range for booked costs (0.8 and 1.25 times).

| | Formula | Gives | Stored, USD of 1997 |
|---|---|---|---|
| low | `(withdrawal) * range_reported_low` | 144,000,000 | 144,000,000 |
| central | `withdrawal` | 180,000,000 | 180,000,000 |
| high | `(withdrawal) * range_reported_high` | 225,000,000 | 225,000,000 |

To 2025 US dollars: multiply by 2.0057 (US consumer prices).

### 4. Lost profit on the two drugs

The company put lost profit at about 4 cents a share for 1997 and 10 cents for 1998, about $91M after tax on 650M shares, or $140M before the federal tax of 35 percent. Other weight-loss drugs took part of the sales. Low and high are the standard range for estimates (0.6 and 1.7 times).

| | Formula | Gives | Stored, USD of 1997 |
|---|---|---|---|
| low | `((eps_q3 + eps_q4 + eps_1998) * shares / (1 - tax_rate)) * range_estimate_low` | 84,000,000 | 84,000,000 |
| central | `(eps_q3 + eps_q4 + eps_1998) * shares / (1 - tax_rate)` | 140,000,000 | 140,000,000 |
| high | `((eps_q3 + eps_q4 + eps_1998) * shares / (1 - tax_rate)) * range_estimate_high` | 238,000,000 | 238,000,000 |

To 2025 US dollars: multiply by 2.0057 (US consumer prices).

### 5. Payments for injury claims

Charges for injury claims, lawyers' share included. Low is the amount paid by then. Many paid claims had mild or no disease.

| | Formula | Gives | Stored, USD of 2004 |
|---|---|---|---|
| low | `paid_by_2004` | 13,900,000,000 | 13,900,000,000 |
| central | `charges` | 21,100,000,000 | 21,100,000,000 |
| high | `charges` | 21,100,000,000 | 21,100,000,000 |

To 2025 US dollars: multiply by 1.7045 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `charges` | 21,100,000,000 | USD of 2004 | [Wyeth, 2004 annual results](https://last10k.com/sec-filings/wye/0000005187-05-000033.htm) “Total charges recorded to date amount to $21,100.0 million” All charges for the diet drug cases, 1999 to 2004. They include Wyeth's own legal fees. |
| `paid_by_2004` | 13,900,000,000 | USD of 2004 | [Wyeth, 2004 annual results](https://last10k.com/sec-filings/wye/0000005187-05-000033.htm) “approximately $13,900.0 million has been paid as of December 31, 2004” |
| `users` | 6,000,000 | people | [American Home Products, Form 10-K 1997](https://www.sec.gov/Archives/edgar/data/5187/0000005187-98-000005.txt) “approximately six million people used these medications” |
| `tested_share` | 0.1 | share of users | **Our judgement.** High case: 600,000 of 6 million users. The health authorities advised every user to see a doctor; no count of the tests they had was found. |
| `operation_rate_high` | 0.0044 | share of users | [Dahl and co-authors 2008](https://ncbi.nlm.nih.gov/pmc/articles/PMC2585088/) “25 (0.44%) with clear evidence of fenfluramine-related etiology” Patients of one clinic, 5,743 people followed for up to 6.5 years. High case, for all 6 million users. |
| `withdrawal` | 180,000,000 | USD of 1997 | [American Home Products, Form 10-K 1997](https://www.sec.gov/Archives/edgar/data/5187/0000005187-98-000005.txt) “special charges aggregating $180,000,000” Before tax. Returns, notices, handling fees and stock written off. Legal cost is not in it. |
| `eps_q3` | 0.02 | USD a share | [American Home Products, press release on the recall of Pondimin and Redux, 1997](https://www.sec.gov/Archives/edgar/data/5187/0000005187-97-000010.txt) “approximately 2 cents in both the third and fourth quarters 1997 and 10 cents for 1998” Lost sales of the two drugs, third quarter of 1997. |
| `eps_q4` | 0.02 | USD a share | [American Home Products, press release on the recall of Pondimin and Redux, 1997](https://www.sec.gov/Archives/edgar/data/5187/0000005187-97-000010.txt) Fourth quarter of 1997. |
| `eps_1998` | 0.1 | USD a share | [American Home Products, press release on the recall of Pondimin and Redux, 1997](https://www.sec.gov/Archives/edgar/data/5187/0000005187-97-000010.txt) Year 1998. |
| `shares` | 650,000,000 | shares | [American Home Products, Form 10-K 1997](https://www.sec.gov/Archives/edgar/data/5187/0000005187-98-000005.txt) “$117,000,000 after-tax or $0.18 per share” Follows from the amount and the figure a share. |
| `tax_rate` | 0.35 | share of profit | **Our judgement.** The US federal rate. The company gives the loss after tax; the formula goes back to the profit before tax. |
| `valve_rate` | 0.0035 | share of users | [Jick and co-authors 1998](https://www.nejm.org/doi/full/10.1056/NEJM199809103391102) “35.0 (16.4-76.2) per 10,000 subjects” Newly found valve disorders within five years after four months of use or more. Read in the summary of the New Zealand medicines agency: https://www.medsafe.govt.nz/profs/PUarticles/diet.htm |
| `valve_rate_short` | 0.00071 | share of users | [Jick and co-authors 1998](https://www.nejm.org/doi/full/10.1056/NEJM199809103391102) “7.1 (95% CI 3.6-17.8) per 10,000 subjects” The same after less than four months of use. |
| `surgery_share` | 0.238938 | share of valve cases | [US Centers for Disease Control and Prevention, November 1997](https://www.cdc.gov/mmwr/preview/mmwrhtml/00049815.htm) “A total of 27 (24%) case-patients required cardiac valve-replacement surgery” Of the 113 cases reported to the health authorities. |
| `operations` | 5,018 | valve operations | `users * valve_rate * surgery_share` About 5,000. |
| `cost_repair` | 30,720 | USD of 2008 each | [US hospital sample 2005 to 2008, Annals of Thoracic Surgery](https://www.annalsthoracicsurgery.org/article/S0003-4975(12)01308-2/abstract) “mitral valve repair was $30,720” Hospital cost. |
| `cost_replacement` | 45,485 | USD of 2008 each | [US hospital sample 2005 to 2008, Annals of Thoracic Surgery](https://www.annalsthoracicsurgery.org/article/S0003-4975(12)01308-2/abstract) “mitral replacement was higher at $45,485” Hospital cost. |
| `doctors_factor` | 1.25 | times | **Our judgement.** Allowance. The surgeons' own fees and later check-ups come on top of the hospital cost. A quarter is a common order of magnitude for the fees. |
| `cost_operation` | 41,784 | USD of 2004 each | `mean(cost_repair, cost_replacement) * cpi(2008, 2004) * doctors_factor` About $42,000. |
| `tests_programme` | 204,684 | people | [US District Court, Eastern District of Pennsylvania, opinion of 2008](https://www.govinfo.gov/content/pkg/USCOURTS-paed-2_99-cv-20593/pdf/USCOURTS-paed-2_99-cv-20593-20.pdf) “204,684 Class Members received free echocardiograms and interpretive office visits” Tests paid by the settlement fund. |
| `tests_claimants` | 93,643 | people | [US District Court, Eastern District of Pennsylvania, filing of 2023](https://www.dietdrugsettlementprogram.com/Docs/JointMotion.pdf) “93,643 applied for Matrix benefits” A claim for serious illness needed a heart test. Some of these people may have had it in the programme. |
| `cost_test` | 800 | USD of 2000 each | [US District Court, Eastern District of Pennsylvania, August 2000](https://biotech.law.lsu.edu/cases/drugs/brown_v_ahpc.htm) “will average approximately $800 per class member” The fund's cost of a heart ultrasound with a doctor's visit. |

Standard values from `data/cost_model.toml`: `legal_injury_central` = 0.25, `legal_injury_high` = 0.33, `legal_injury_low` = 0.1, `range_estimate_high` = 1.7, `range_estimate_low` = 0.6, `range_reported_high` = 1.25, `range_reported_low` = 0.8.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Lawyers and courts | The quarter is taken of all $21.1B of charges, not of the $13.9B paid by the end of 2004. | No reason on record. | The amount paid by the end of 2004. | −$3.11B |
| Lost profit on the two drugs | Only the profit the company expected to lose in 1997 and 1998 counts. | Later years would have been more sales of a harmful drug. | A longer period. | not worked out |
| the whole record | No lung hypertension care and no lost work of patients is counted. | No reliable count of cases was found. | A row without an amount. | not worked out |
| Valve operations and heart tests | About 5,000 operations, built from a rate of valve disorders and a share that needed surgery. | No count of operations exists. All users are treated as having taken the drugs for four months or more, which many did not; against that, doctors in the study did not look for the disorder in every patient. | The rate of the one clinic that was followed for 6.5 years, for all users. | +$1.52B |
| Valve operations and heart tests | Only the tests of the settlement fund and of claimants count. | These are the only counts found. | One user in ten. | +$452M |
| Lawyers and courts | Charges booked from 1999 to 2004 are used as dollars of 2004. | The company booked them before it paid; the payments ran on for years after 2004. | Bring each charge to one year. | not worked out |

## Lives and injuries

Deaths: not known (low / central / high). No reliable count found; deaths were mostly from primary pulmonary hypertension.

Serious injuries: 1020 / 5020 / 26400 (low / central / high). Heart valve operations. 6 million users times the rate of newly found valve disorder (Jick 1998: 7.1 in 10,000 after less than four months of use, 35 after more), of whom 24 percent needed surgery (CDC 1997). High is 0.44 percent of all users (Dahl 2008).

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The $21.1B is the largest single-product drug liability but mixes real harm, unsupported claims and legal cost. It is shown beside the loss. Whether the loss passes $10B depends on legal cost, taken as a quarter of the payments.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Wyeth, 2004 annual results](https://last10k.com/sec-filings/wye/0000005187-05-000033.htm) | settlement_compensation | USD 21,100,000,000 (2004) | Cumulative litigation charges, 1999-2004: national settlement, opt-outs, lung hypertension claims and Wyeth's own legal fees. A transfer except for the legal and screening cost. Contemporary investigations found many echocardiogram claims were not medically supported. |
| [American Home Products, Form 10-K 1997](https://www.sec.gov/Archives/edgar/data/5187/0000005187-98-000005.txt) | response_cleanup | USD 180,000,000 (1997) | Withdrawal of the two drugs: returned and destroyed stock and related costs. |
