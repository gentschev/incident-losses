# Asbestos disease, United States

`asbestos-us-1960` · product_health · started 1960 · confidence medium

Makers of asbestos products concealed known dangers; exposure from the 1940s to 1970s led to lung disease, mesothelioma and the longest mass litigation in US history.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $96.6B | $146B | $207B |
| Loss to society | $96.6B | $146B | $207B |
| Loss to those harmed, lives and injuries priced | $171B | $728B | $6.77T |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Lawyers on both sides: legal_admin | 79,825.8 | 86,090.1 | 107,746.9 | 1 | adjusted |
| 2 | Care of cancer patients: health_care | 3,776.5 | 18,435.1 | 31,321.8 | 1 | calculated |
| 3 | Work lost before death: output_loss | 508.3 | 5,530.5 | 11,061.1 | 1 | assumed |
| 4 | Removal of damaged asbestos: response_cleanup | 12,439.8 | 35,660.8 | 56,393.8 | 1 | calculated |
| 5 | Removal of asbestos in good condition: induced_response (beside the loss, not added) | 26,538.2 | 47,271.2 | 70,492.2 | 1 | calculated |
| 6 | Payments to claimants: death_injury_compensation (beside the loss, not added) | 61,569.6 | 100,945.6 | 100,945.6 | 0 | adjusted |

### 1. Lawyers on both sides

What both sides spent on lawyers, experts and administration to the end of 2002: $26.1 billion by defendants and insurers and $22.0 billion by claimants. RAND 2005 gives each year from 1983 and one sum for the time before; we bring each year to dollars of 2002. The sum for the time before 1983 is priced as 1980. Low follows Milliman, whose independent estimate of all spending was $50 billion where RAND has $54 billion. High is the standard range for booked costs (1.25 times). Costs after 2002 are not in the record.

| | Formula | Gives | Stored, USD of 2002 |
|---|---|---|---|
| low | `(defence + claimants_lawyers) * milliman_to_2000 / rand_to_2000` | 44,573,292,185 | 44,600,000,000 |
| central | `defence + claimants_lawyers` | 48,139,155,560 | 48,100,000,000 |
| high | `(defence + claimants_lawyers) * range_reported_high` | 60,173,944,450 | 60,200,000,000 |

To 2025 US dollars: multiply by 1.7898 (US consumer prices).

### 2. Care of cancer patients

Asbestos cancers of 1980 to 2002 times the care of each. Central 206,000 cases, from 8,200 deaths a year rising to 9,700 in 2000 (Nicholson 1982), at $50,000: a Canadian study found C$54,393 for mesothelioma and C$42,974 for lung cancer (Tompa 2017), about $37,000 in dollars of 2002, and we raise it by a third for US prices. Low 57,000 cases (Walker 1983) at the Canadian cost. High is the standard range for estimates (1.7 times). Care of asbestosis is not in it.

| | Formula | Gives | Stored, USD of 2002 |
|---|---|---|---|
| low | `(cases_mesothelioma + cases_lung) * years_central / years_walker * care_case_low` | 2,105,248,006 | 2,110,000,000 |
| central | `mean(deaths_1982, deaths_2000) * years_central * care_case` | 10,292,500,000 | 10,300,000,000 |
| high | `mean(deaths_1982, deaths_2000) * years_central * care_case * range_estimate_high` | 17,497,250,000 | 17,500,000,000 |

To 2025 US dollars: multiply by 1.7898 (US consumer prices).

### 3. Work lost before death

Work lost by patients between diagnosis and death: $15,000 for each of 206,000 cancers, our assumption. Low $5,000 for 57,000 cases (Walker 1983), high $30,000. Most patients were near or past retirement. Earnings lost through death are left out.

| | Formula | Gives | Stored, USD of 2002 |
|---|---|---|---|
| low | `(cases_mesothelioma + cases_lung) * years_central / years_walker * work_case_low` | 283,666,667 | 284,000,000 |
| central | `mean(deaths_1982, deaths_2000) * years_central * work_case` | 3,087,750,000 | 3,090,000,000 |
| high | `mean(deaths_1982, deaths_2000) * years_central * work_case_high` | 6,175,500,000 | 6,180,000,000 |

