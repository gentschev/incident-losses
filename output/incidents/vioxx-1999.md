# Vioxx (rofecoxib) heart attacks

`vioxx-1999` · product_health · started 1999-05 · confidence low

Merck's painkiller raised the risk of heart attack; it was sold for five years before withdrawal despite early trial signals.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $9.16B | $11.9B | $17.4B |
| Loss to society | $8.26B | $10.4B | $15.8B |
| Loss to those harmed, lives and injuries priced | $32.2B | $106B | $448B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Care of heart attack patients: health_care | 1,840.8 | 3,306.6 | 5,795.2 | 1 | calculated |
| 2 | Lost work of survivors: output_loss | 88.5 | 427.8 | 1,823.8 | 1 | calculated |
| 3 | Lawyers on both sides: legal_admin | 5,714.0 | 5,714.0 | 7,142.5 | 1 | calculated |
| 4 | Withdrawal of the drug: response_cleanup | 320.4 | 400.5 | 499.4 | 1 | adopted |
| 5 | Lost sales in 2004: business_interruption | 1,193.1 | 2,079.4 | 2,113.5 | 0.25 | calculated |
| 6 | Settlement of injury claims: death_injury_compensation (beside the loss, not added) | 7,530.7 | 7,530.7 | 7,530.7 | 0 | adopted |

### 1. Care of heart attack patients

114,000 extra serious heart cases in the US (the middle of 88,000 to 140,000, Graham 2005), of which 44 percent were fatal. Each of the 64,000 survivors costs about $27,500 more in the first year: Medicare spending in the year after a heart attack, $36,900 in 1998 to 1999 and $43,000 in 2008 (Likosky 2013), less the usual $7,628 a member. Patients who died in hospital, 8.6 percent of cases, cost about $18,900 each (first 30 days). Low takes 88,000 cases and only the first 30 days. High takes 140,000 cases and adds strokes at the ratio found in the APPROVe trial, 0.43 for each heart case, at the same cost. Care after the first year is not counted.

| | Formula | Gives | Stored, USD of 2004 |
|---|---|---|---|
| low | `cases_low * (1 - fatality + died_in_hospital) * care_death` | 1,076,588,942 | 1,080,000,000 |
| central | `survivors * care_survivor + mean(cases_low, cases_high) * died_in_hospital * care_death` | 1,938,232,228 | 1,940,000,000 |
| high | `cases_high * ((1 - fatality) * care_survivor + died_in_hospital * care_death) * (1 + strokes_per_case)` | 3,401,211,079 | 3,400,000,000 |

To 2025 US dollars: multiply by 1.7045 (US consumer prices).

### 2. Lost work of survivors

Work lost by the 64,000 survivors. 24 to 47 percent of the patients were under 65, and 63 percent of people aged 55 to 64 are in the labour force. A short absence costs $7,943 of work, a long one $52,473 (US disability claims of 2007 to 2010, Page 2012). 23 percent of workers do not come back or leave again within a year because of a heart attack (Danish registry study, 2017). Low takes 88,000 cases, the lower share under 65 and only the short absence. High takes 140,000 cases, the higher share and the long absence for all. Earnings lost through death are left out.

| | Formula | Gives | Stored, USD of 2004 |
|---|---|---|---|
| low | `cases_low * (1 - fatality) * under_65_low * mean(men_working, women_working) * loss_short * cpi(2009, 2004)` | 51,859,069 | 51,900,000 |
| central | `survivors * mean(under_65_low, under_65_high) * mean(men_working, women_working) * (loss_short + long_share * loss_long) * cpi(2009, 2004)` | 251,092,872 | 251,000,000 |
| high | `cases_high * (1 - fatality) * under_65_high * mean(men_working, women_working) * loss_long * cpi(2009, 2004)` | 1,067,352,876 | 1,070,000,000 |

To 2025 US dollars: multiply by 1.7045 (US consumer prices).

### 3. Lawyers on both sides

