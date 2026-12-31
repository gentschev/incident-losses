# Thalidomide birth defects

`thalidomide-1957` · product_health · started 1957-10 · confidence low

Grünenthal's sedative, sold as safe in pregnancy, caused severe limb and organ malformations.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $2.68B | $6.88B | $21.4B |
| Loss to society | $2.68B | $6.88B | $21.4B |
| Loss to those harmed, lives and injuries priced | $18.2B | $53.9B | $208B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Care and extra living costs: health_care | 1,993.5 | 5,183.2 | 18,163.4 | 1 | calculated |
| 2 | Lost earnings of survivors: output_loss | 679.2 | 1,689.8 | 3,205.7 | 1 | calculated |
| 3 | Lawyers and courts: legal_admin | 2.5 | 7.5 | 24.9 | 1 | calculated |
| 4 | Payments to survivors: death_injury_compensation (beside the loss, not added) | 249.2 | 249.2 | 475.8 | 0 | adopted |

### 1. Care and extra living costs

Extra care and living costs: 4,000 survivors on average over 45 adult years at £13,000 a year. British survivors spent £40,594 a year (Thalidomide Trust 2012), the basis of the high value with 4,500 survivors. German ones, about 60 percent of the total, cost their sickness fund only 1,000 euros a year more than others, and 5 percent had private care costs above 10,000 euros (Heidelberg studies); low uses £5,000. The average between the two is ours.

| | Formula | Gives | Stored, GBP of 2012 |
|---|---|---|---|
| low | `survivors * years * extra_cost_low` | 900,000,000 | 900,000,000 |
| central | `survivors * years * extra_cost` | 2,340,000,000 | 2,340,000,000 |
| high | `survivors_high * years * extra_cost_british` | 8,220,285,000 | 8,200,000,000 |

To 2025 US dollars: divide by 0.633 GBP for a dollar, then multiply by 1.4022 (US consumer prices).

### 2. Lost earnings of survivors

41 percent of survivors were unable to work (Thalidomide Trust 2016). Lost lifetime earnings are £285,658 without interest and £851,806 with interest, in the same report; central takes the middle, for 4,000 survivors. Low takes the German share of 33 percent and the figure without interest. High takes the figure with interest and adds the 22 percent who worked part-time, at half the loss.

| | Formula | Gives | Stored, GBP of 2016 |
|---|---|---|---|
| low | `unable_share_low * earnings_lost_low * survivors` | 374,782,955 | 375,000,000 |
| central | `unable_share * mean(earnings_lost_low, earnings_lost_high) * survivors` | 932,720,341 | 933,000,000 |
| high | `(unable_share + part_time_share * part_time_loss) * earnings_lost_high * survivors` | 1,771,756,667 | 1,770,000,000 |

To 2025 US dollars: divide by 0.7406 GBP for a dollar, then multiply by 1.3414 (US consumer prices).

### 3. Lawyers and courts

3 percent (1 to 10) of the company settlement of DM110M.

| | Formula | Gives | Stored, DEM of 1970 |
|---|---|---|---|
| low | `company_payment * legal_other_low` | 1,100,000 | 1,100,000 |
| central | `company_payment * legal_other_central` | 3,300,000 | 3,300,000 |
| high | `company_payment * legal_other_high` | 11,000,000 | 11,000,000 |

To 2025 US dollars: divide by 3.66 DEM for a dollar, then multiply by 8.2922 (US consumer prices).

### 4. Payments to survivors

Grünenthal's payment of DM110M; high adds DM100M from the German state. Later state pensions of up to 120,000 euros a year were not totalled.

| | Formula | Gives | Stored, DEM of 1970 |
|---|---|---|---|
| low | `company_payment` | 110,000,000 | 110,000,000 |
| central | `company_payment` | 110,000,000 | 110,000,000 |
| high | `company_payment + state_payment` | 210,000,000 | 210,000,000 |

