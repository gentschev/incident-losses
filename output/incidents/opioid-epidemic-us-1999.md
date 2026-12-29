# US opioid epidemic, 1999 to 2023

`opioid-epidemic-us-1999` · product_health · started 1999 · confidence low

Aggressive prescribing and marketing of opioid painkillers from the 1990s led to waves of addiction and overdose, later driven by heroin and illegally made fentanyl.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $927B | $1.62T | $2.37T |
| Loss to society | $927B | $1.62T | $2.37T |
| Loss to those harmed, lives and injuries priced | $2.61T | $5.68T | $16.5T |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Extra medical care and addiction treatment: health_care | 576,751.1 | 1,008,223.3 | 1,471,902.4 | 1 | calculated |
| 2 | Lost work of living users and prisoners: output_loss | 267,922.6 | 468,357.8 | 683,754.2 | 1 | calculated |
| 3 | Police, courts, prisons and stolen property: other_loss | 81,691.3 | 142,805.3 | 208,481.0 | 1 | calculated |
| 4 | Lawyers and settlement handling: legal_admin | 586.0 | 1,758.0 | 5,860.0 | 1 | calculated |
| 5 | Settlements with states and local governments: death_injury_compensation (beside the loss, not added) | 57,810.0 | 58,580.0 | 58,580.0 | 0 | adopted |

### 1. Extra medical care and addiction treatment

Yearly studies added up, 1999 to 2023, in 2017 dollars, about $1,233B over all three rows. Studies: Birnbaum 2006 (2001), Birnbaum 2011 (2007), Florence 2016 (2013), Society of Actuaries 2019 (2015 to 2019) and CDC (2017, averaged with the actuaries). Years between studies are interpolated; 2020 to 2023 are held at the 2019 level. From 2015 the studies include heroin, so the cost of heroin addiction that existed in 1996 ($21.9B a year, Mark 2001, less $5.0B of lost earnings from early death) is taken off, $235B in all. This row: extra medical care and addiction treatment, for example $28.9B in 2013 and $60.4B in 2018. Low scales to $705B in all: 44 percent of Altarum's $1T for 2001-2017 (the 2016 share of health care, crime and lost work of the living in its brief) plus the CDC level for later years, less the same deduction. High scales to $1,800B: no deduction and a straight rise to the 2023 level of the Council of Economic Advisers.

| | Formula | Gives | Stored, USD of 2017 |
|---|---|---|---|
| low | `health_net * low_factor` | 439,125,079,231 | 439,125,011,395 |
| central | `health_net` | 767,638,486,133 | 767,638,071,668 |
| high | `health_net * high_factor` | 1,120,672,816,737 | 1,120,672,643,615 |

To 2025 US dollars: multiply by 1.3134 (US consumer prices).

### 2. Lost work of living users and prisoners

Yearly studies added up, 1999 to 2023, in 2017 dollars, about $1,233B over all three rows. Studies: Birnbaum 2006 (2001), Birnbaum 2011 (2007), Florence 2016 (2013), Society of Actuaries 2019 (2015 to 2019) and CDC (2017, averaged with the actuaries). Years between studies are interpolated; 2020 to 2023 are held at the 2019 level. From 2015 the studies include heroin, so the cost of heroin addiction that existed in 1996 ($21.9B a year, Mark 2001, less $5.0B of lost earnings from early death) is taken off, $235B in all. This row: lost work of living users and prisoners. Lost earnings of the dead are taken out of every study: $21.5B of $78.5B in 2013, $72.6B in 2018. For 2001 the study does not split them, so we take out the 2007 share, 44 percent. Low scales to $705B in all: 44 percent of Altarum's $1T for 2001-2017 (the 2016 share of health care, crime and lost work of the living in its brief) plus the CDC level for later years, less the same deduction. High scales to $1,800B: no deduction and a straight rise to the 2023 level of the Council of Economic Advisers.