To 2025 US dollars: multiply by 1.7898 (US consumer prices).

### 4. Removal of damaged asbestos

Removal of asbestos that was already damaged. US firms billed $36.3B for asbestos removal in 1987-2002, $46B in 2002 dollars (Environmental Business International; 1987 from Jennings Group). 43 percent of buildings with friable asbestos had significantly damaged material and 68 percent any damage (EPA 1988: 317,000 and 501,000 of 733,000). Low 15 percent is assumed. This assumes spending followed the number of buildings.

| | Formula | Gives | Stored, USD of 2002 |
|---|---|---|---|
| low | `removal_2002_dollars * share_low` | 6,950,327,198 | 6,950,327,198 |
| central | `removal_2002_dollars * buildings_significant / buildings_friable` | 20,038,687,784 | 19,924,271,302 |
| high | `removal_2002_dollars * buildings_damaged / buildings_friable` | 31,669,976,592 | 31,508,149,966 |

To 2025 US dollars: multiply by 1.7898 (US consumer prices).

### 5. Removal of asbestos in good condition

The rest of the removal spending: material in good condition that could have stayed in place.

| | Formula | Gives | Stored, USD of 2002 |
|---|---|---|---|
| low | `removal_2002_dollars * (1 - buildings_damaged / buildings_friable)` | 14,665,538,063 | 14,827,364,690 |
| central | `removal_2002_dollars * (1 - buildings_significant / buildings_friable)` | 26,296,826,871 | 26,411,243,354 |
| high | `removal_2002_dollars * (1 - share_low)` | 39,385,187,457 | 39,385,187,458 |

To 2025 US dollars: multiply by 1.7898 (US consumer prices).

### 6. Payments to claimants

Paid to about 730,000 claimants through 2002: $56.4 billion in dollars of 2002, of which $34.4 billion reached them after $22.0 billion of lawyers and expenses (RAND 2005, each year brought to dollars of 2002). Low is the net amount.

| | Formula | Gives | Stored, USD of 2002 |
|---|---|---|---|
| low | `net_to_claimants` | 34,396,158,465 | 34,400,000,000 |
| central | `net_to_claimants + claimants_lawyers` | 56,389,362,343 | 56,400,000,000 |
| high | `net_to_claimants + claimants_lawyers` | 56,389,362,343 | 56,400,000,000 |

