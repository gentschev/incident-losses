# Radium dial painters

`radium-dial-painters-1917` · product_health · started 1917 · confidence medium

Women who painted watch dials with radium were told it was safe to point brushes with their lips; many died of bone disease, and the sites needed clean-up seventy years later.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $588M | $687M | $858M |
| Loss to society | $588M | $687M | $858M |
| Loss to those harmed, lives and injuries priced | $588M | $687M | $858M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Clean-up of the sites: response_cleanup | 586.1 | 682.1 | 851.9 | 1 | calculated |
| 2 | Lawyers and courts: legal_admin | 1.9 | 4.7 | 6.2 | 1 | calculated |
| 3 | Payments to the workers: death_injury_compensation (beside the loss, not added) | 7.5 | 18.8 | 46.9 | 0 | assumed |

### 1. Clean-up of the sites

Clean-up of soil and houses near the old factories: $218M in New Jersey from 1991 to 2004 (Star-Ledger 2009), $90M spent and $90M planned in Ottawa, Illinois (Shaw Local 2023). Each part is brought to dollars of 2010 from the middle of its years. Low leaves out the planned part. High is the standard range for booked costs (1.25 times).

| | Formula | Gives | Stored, USD of 2010 |
|---|---|---|---|
| low | `new_jersey * cpi(1998, 2010) + illinois_spent_1 * cpi(1996, 2010) + illinois_spent_2` | 397,227,664 | 397,000,000 |
| central | `new_jersey * cpi(1998, 2010) + illinois_spent_1 * cpi(1996, 2010) + illinois_spent_2 + illinois_planned * cpi(2023, 2010)` | 461,634,986 | 462,000,000 |
| high | `(new_jersey * cpi(1998, 2010) + illinois_spent_1 * cpi(1996, 2010) + illinois_spent_2 + illinois_planned * cpi(2023, 2010)) * range_reported_high` | 577,043,733 | 577,000,000 |

To 2025 US dollars: multiply by 1.4764 (US consumer prices).

### 2. Lawyers and courts

A quarter (10 to 33 percent) of the payments to workers.

| | Formula | Gives | Stored, USD of 1928 |
|---|---|---|---|
| low | `payment_each * workers * legal_injury_low` | 100,000 | 100,000 |
| central | `payment_each * workers * legal_injury_central` | 250,000 | 250,000 |
| high | `payment_each * workers * legal_injury_high` | 330,000 | 330,000 |

To 2025 US dollars: multiply by 18.7634 (US consumer prices).

### 3. Payments to the workers

The five women of the New Jersey settlement of 1928 got $10,000 each. Scaled to about 100 severe cases, our estimate. Their pensions came on top and are not in it. Low and high are the standard range for our own assumptions (0.4 and 2.5 times).

| | Formula | Gives | Stored, USD of 1928 |
|---|---|---|---|
| low | `(payment_each * workers) * range_allowance_low` | 400,000 | 400,000 |
| central | `payment_each * workers` | 1,000,000 | 1,000,000 |
| high | `(payment_each * workers) * range_allowance_high` | 2,500,000 | 2,500,000 |

To 2025 US dollars: multiply by 18.7634 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `new_jersey` | 218,000,000 | USD, nominal | [Star-Ledger 2009](https://www.nj.com/news/local/2009/05/epa_wraps_up_long_cleanup_of_u.html) “The cleanup cost about $218 million, and lasted from 1991 to 2004.” Priced as 1998, the middle of 1991 to 2004. |
| `illinois_spent_1` | 40,000,000 | USD, nominal | [Shaw Local 2023](https://www.shawlocal.com/illinois-valley/2023/10/06/epa-to-chart-reaction-to-90-million-ottawa-superfund-clean-up/) “removed 35,000 tons of contaminated soil at a cost of $40 million” First clean-up of homes in Ottawa, Illinois, from the early 1990s. Priced as 1996, our choice. |
| `illinois_spent_2` | 50,000,000 | USD, nominal | [Shaw Local 2023](https://www.shawlocal.com/illinois-valley/2023/10/06/epa-to-chart-reaction-to-90-million-ottawa-superfund-clean-up/) “took out 30,000 tons from other areas at an additional cost of $50 million” Later clean-up of other places in Ottawa. The article gives no years; priced as 2010, the middle of the time from 1997 to 2023. |
| `illinois_planned` | 90,000,000 | USD, nominal | [Shaw Local 2023](https://www.shawlocal.com/illinois-valley/2023/10/06/epa-to-chart-reaction-to-90-million-ottawa-superfund-clean-up/) “It will cost in the neighborhood of $90 million.” Planned for the last site, 2024 to 2028. Priced as 2023, the year of the estimate. |
| `payment_each` | 10,000 | USD of 1928 a person | New Jersey settlement of 1928; source not kept (no link kept) Pensions came on top. |
| `workers` | 100 | severe cases | **Our judgement.** Our estimate. No count was found. |

Standard values from `data/cost_model.toml`: `legal_injury_central` = 0.25, `legal_injury_high` = 0.33, `legal_injury_low` = 0.1, `range_allowance_high` = 2.5, `range_allowance_low` = 0.4, `range_reported_high` = 1.25.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Clean-up of the sites | Each part is priced in the middle of its years. | The yearly amounts were not found. | The four sums added as printed, as dollars of 2010. | −$94.5M |
| Payments to the workers | About 100 severe cases. | No count was found; about 4,000 women painted dials. |  |  |

## Lives and injuries

Deaths: not known (low / central / high). An estimated 4,000 dial painters nationwide (LA Times); no death total opened.

Serious injuries: not known (low / central / high). No count compiled.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Clean-up cost roughly a hundred times what victims were paid.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Star-Ledger, Essex County Superfund clean-up](https://www.nj.com/news/local/2009/05/epa_wraps_up_long_cleanup_of_u.html) | response_cleanup | USD 218,000,000 (2004) | Soil removal around hundreds of homes, 1991-2004. Excludes the workers' harm. |
| [Shaw Local, Ottawa Illinois clean-up](https://www.shawlocal.com/illinois-valley/2023/10/06/epa-to-chart-reaction-to-90-million-ottawa-superfund-clean-up/) | response_cleanup | USD 180,000,000 (2023) | $40M + $50M spent and about $90M planned for the last site. |