| | Formula | Gives | Stored, USD of 2017 |
|---|---|---|---|
| low | `work_net * low_factor` | 203,990,167,951 | 203,990,134,276 |
| central | `work_net` | 356,597,040,612 | 356,596,844,296 |
| high | `work_net * high_factor` | 520,594,807,532 | 520,594,721,590 |

To 2025 US dollars: multiply by 1.3134 (US consumer prices).

### 3. Police, courts, prisons and stolen property

Yearly studies added up, 1999 to 2023, in 2017 dollars, about $1,233B over all three rows. Studies: Birnbaum 2006 (2001), Birnbaum 2011 (2007), Florence 2016 (2013), Society of Actuaries 2019 (2015 to 2019) and CDC (2017, averaged with the actuaries). Years between studies are interpolated; 2020 to 2023 are held at the 2019 level. From 2015 the studies include heroin, so the cost of heroin addiction that existed in 1996 ($21.9B a year, Mark 2001, less $5.0B of lost earnings from early death) is taken off, $235B in all. This row: police, courts, prisons and property lost to crime. Child welfare and special schooling, about $9B a year, are left out because much of it is support payments. Low scales to $705B in all: 44 percent of Altarum's $1T for 2001-2017 (the 2016 share of health care, crime and lost work of the living in its brief) plus the CDC level for later years, less the same deduction. High scales to $1,800B: no deduction and a straight rise to the 2023 level of the Council of Economic Advisers.

| | Formula | Gives | Stored, USD of 2017 |
|---|---|---|---|
| low | `justice_net * low_factor` | 62,197,785,141 | 62,197,886,653 |
| central | `justice_net` | 108,728,505,579 | 108,728,641,123 |
| high | `justice_net * high_factor` | 158,732,375,731 | 158,732,634,795 |

To 2025 US dollars: multiply by 1.3134 (US consumer prices).

### 4. Lawyers and settlement handling

3 percent (1 to 10) of $58.6B of settlements with states and local governments, Opioid Settlement Tracker, April 2026.

| | Formula | Gives | Stored, USD of 2025 |
|---|---|---|---|
| low | `legal_other_low * settlements` | 585,800,000 | 586,000,000 |
| central | `legal_other_central * settlements` | 1,757,400,000 | 1,758,000,000 |
| high | `legal_other_high * settlements` | 5,858,000,000 | 5,860,000,000 |

To 2025 US dollars: multiply by 1.0000 (US consumer prices).

### 5. Settlements with states and local governments

Settlements by makers, distributors and pharmacies with states and local governments, reported total $58.58B (Opioid Settlement Tracker, April 2026). Low leaves out one settlement of $774M that was not final. They repay part of the public costs counted above and are not added.

| | Formula | Gives | Stored, USD of 2025 |
|---|---|---|---|
| low | `settlements - settlement_pending` | 57,806,000,000 | 57,810,000,000 |
| central | `settlements` | 58,580,000,000 | 58,580,000,000 |
| high | `settlements` | 58,580,000,000 | 58,580,000,000 |