Both sides are documented. Merck's defence: $285M in 2005, $500M, $616M, $305M, $244M, $140M in 2010 and $37M in half of 2011, together $2.13B (Forms 10-K and 10-Q). Claimants' lawyers: 32 percent of the $4.85B settlement, $1.55B (court order 2011). Low is this documented sum. High is the standard range for booked costs (1.25 times), since the cases went on after the middle of 2011.

| | Formula | Gives | Stored, USD of 2007 |
|---|---|---|---|
| low | `defence_2005 + defence_2006 + defence_2007 + defence_2008 + defence_2009 + defence_2010 + defence_2011_half + settlement * claimants_fee` | 3,679,000,000 | 3,680,000,000 |
| central | `defence_2005 + defence_2006 + defence_2007 + defence_2008 + defence_2009 + defence_2010 + defence_2011_half + settlement * claimants_fee` | 3,679,000,000 | 3,680,000,000 |
| high | `(defence_2005 + defence_2006 + defence_2007 + defence_2008 + defence_2009 + defence_2010 + defence_2011_half + settlement * claimants_fee) * range_reported_high` | 4,598,750,000 | 4,600,000,000 |

To 2025 US dollars: multiply by 1.5527 (US consumer prices).

### 4. Withdrawal of the drug

Merck's withdrawal: $93.2M of stock written off and $141.4M of recall costs in 2004 (Form 10-K 2006). Low and high are the standard range for booked costs (0.8 and 1.25 times).

| | Formula | Gives | Stored, USD of 2004 |
|---|---|---|---|
| low | `(stock_written_off + recall_costs) * range_reported_low` | 187,680,000 | 188,000,000 |
| central | `stock_written_off + recall_costs` | 234,600,000 | 235,000,000 |
| high | `(stock_written_off + recall_costs) * range_reported_high` | 293,250,000 | 293,000,000 |

To 2025 US dollars: multiply by 1.7045 (US consumer prices).

### 5. Lost sales in 2004

Sales reversed for returned tablets $491.6M plus $700M to $750M of lost fourth-quarter sales in 2004 (Merck). Making the drug cost little, so nearly all of it was margin. Later years are left out: those would have been more sales of a harmful drug. Rival painkillers were available.

| | Formula | Gives | Stored, USD of 2004 |
|---|---|---|---|
| low | `q4_sales_low` | 700,000,000 | 700,000,000 |
| central | `returns + mean(q4_sales_low, q4_sales_high)` | 1,216,600,000 | 1,220,000,000 |
| high | `returns + q4_sales_high` | 1,241,600,000 | 1,240,000,000 |

To 2025 US dollars: multiply by 1.7045 (US consumer prices).

### 6. Settlement of injury claims

Settlement of US claims for heart attack and stroke, lawyers' share included.

| | Formula | Gives | Stored, USD of 2007 |
|---|---|---|---|
| low | `settlement` | 4,850,000,000 | 4,850,000,000 |
| central | `settlement` | 4,850,000,000 | 4,850,000,000 |
| high | `settlement` | 4,850,000,000 | 4,850,000,000 |

