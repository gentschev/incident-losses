# Dalkon Shield contraceptive device

`dalkon-shield-1971` · product_health · started 1971-01 · confidence medium

A contraceptive device with a wicking tail string caused pelvic infection, infertility, septic miscarriage and some deaths.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $1.81B | $4.09B | $7.19B |
| Loss to society | $1.81B | $4.09B | $7.19B |
| Loss to those harmed, lives and injuries priced | $5.19B | $24.2B | $149B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Hospital and later care: health_care | 473.1 | 1,182.7 | 2,833.6 | 1 | calculated |
| 2 | Lost work: output_loss | 225.9 | 564.3 | 1,350.3 | 1 | adjusted |
| 3 | Lawyers and courts: legal_admin | 1,108.8 | 2,340.8 | 3,006.1 | 1 | calculated |
| 4 | Payments to injured women: death_injury_compensation (beside the loss, not added) | 8,328.4 | 8,328.4 | 10,398.1 | 0 | calculated |

### 1. Hospital and later care

50,000 women treated in hospital for pelvic infection, septic miscarriage or removal at $7,200 a stay (1990 average, Althaus 1992), $0.36B, plus a third for outpatient care and later ectopic pregnancy and infertility. The number of women is our estimate; the maker put the injured at 4 percent of US wearers, nearly 90,000. Low takes 20,000 women. High takes the 95,600 claims that did not choose the simple $725 payment, with twice the later care.

| | Formula | Gives | Stored, USD of 1990 |
|---|---|---|---|
| low | `women_low * cost_stay * (1 + later_care)` | 192,000,000 | 192,000,000 |
| central | `women * cost_stay * (1 + later_care)` | 480,000,000 | 480,000,000 |
| high | `(claims - claims_simple) * cost_stay * (1 + 2 * later_care)` | 1,147,200,000 | 1,150,000,000 |

To 2025 US dollars: multiply by 2.4640 (US consumer prices).

### 2. Lost work

Lost work, at the ratio of indirect to direct cost for pelvic infection in the US in 1990 ($1.5B to $2.7B, Washington and Katz 1991), less the 14 percent of the indirect cost that is for early deaths (Althaus 1992). The same ratio is used on the low, central and high cost of care.

| | Formula | Gives | Stored, USD of 1990 |
|---|---|---|---|
| low | `women_low * cost_stay * (1 + later_care) * work_ratio` | 91,733,333 | 91,700,000 |
| central | `women * cost_stay * (1 + later_care) * work_ratio` | 229,333,333 | 229,000,000 |
| high | `(claims - claims_simple) * cost_stay * (1 + 2 * later_care) * work_ratio` | 548,106,667 | 548,000,000 |

To 2025 US dollars: multiply by 2.4640 (US consumer prices).

### 3. Lawyers and courts

Robins paid $107.3M in defence costs before bankruptcy (Brooklyn Law Review 1993). Plus a quarter (10 to 33 percent) of about $3.4B paid to claimants.

| | Formula | Gives | Stored, USD of 1990 |
|---|---|---|---|
| low | `defence + (paid_before + paid_trust) * legal_injury_low` | 445,130,000 | 450,000,000 |
| central | `defence + (paid_before + paid_trust) * legal_injury_central` | 951,875,000 | 950,000,000 |
| high | `defence + (paid_before + paid_trust) * legal_injury_high` | 1,222,139,000 | 1,220,000,000 |

To 2025 US dollars: multiply by 2.4640 (US consumer prices).

### 4. Payments to injured women

$378.3M before bankruptcy plus about $3B from the claimants' trust, lawyers' share included. Low is this sum, which was paid. High is the standard range for booked costs (1.25 times); the trust says it paid more than $3B.

| | Formula | Gives | Stored, USD of 1990 |
|---|---|---|---|
| low | `paid_before + paid_trust` | 3,378,300,000 | 3,380,000,000 |
| central | `paid_before + paid_trust` | 3,378,300,000 | 3,380,000,000 |
| high | `(paid_before + paid_trust) * range_reported_high` | 4,222,875,000 | 4,220,000,000 |