To 2025 US dollars: divide by 3.66 DEM for a dollar, then multiply by 8.2922 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `survivors` | 4,000 | people, on average | **Our judgement.** Average number alive over their adult years, all countries. No reason on record. |
| `survivors_high` | 4,500 | people, on average | **Our judgement.** High case. No reason on record. |
| `survivors_all` | 5,000 | people | **Our judgement.** The central count of severely disabled survivors in the record. |
| `years` | 45 | adult years | **Our judgement.** No reason on record. |
| `extra_cost` | 13,000 | GBP of 2012 a year | **Our judgement.** Ours, between the British and the German findings. The two differ by a factor of about ten. |
| `extra_cost_low` | 5,000 | GBP of 2012 a year | **Our judgement.** Low case. German survivors cost their sickness fund 3,038 euros a year against 2,045 for others (Luengen 2017, https://kups.ub.uni-koeln.de/22262), and 5.4 percent had more than 10,000 euros of private care cost (Samel 2019, https://doi.org/10.1024/1012-5302/a000670). About 2,400 survivors live in Germany. |
| `extra_cost_british` | 40,594 | GBP of 2012 a year | [Thalidomide Trust, health grant report 2012](https://www.thalidomidetrust.org/wp-content/uploads/2016/10/HealthGrant_FinalReport_2012-compressed.pdf) “an average thalidomider spends £40,594 per annum” |
| `unable_share` | 0.41 | share of survivors | [Thalidomide Trust, loss of earnings report 2016](https://thalidomidetrust.org/wp-content/uploads/2016/10/Loss-of-Earnings-Report-FINAL-November-2016.pdf) “I'm unable to work because of my disability or health problems \| 145 \| 41.4%” |
| `unable_share_low` | 0.328 | share of survivors | [Heidelberg study 2013](https://contergan-infoportal.de/dokumente/Stiftung/Transparenz/Heidelberger-Studie-Endbericht/2013-05-15-DE-Endbericht-Heidelberger-Studie.pdf) Fully unable to work, Germany. The basis rounds to 33 percent. |
| `earnings_lost_low` | 285,658 | GBP a person | [Thalidomide Trust, loss of earnings report 2016](https://thalidomidetrust.org/wp-content/uploads/2016/10/Loss-of-Earnings-Report-FINAL-November-2016.pdf) “losses ranging from £285,657.74 (without interest) to £851,806.09 (with interest)” The two figures differ by interest, not by person. Pounds of 2016, the year of the report. |
| `earnings_lost_high` | 851,806 | GBP a person | [Thalidomide Trust, loss of earnings report 2016](https://thalidomidetrust.org/wp-content/uploads/2016/10/Loss-of-Earnings-Report-FINAL-November-2016.pdf) With interest. |
| `company_payment` | 110,000,000 | DEM of 1970 | [Grünenthal](https://www.thalidomide-tragedy.com/faq) “Grünenthal contributed 110 million German marks (100 million plus 10 million in interest)” |
| `state_payment` | 100,000,000 | DEM of 1970 | [Grünenthal](https://www.thalidomide-tragedy.com/faq) Matching payment by the German state. |
| `part_time_share` | 0.22 | share of survivors | [Thalidomide Trust, loss of earnings report 2016](https://thalidomidetrust.org/wp-content/uploads/2016/10/Loss-of-Earnings-Report-FINAL-November-2016.pdf) Working part-time. |
| `part_time_loss` | 0.5 | share of full earnings | **Our judgement.** Assumed: a part-time worker loses half of full pay. |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Care and extra living costs | £13,000 a year for each survivor. | British survivors spent £40,594 a year, and German ones, about 60 percent of all, much less. The average is ours. | The British figure for all. | +$11B |
| Care and extra living costs | An average of 4,000 survivors over 45 adult years. | No reason on record. | 5,000, the central count of severely disabled survivors in the record. | +$1.72B |
| Lost earnings of survivors | The middle of the figure without interest and the figure with interest. | No reason on record. | The figure without interest. | −$841M |
| Lost earnings of survivors | British earnings and the British share of people unable to work stand for all countries. | No reason on record. | The German share of 32.8 percent. | −$338M |
| Payments to survivors | Later state pensions are left out of this memo row. | They were not totalled. | Add them up. They would raise the memo row, not the loss. | not worked out |
| Lost earnings of survivors | The amounts are pounds of 2016. | The report is of November 2016 and adds interest up to then. | Pounds of 2012, like the care costs. | not worked out |

## Lives and injuries

Deaths: 4000 / 5000 / 7000 (low / central / high). About half of roughly 10,000 affected children died at or shortly after birth (Contergan Foundation, via Grünenthal). Miscarriages not counted.

Serious injuries: 4000 / 5000 / 6000 (low / central / high). Survivors with severe disability.

Priced at 60 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Early compensation was a small fraction of lifetime cost. British and German studies of survivors differ by a factor of about ten in yearly care cost, so the total could be anywhere from $3B to over $20B. Deaths were newborns: 69 years of life expectancy in Germany in 1960, about 60 of them in good health.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Grünenthal, settlement and later payments](https://www.thalidomide-tragedy.com/faq) | settlement_compensation | DEM 110,000,000 (1970) | One-off company payment for German victims, matched by DM100M from the state; exhausted in 1997. A further 50M euros in 2009. Pensions of up to 10,017 euros a month (2025) are now paid from the federal budget. |
| [Thalidomide Trust, health grant report](https://www.thalidomidetrust.org/wp-content/uploads/2016/10/HealthGrant_FinalReport_2012-compressed.pdf) | health | GBP 40,594 (2012) | Yearly disability costs of one British survivor. |