To 2025 US dollars: multiply by 1.5527 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `cases_low` | 88,000 | people | [Graham and co-authors 2005, as reported by CBC](https://www.cbc.ca/news/science/study-linking-vioxx-to-heart-problems-finally-published-1.534735) “An estimated 88,000-140,000 excess cases of serious coronary heart disease” The study: https://pubmed.ncbi.nlm.nih.gov/15705456/. United States only. |
| `cases_high` | 140,000 | people | [Graham and co-authors 2005, as reported by CBC](https://www.cbc.ca/news/science/study-linking-vioxx-to-heart-problems-finally-published-1.534735) |
| `fatality` | 0.44 | share of cases | [Graham and co-authors 2005, as reported by CBC](https://www.cbc.ca/news/science/study-linking-vioxx-to-heart-problems-finally-published-1.534735) “44 per cent” Gives about 64,000 survivors of 114,000 cases. |
| `defence_2005` | 285,000,000 | USD | [Merck, Form 10-K 2005](https://www.sec.gov/Archives/edgar/data/64978/000095012306003031/y18212e10vk.htm) “During 2005, the Company spent $285 million in the aggregate in Vioxx legal defense costs worldwide” Dollars of each year, not brought to one year. All Vioxx cases: injury, shareholders, foreign cases and investigations. |
| `defence_2006` | 500,000,000 | USD | [Merck, Form 10-K 2006](https://www.sec.gov/Archives/edgar/data/64978/000095012307002918/y30486e10vk.htm) |
| `defence_2007` | 616,000,000 | USD | [Merck, Form 10-K 2007](https://www.sec.gov/Archives/edgar/data/64978/000095012308002272/y44547e10vk.htm) |
| `defence_2008` | 305,000,000 | USD | [Merck, Form 10-K 2008](https://www.sec.gov/Archives/edgar/data/64978/000095012309003688/y74217e10vk.htm) |
| `defence_2009` | 244,000,000 | USD | [Merck, Form 10-K 2009](https://www.sec.gov/Archives/edgar/data/310158/000095012310018679/y81622e10vk.htm) “During 2009, Merck spent approximately $244 million in the aggregate in legal defense costs worldwide” |
| `defence_2010` | 140,000,000 | USD | [Merck, Form 10-K 2010](https://www.sec.gov/Archives/edgar/data/310158/000095012311019286/y87773e10vk.htm) |
| `defence_2011_half` | 37,000,000 | USD | [Merck, Form 10-Q, second quarter of 2011](https://www.sec.gov/Archives/edgar/data/310158/000095012311074096/R14.htm) January to June 2011. |
| `settlement` | 4,850,000,000 | USD of 2007 | [Merck, Form 8-K, November 2007](https://www.sec.gov/Archives/edgar/data/64978/000095012307015538/y42609e8vk.htm) “the Company will pay a fixed amount of $4.85 billion into a fund for qualifying claims” |
| `claimants_fee` | 0.32 | share of the settlement | [US District Court, Eastern District of Louisiana, order of August 2011](https://www.laed.uscourts.gov/sites/default/files/Vioxx/Orders/o&r080911.pdf) “32% of the $4.85 billion settlement” |
| `stock_written_off` | 93,200,000 | USD of 2004 | [Merck, Form 10-K 2006](https://www.sec.gov/Archives/edgar/data/64978/000095012307002918/y30486e10vk.htm) “$93.2 million related to write-offs of inventory” |
| `recall_costs` | 141,400,000 | USD of 2004 | [Merck, Form 10-K 2006](https://www.sec.gov/Archives/edgar/data/64978/000095012307002918/y30486e10vk.htm) “$141.4 million related to estimated costs to undertake the withdrawal” |
| `returns` | 491,600,000 | USD of 2004 | [Merck, Form 10-K 2006](https://www.sec.gov/Archives/edgar/data/64978/000095012307002918/y30486e10vk.htm) “$491.6 million related to estimated customer returns of product previously sold” |
| `q4_sales_low` | 700,000,000 | USD of 2004 | [Merck, prospectus of February 2005](https://www.sec.gov/Archives/edgar/data/64978/000095012305001914/y05787e424b5.htm) “approximately $700 million to $750 million in foregone sales” Fourth quarter of 2004. The low of the row equals this figure; the basis does not say so outright. |
| `q4_sales_high` | 750,000,000 | USD of 2004 | [Merck, prospectus of February 2005](https://www.sec.gov/Archives/edgar/data/64978/000095012305001914/y05787e424b5.htm) |
| `year_cost_1998` | 36,933 | USD of 2008 a patient | [Likosky and co-authors 2013](https://pubmed.ncbi.nlm.nih.gov/24061277) “overall expenses per patient increased by 16.5 percent (absolute difference, $6,094)” Medicare spending in the year after a heart attack, 1998 to 1999: $6,094 divided by 16.5 percent, $36,900. After inflation, in dollars of the later year. |
| `year_cost_2008` | 43,027 | USD of 2008 a patient | [Likosky and co-authors 2013](https://pubmed.ncbi.nlm.nih.gov/24061277) The same in 2008: $43,000. |
| `month_cost_1998` | 20,800 | USD of 2008 a patient | [Likosky and co-authors 2013](https://www.medscape.com/viewarticle/811477) “Spending per Medicare patient increased 7.5%, or $1560, in the first 30 days” First 30 days, 1998 to 1999: $20,800. |
| `month_cost_2008` | 22,360 | USD of 2008 a patient | [Likosky and co-authors 2013](https://www.medscape.com/viewarticle/811477) First 30 days, 2008: $22,360. |
| `usual_cost` | 7,628 | USD of 2004 a person | [California Health Care Foundation, national health spending almanac](https://www.chcf.org/wp-content/uploads/2026/12/National-Health-Spending-Almanac-2026.pdf) “$7,628 \| $15,915 \| $16,779” Average Medicare spending for each member in 2004. Taken off, because these patients would have cost this much anyway. |
| `died_in_hospital` | 0.086209 | share of cases | [Graham and co-authors 2005 (Lancet, court copy)](https://storage.courtlistener.com/recap/gov.uscourts.laed.25845/gov.uscourts.laed.25845.35571.2.pdf) 702 of 8,143 cases reached the hospital and died there. |
| `survivors` | 63,840 | people | `mean(cases_low, cases_high) * (1 - fatality)` About 64,000. |
| `care_survivor` | 27,446 | USD of 2004 a person | `mean(year_cost_1998, year_cost_2008) * cpi(2008, 2004) - usual_cost` Extra care in the first year, about $27,500. |
| `care_death` | 18,932 | USD of 2004 a person | `mean(month_cost_1998, month_cost_2008) * cpi(2008, 2004)` Hospital care of those who died there, about $18,900. |
| `heart_drug` | 0.010134 | events a patient-year | [APPROVe trial, Bresalier and co-authors 2005](https://www.uvm.edu/~rsingle/JournalClub/papers/NEJM-20050317-Vioxx_APPROVe-followup.pdf) “Cardiac events 31 (2.4) 1.01 12 (0.9) 0.36” 31 events in 3,059 patient-years on the drug. |
| `heart_placebo` | 0.00360685 | events a patient-year | [APPROVe trial, Bresalier and co-authors 2005](https://www.uvm.edu/~rsingle/JournalClub/papers/NEJM-20050317-Vioxx_APPROVe-followup.pdf) 12 events in 3,327 patient-years without it. |
| `stroke_drug` | 0.00490356 | events a patient-year | [APPROVe trial, Bresalier and co-authors 2005](https://www.uvm.edu/~rsingle/JournalClub/papers/NEJM-20050317-Vioxx_APPROVe-followup.pdf) 15 strokes and similar events in 3,059 patient-years on the drug. |
| `stroke_placebo` | 0.002104 | events a patient-year | [APPROVe trial, Bresalier and co-authors 2005](https://www.uvm.edu/~rsingle/JournalClub/papers/NEJM-20050317-Vioxx_APPROVe-followup.pdf) 7 in 3,327 patient-years without it. |
| `strokes_per_case` | 0.428909 | extra strokes for each extra heart case | `(stroke_drug - stroke_placebo) / (heart_drug - heart_placebo)` 0.43. The trial had few strokes, so the ratio is uncertain. |
| `under_65_low` | 0.24 | share of patients | **Our judgement.** Users of the drug in the study of Graham were 72.1 years old on average, with a spread of 9.9 years. With a normal distribution 24 percent were under 65. |
| `under_65_high` | 0.47 | share of patients | [Page and co-authors 2012, American Heart Association](https://www.sciencedaily.com/releases/2012/11/121105100921.htm) “About 47 percent of all ACS patients” Share of all US patients with acute heart disease who are under 65. |
| `men_working` | 0.689 | share of men aged 55 to 64 | [Economic Policy Institute, older workers](https://www.epi.org/publication/chapter-1-older-workers) “2004 \| 68.9% \| 56.5%” In work or looking for it, 2004. |
| `women_working` | 0.565 | share of women aged 55 to 64 | [Economic Policy Institute, older workers](https://www.epi.org/publication/chapter-1-older-workers) “2004 \| 68.9% \| 56.5%” |
| `loss_short` | 7,943 | USD of 2009 a worker | [Page and co-authors 2012, American Heart Association](https://www.sciencedaily.com/releases/2012/11/121105100921.htm) “productivity loss for short-term disability was $7,943 and $52,473 for long-term disability” 60 days of work lost. Claims of 2007 to 2010, used as dollars of 2009. |
| `loss_long` | 52,473 | USD of 2009 a worker | [Page and co-authors 2012, American Heart Association](https://www.sciencedaily.com/releases/2012/11/121105100921.htm) 397 days of work lost. |
| `returned` | 0.911 | share of workers | [Smedegaard and co-authors 2017, as reported by TCTMD](https://www.tctmd.com/news/vast-majority-return-work-after-mi-it-doesnt-always-stick) “91.1% started working again in the year after discharge” Denmark, 1997 to 2012. |
| `left_again` | 0.242 | share of those who returned | [Smedegaard and co-authors 2017, as reported by TCTMD](https://www.tctmd.com/news/vast-majority-return-work-after-mi-it-doesnt-always-stick) “24.2% vs 8.6%” Within a year. |
| `left_others` | 0.086 | share of all workers | [Smedegaard and co-authors 2017, as reported by TCTMD](https://www.tctmd.com/news/vast-majority-return-work-after-mi-it-doesnt-always-stick) “24.2% vs 8.6%” The same for the whole working population. |
| `long_share` | 0.231116 | share of workers | `1 - returned * (1 - (left_again - left_others))` Workers who did not come back or left again because of the illness, 23 percent. |

Standard values from `data/cost_model.toml`: `range_reported_high` = 1.25, `range_reported_low` = 0.8.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Lost sales in 2004 | All of the lost sales count as margin. | Making the drug cost little. | The standard margin for makers of goods. | −$1.46B |
| Lost sales in 2004 | Only sales lost in 2004 count. | Later years would have been more sales of a harmful drug. | A longer period. | not worked out |
| Lawyers on both sides | All of Merck's defence cost for Vioxx is counted, also for shareholders, foreign cases and investigations. | The company reports one sum for all of them. | A part of it. | not worked out |
| the whole record | Only US cases of illness are counted, though the drug was sold in many countries. | The study covers the United States. | Add other countries. No count was found. | not worked out |
| Care of heart attack patients | Strokes count only in the high case. | The published number of cases covers heart disease only. In the trial strokes rose from 7 to 15, too few to give a firm ratio. | Add strokes at the ratio of the trial. | +$1.41B |
| Care of heart attack patients | One year of care counts. | The study gives spending for one year. | Later years. Lasting heart failure would add to the amount. | not worked out |
| Lost work of survivors | The share of patients under 65 is the middle of two figures, 24 and 47 percent. | The study patients were older than US heart patients in general, partly because their insurer limited the drug to people at risk of stomach bleeding. | The share of all US heart patients. | +$139M |

## Lives and injuries

Deaths: 20000 / 38000 / 62000 (low / central / high). Derived: 88,000-140,000 excess US cases of serious coronary disease x the 44% case-fatality rate Graham gives = 38,700-61,600. Low allows for the drug's effect not reaching significance at standard doses. US only.

Serious injuries: 49000 / 64000 / 78000 (low / central / high). Non-fatal cases: 56% of 88,000-140,000.

Priced at 12 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The death estimate rests on one cohort study. The fall in Merck's share price is not a loss to society and is not recorded.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Merck Form 8-K, settlement agreement](https://www.sec.gov/Archives/edgar/data/64978/000095012307015538/y42609e8vk.htm) | settlement_compensation | USD 4,850,000,000 (2007) | Fixed fund for US heart attack and stroke claims. A transfer. Excludes shareholder and government settlements and defence costs. |
| [Merck, Form 10-K 2006](https://www.sec.gov/Archives/edgar/data/64978/000095012307002918/y30486e10vk.htm) | response_cleanup | USD 726,200,000 (2004) | Effect of the withdrawal on 2004 income before tax: returns $491.6M, stock $93.2M, costs $141.4M. |
| [Merck, Form 10-K 2009](https://www.sec.gov/Archives/edgar/data/310158/000095012310018679/y81622e10vk.htm) | other | USD 244,000,000 (2009) | Legal defence cost of one year. |