To 2025 US dollars: multiply by 2.4640 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `women` | 50,000 | women treated in hospital | **Our judgement.** Our estimate. The maker itself said in 1985 that 4 percent of US wearers had been injured, nearly 90,000 women (https://multinationalmonitor.org/hyper/issues/1986/0115/index.html). Not all of them needed a hospital; we take a little over half. |
| `claims` | 195,000 | claims | [Roepke and Schaff 2014](https://doi.org/10.4236/ojog.2014.416140) “99,400 of the 195,000 eligible women chose the simplest options, a quick payoff of $725” |
| `claims_simple` | 99,400 | claims | [Roepke and Schaff 2014](https://doi.org/10.4236/ojog.2014.416140) Another source gives 133,000: https://digitalhistory.law.virginia.edu/records/mss/00-4. |
| `cost_stay` | 7,200 | USD of 1990 a stay | [Althaus 1992](https://doi.org/10.2307/2135545) “The average cost of hospitalization for PID was $7200” |
| `later_care` | 0.333333 | share of the hospital cost | **Our judgement.** Outpatient care and later ectopic pregnancy and infertility. Althaus 1992 puts ectopic pregnancy and infertility at 23 percent of the direct cost of pelvic infection against 77 percent for treating it, a ratio of 0.30; rounded up. |
| `direct_cost` | 2,700,000,000 | USD of 1990 | [Washington and Katz 1991](https://doi.org/10.1001/jama.1991.03470180065039) “estimated to be $2.7 billion, and indirect costs were estimated to be $1.5 billion” Pelvic infection in the US, one year. |
| `indirect_cost` | 1,500,000,000 | USD of 1990 | [Washington and Katz 1991](https://doi.org/10.1001/jama.1991.03470180065039) Lost wages and household work; part of it is for early deaths. |
| `defence` | 107,300,000 | USD | [Brooklyn Law Review 1993](https://brooklynworks.brooklaw.edu/blr/vol59/iss3/10) “$378.3 million in damages and $107.3 million in legal fees” Before the bankruptcy of 1985. Dollars of each year. |
| `paid_before` | 378,300,000 | USD | [Brooklyn Law Review 1993](https://brooklynworks.brooklaw.edu/blr/vol59/iss3/10) “$378.3 million in damages and $107.3 million in legal fees” Dollars of each year. |
| `paid_trust` | 3,000,000,000 | USD | [BrownGreer, administrator of the trust](https://www.browngreer.com/case-studies/dalkon-shield-claimants-trust/) “paying over $3 billion in original and a series of four additional pro rata payments to claimants” Paid until 2000. Dollars of each year, used as dollars of 1990. |
| `women_low` | 20,000 | women treated in hospital | **Our judgement.** Low case. Our assumption: about a quarter of the women whom the maker counted as injured. |
| `early_death_share` | 0.14 | share of the indirect cost | [Althaus 1992](https://doi.org/10.2307/2135545) Lost earnings of women who died. Our rules leave them out. |
| `work_ratio` | 0.477778 | share of the care cost | `indirect_cost / direct_cost * (1 - early_death_share)` Lost work without early deaths. |

Standard values from `data/cost_model.toml`: `legal_injury_central` = 0.25, `legal_injury_high` = 0.33, `legal_injury_low` = 0.1, `range_reported_high` = 1.25.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Hospital and later care | 50,000 women treated in hospital. | Between 20,000 and the 95,600 claims for more than the simple payment, and below the 90,000 that the maker counted as injured. No count of hospital stays exists. | All of those claims. *Disputed:* A reviewer would not read the number of claims as a number of injuries, since many claims were for minor harm. | +$1.08B |
| Hospital and later care | Later care adds a third to the hospital cost. | Close to the ratio in a US study of pelvic infection (Althaus 1992). | No later care. | −$296M |
| Lost work | The ratio of indirect to direct cost of pelvic infection stands for lost work. | No study of lost work among these women was found. The infection is the same. | The full ratio, with early deaths. | +$92.8M |
| Lawyers and courts | A quarter of the payments is added to the documented defence cost. | The defence cost is one side only; the claimants' side is not documented. | The quarter alone. | −$260M |
| Payments to injured women | Payments from the 1970s to 2000 are added without bringing them to one year. | No reason on record. | Deflate each payment. The yearly split was not found. | not worked out |

## Lives and injuries

Deaths: 18 / 18 / not known (low / central / high). At least 18 deaths from septic miscarriage or infection (Roepke and Schaff 2014).

Serious injuries: 20000 / 50000 / 95000 (low / central / high). Women treated in hospital or left infertile, our estimate. High: about 195,000 claims less those settled with the simple $725 payment. The number of claims is not used.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Almost 5 million devices were sold (court).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [In re A.H. Robins, US District Court](https://law.justia.com/cases/federal/district-courts/BR/88/742/1999886/) | settlement_compensation | USD 2,475,000,000 (1988) | Court's estimate of all remaining injury claims and trust expenses. Parties' estimates ran from $0.8B (company) to $7.0B (claimants). A further $530M had been paid before bankruptcy. |
| [BrownGreer, trust administrator](https://www.browngreer.com/case-studies/dalkon-shield-claimants-trust/) | settlement_compensation | USD 3,000,000,000 (2000) | Total paid to claimants by closure in 2000, after pro rata top-ups. |
| [Brooklyn Law Review](https://brooklynworks.brooklaw.edu/blr/vol59/iss3/10) | settlement_compensation | USD 378,300,000 (1985) | Paid before the 1985 bankruptcy; $107.3M of legal fees on top. |