To 2025 US dollars: multiply by 1.7898 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `deaths_1982` | 8,200 | cancer deaths a year | [Nicholson, Perkel and Selikoff 1982](https://pubmed.ncbi.nlm.nih.gov/7171087/) “approximately 8,200 asbestos-related cancer deaths are now occurring annually” |
| `deaths_2000` | 9,700 | cancer deaths a year | [Nicholson, Perkel and Selikoff 1982](https://pubmed.ncbi.nlm.nih.gov/7171087/) “This will rise to about 9,700 annually by the year 2000” |
| `years_central` | 23 | years | **Our judgement.** 1980 to 2002. The forecasts start about 1980; the record ends in 2002, like the RAND study. |
| `cases_mesothelioma` | 19,000 | cases, 1980 to 2009 | [Walker and co-authors 1983](https://pubmed.ncbi.nlm.nih.gov/6854431) “Approximately 19,000 cases of mesothelioma and 55,000 cases of lung cancer” Men exposed at work. |
| `cases_lung` | 55,000 | cases, 1980 to 2009 | [Walker and co-authors 1983](https://pubmed.ncbi.nlm.nih.gov/6854431) |
| `years_walker` | 30 | years | [Walker and co-authors 1983](https://pubmed.ncbi.nlm.nih.gov/6854431) 1980 to 2009. |
| `care_case` | 50,000 | USD of 2002 a case | **Our judgement.** The Canadian cost (care_case_low, about $37,000), raised by about a third for US prices. The size of the rise is ours. |
| `work_case` | 15,000 | USD of 2002 a case | **Our judgement.** Assumed: some months of pay for the minority who still worked. Most patients were near or past retirement. |
| `work_case_high` | 30,000 | USD of 2002 a case | **Our judgement.** Assumed: twice the central amount. |
| `removal_2002_dollars` | 46,335,514,655 | USD of 2002 | our series, data/workings/series_asbestos-us-1960.csv (no link kept) What US firms billed for removing asbestos from buildings, 1987 to 2002: $36.29B in dollars of each year. Environmental Business International for 1988 to 2002, Jennings Group for 1987. |
| `share_low` | 0.15 | share of the removal | **Our judgement.** Low case, assumed. |
| `buildings_significant` | 317,000 | buildings | [US Environmental Protection Agency 1988](https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=20013U3W.TXT) “317,000) have at least some significantly damaged ACM” Also in the Health Effects Institute review of 1991, table 4-7: https://www.healtheffects.org/system/files/SR_1991_Ch1-5_0.pdf |
| `buildings_damaged` | 501,000 | buildings | [US Environmental Protection Agency 1988](https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=20013U3W.TXT) “an estimated 14 percent (501,000) contain damaged ACM” |
| `buildings_friable` | 733,000 | buildings | [EPA 1988, as reported by the Los Angeles Times](https://www.latimes.com/archives/la-xpm-1988-03-01-mn-346-story.html) “the EPA estimated that 733,000 public and commercial buildings” Buildings with asbestos that crumbles easily. |
| `defence` | 26,145,951,682 | USD of 2002 | [RAND Institute for Civil Justice 2005 (MG-162)](https://www.rand.org/content/dam/rand/pubs/monographs/2005/RAND_MG162.pdf) Yearly amounts of RAND, table 5.1a, brought to dollars of 2002 in data/workings/series_asbestos-us-1960-lawsuits.csv. $21.5 billion in dollars of each year. |
| `claimants_lawyers` | 21,993,203,878 | USD of 2002 | [RAND Institute for Civil Justice 2005 (MG-162)](https://www.rand.org/content/dam/rand/pubs/monographs/2005/RAND_MG162.pdf) Yearly amounts of RAND, table 5.1a, brought to dollars of 2002 in data/workings/series_asbestos-us-1960-lawsuits.csv. $19.1 billion in dollars of each year. Lawyers and expenses of the claimants. |
| `net_to_claimants` | 34,396,158,465 | USD of 2002 | [RAND Institute for Civil Justice 2005 (MG-162)](https://www.rand.org/content/dam/rand/pubs/monographs/2005/RAND_MG162.pdf) Yearly amounts of RAND, table 5.1a, brought to dollars of 2002 in data/workings/series_asbestos-us-1960-lawsuits.csv. $29.8 billion in dollars of each year. |
| `milliman_to_2000` | 50,000,000,000 | USD, nominal | [RAND Institute for Civil Justice 2005 (MG-162)](https://www.rand.org/content/dam/rand/pubs/monographs/2005/RAND_MG162.pdf) “Milliman estimated that about $50 billion was spent on asbestos claims through 2000” A second, independent estimate of all spending on the lawsuits. |
| `rand_to_2000` | 54,000,000,000 | USD, nominal | [RAND Institute for Civil Justice 2005 (MG-162)](https://www.rand.org/content/dam/rand/pubs/monographs/2005/RAND_MG162.pdf) “total spending on asbestos claims through 2000 implies that the total spending was about $54 billion” The same total from the figures of RAND. |
| `care_canada_mesothelioma` | 54,393 | CAD of 2011 a case | [Tompa and co-authors 2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC5740539/) Direct health care. |
| `care_canada_lung` | 42,974 | CAD of 2011 a case | [Tompa and co-authors 2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC5740539/) Direct health care. |
| `care_case_low` | 37,108 | USD of 2002 a case | `(cases_mesothelioma * care_canada_mesothelioma + cases_lung * care_canada_lung) / (cases_mesothelioma + cases_lung) / fx("CAD", 2011) * cpi(2011, 2002)` The Canadian costs as they are, weighted by the cases of Walker 1983. |
| `work_case_low` | 5,000 | USD of 2002 a case | **Our judgement.** Assumed. Fits patients who had mostly stopped working when they fell ill. |

Standard values from `data/cost_model.toml`: `range_estimate_high` = 1.7, `range_reported_high` = 1.25.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Removal of damaged asbestos | Removal is split. Damaged material is loss, material in good condition is a reaction. | Damaged asbestos is the harmful product itself. Material in good condition could have stayed in place. | No removal in the loss. *Disputed:* A reviewer would treat this and the cleaning of PFAS from drinking water by one rule. | −$35.9B |
| Removal of damaged asbestos | Buildings with significantly damaged material, 43 percent, give the split. | The basis assumes that spending followed the number of buildings. | Buildings with any damage, 68 percent. | +$20.8B |
| Care of cancer patients | $50,000 of care for each cancer. | From a Canadian study, raised for US prices. | The Canadian cost as it is. | −$4.75B |
| Care of cancer patients | Deaths forecast in 1982 by Nicholson stand for the number of cases, and Walker 1983 is the low. Asbestosis is left out. | No reason on record. | The forecast of Walker 1983. | −$17.3B |
| the whole record | The record ends in 2002. | The RAND study of the court cases ends there. | Add later years. Spending on cases and care went on. | not worked out |
| Payments to claimants | Payments to claimants are not in the loss. | Payments for illness and death never count. | Count what reached the claimants. | not worked out |
| Lawyers on both sides | The yearly amounts of RAND are brought to dollars of 2002. The sum for the 1960s to 1982 is priced as 1980. | Most of that sum was paid shortly before 1982. The choice moves the total by less than 1 percent. | The totals in dollars of each year, as RAND prints them. | −$14.6B |
| Lawyers on both sides | High takes the narrower standard range of booked costs. | The two sets of claim values in the RAND study differ by less than 1 percent and Milliman is 7 percent lower. | The range for estimates. | not worked out |

## Lives and injuries

Deaths: 57000 / 206000 / 851000 (low / central / high). 1980-2002. Central: 8,200 asbestos cancer deaths a year in 1982 rising to 9,700 in 2000 (Nicholson, Perkel and Selikoff 1982). Low: Walker 1983, 74,000 cancers in men in 1980-2009, scaled to 23 years. High: about 37,000 deaths a year in high-income North America (Global Burden of Disease).

Serious injuries: not known / 65000 / not known (low / central / high). Living men with asbestosis that a doctor could diagnose, about 1980 (Walker 1983). The 730,000 claimants are not counted: many had no impairment.

Priced at 18 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Through 2002 only. More than half of the money in the courts went to lawyers and administration. Removal of asbestos from buildings is split: damaged material, about $20B in 2002 dollars, is part of the loss, and material in good condition is shown as a reaction. Without any removal the loss would still be about $110B in 2025 dollars. Deaths rest on forecasts from 1982 and 1983. Years per death from the Global Burden of Disease for North America (19.5 in 1990, 16.6 in 2023).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [RAND Institute for Civil Justice](https://www.rand.org/content/dam/rand/pubs/monographs/2005/RAND_MG162.sum.pdf) | settlement_compensation | USD 70,000,000,000 (2002) | Nominal US litigation spending from the 1960s to 2002: $21B defence cost, $19B claimants' legal cost, $30B net to claimants. Excludes harm that was never compensated, property clean-up and later claims. |
| [Environmental Business International, report 325](https://ebionline.org/wp-content/uploads/woocommerce_uploads/2016/07/EBIReport325.Remediation.Q4.2020-bzqw2l.pdf) | mitigation_post | USD 3,830,000,000 (1990) | Revenue of asbestos removal firms in 1990; yearly series 1988 to 2006, $34.4B for 1988-2002. |
| [US Environmental Protection Agency, report to Congress](https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=2000WNBN.TXT) | predicted_loss | USD 51,000,000,000 (1988) | Forecast cost of dealing with friable asbestos in public and commercial buildings over 30 years, discounted. |