To 2025 US dollars: multiply by 1.0000 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `health_gross` | 837,963,000,000 | USD of 2017 | Our series, data/workings/series_opioid-epidemic-us-1999.csv (no link kept) Sum of 1999 to 2023 before the deduction for heroin. Studies, steps and links are in the file; the script beside it repeats the sum. |
| `work_gross` | 447,822,000,000 | USD of 2017 | Our series, data/workings/series_opioid-epidemic-us-1999.csv (no link kept) As above. Lost earnings of the dead are taken out of every study. |
| `justice_gross` | 181,866,000,000 | USD of 2017 | Our series, data/workings/series_opioid-epidemic-us-1999.csv (no link kept) As above. |
| `heroin_years` | 9 | years | **Our judgement.** 2015 to 2023. The studies include heroin from 2015. |
| `heroin_health` | 5,000,000,000 | USD of 1996 a year | [Mark and co-authors 2001, Drug and Alcohol Dependence](https://pubmed.ncbi.nlm.nih.gov/11137285/) Medical care of heroin addiction in 1996. Table 1 is also at https://pdba.georgetown.edu/Security/citizensecurity/eeuu/documents/sdarticle.pdf |
| `heroin_work` | 11,513,000,000 | USD of 1996 a year | [Mark and co-authors 2001, Drug and Alcohol Dependence](https://pubmed.ncbi.nlm.nih.gov/11137285/) Lost work, with early death. Table 1 is also at https://pdba.georgetown.edu/Security/citizensecurity/eeuu/documents/sdarticle.pdf |
| `heroin_work_dead` | 5,027,000,000 | USD of 1996 a year | [Mark and co-authors 2001, Drug and Alcohol Dependence](https://pubmed.ncbi.nlm.nih.gov/11137285/) Lost earnings from early death, taken out. Table 1 is also at https://pdba.georgetown.edu/Security/citizensecurity/eeuu/documents/sdarticle.pdf |
| `heroin_crime` | 5,200,000,000 | USD of 1996 a year | [Mark and co-authors 2001, Drug and Alcohol Dependence](https://pubmed.ncbi.nlm.nih.gov/11137285/) Crime. Table 1 is also at https://pdba.georgetown.edu/Security/citizensecurity/eeuu/documents/sdarticle.pdf |
| `health_net` | 767,638,486,133 | USD of 2017 | `health_gross - heroin_years * heroin_health * cpi(1996, 2017)`  |
| `work_net` | 356,597,040,612 | USD of 2017 | `work_gross - heroin_years * (heroin_work - heroin_work_dead) * cpi(1996, 2017)`  |
| `justice_net` | 108,728,505,579 | USD of 2017 | `justice_gross - heroin_years * heroin_crime * cpi(1996, 2017)`  |
| `net_total` | 1,232,964,032,324 | USD of 2017 | `health_net + work_net + justice_net` About $1,233B. |
| `heroin_total` | 234,686,967,676 | USD of 2017 | `health_gross + work_gross + justice_gross - net_total` About $235B. |
| `low_gross` | 940,000,000,000 | USD of 2017 | [Our series, data/workings/series_opioid-epidemic-us-1999.csv](https://altarum.org/sites/default/files/2024-01/Research-Brief_Opioid-Epidemic-Economic-Burden.pdf) 44 percent of Altarum's $1T for 2001 to 2017 (the share of health care, crime and lost work of the living in 2016: 12.4 + 12.2 + 9.2 + 7.8 of 95.3), plus the CDC level of $81.2B for 2018 to 2023, plus about $10B for 1999 and 2000, rounded. The script checks it. The link is Altarum's brief. |
| `high_gross` | 1,800,000,000,000 | USD of 2017 | [Our series, data/workings/series_opioid-epidemic-us-1999.csv](https://www.whitehouse.gov/releases/2025/03/the-staggering-cost-of-the-illicit-opioid-epidemic-in-the-united-states/) The series to 2018, then a straight rise to $277B (2024 dollars) in 2023, the level of the Council of Economic Advisers without deaths and quality of life. No deduction for heroin. Rounded. The script checks it. |
| `low_factor` | 0.572047 | share | `(low_gross - heroin_total) / net_total` The same for all three rows. |
| `high_factor` | 1.4599 | share | `high_gross / net_total` The same for all three rows. |
| `settlements` | 58,580,000,000 | USD | [Opioid Settlement Tracker, 14 April 2026](https://www.opioidsettlementtracker.com/globalsettlementtracker) “the Global Settlement Total will be $58.58 billion” |
| `settlement_pending` | 774,000,000 | USD | [Opioid Settlement Tracker, 14 April 2026](https://www.opioidsettlementtracker.com/globalsettlementtracker) “Pending finalization of Albertsons’ $774 million opioid settlement” Not final when the total was published. |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Lost work of living users and prisoners | Lost earnings of people who died are taken out of every study. | Deaths are counted separately. | Leave them in, as most published totals do. Altarum puts early death at 45 percent of the cost in 2016. | not worked out |
| the whole record | The cost of the heroin addiction of 1996 is deducted from 2015 on. | It existed before the epidemic, and the studies include heroin from 2015. | Deduct nothing. The loss would be about 19 percent higher. | not worked out |
| the whole record | The whole epidemic is one record, although about half of it can be tied to the marketing of opioid painkillers. | The note of the record splits it: about half to marketing, about half to illegal supply and other causes. | Count only the half tied to marketing, about $0.8T less. *Disputed:* A reviewer would treat this as a burden estimate with several causes and keep a separate, narrower record for the marketing. | not worked out |
| the whole record | 2020 to 2023 are held at the level of 2019. | No study of the same kind covers these years. The estimate of the Council of Economic Advisers for 2023 uses a wider definition of cases, so it is only in the high value. | Let the cost rise to the level of 2023, as in the high case. | not worked out |
| Police, courts, prisons and stolen property | Child welfare and special schooling, about $9B a year, are left out. | Much of it is support payments. | Add part of it. | not worked out |
| Police, courts, prisons and stolen property | Property lost to crime counts as a loss. | The studies include it. It is about 2 to 4 percent of the justice cost. | Leave it out as a transfer. *Disputed:* A reviewer would treat stolen property as a transfer. | not worked out |

## Lives and injuries

Deaths: 806000 / 806000 / 1000000 (low / central / high). CDC: about 806,000 opioid overdose deaths from 1999 to 2023. High applies the 24% under-recording found by the Council of Economic Advisers

Serious injuries: not known (low / central / high). People living with opioid use disorder are not counted as injuries

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Built from yearly studies without deaths. No published total of this kind was found. Marketing: Alpert and co-authors (2022) attribute 79 percent of the rise in the overdose death rate since 1996 to the introduction of OxyContin, and 34 percent fewer overdose deaths in states that limited its marketing. That is roughly half of the level, and it includes people who later moved to heroin and fentanyl. By time: about 45 percent of the cost fell before 2014, when most of it came from prescription drugs; most deaths since then involve illegal fentanyl. So about half of the total can be tied to marketing and about half to illegal supply and other causes, with wide uncertainty. The heroin addiction that existed before, $21.9B a year in 1996 (Mark 2001), is deducted for the years in which the studies include heroin. Without that the loss would be about 19 percent higher.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Birnbaum and co-authors, Clinical Journal of Pain](https://pubmed.ncbi.nlm.nih.gov/16988561/) | other | USD 8,600,000,000 (2001) | Prescription opioids only, 2001. Health care $2.6B, crime $1.4B, workplace $4.6B. The authors call it a lower bound. |
| [Birnbaum and co-authors, Pain Medicine](https://onlinelibrary.wiley.com/doi/full/10.1111/j.1526-4637.2011.01075.x) | other | USD 55,700,000,000 (2009) | Prescription opioids, 2007. Includes $11.2B of lost earnings from early death. |
| [Society of Actuaries and Milliman](https://www.soa.org/globalassets/assets/files/resources/research-report/2019/econ-impact-non-medical-opioid-use.pdf) | other | USD 631,000,000,000 (2018) | Four years 2015-2018. Includes $253B of lost earnings from early death. |
| [Altarum](https://altarum.org/news-and-insights/economic-toll-opioid-crisis-us-exceeded-1-trillion-2001) | total_economic | USD 1,000,000,000,000 (2016) | 2001 to 2017. Early death is the largest part: $43.2B of $95.3B in 2016 (45 percent), about a third in 2001. Health care is $215.7B. |
| [Opioid Settlement Tracker](https://www.opioidsettlementtracker.com/globalsettlementtracker) | settlement_compensation | USD 58,580,000,000 (2025) | Reported value of settlements with states and local governments at 14 April 2026. |
| [Mark and co-authors, Drug and Alcohol Dependence](https://pubmed.ncbi.nlm.nih.gov/11137285/) | other | USD 21,900,000,000 (1996) | Heroin addiction in 1996, before the epidemic. Lost work of $11.5B includes $5.0B for early death. |
