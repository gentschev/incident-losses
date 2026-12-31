# Tubbs Fire (private electrical system)

`tubbs-fire-2017` · power_infrastructure · started 2017-10-08 · confidence medium

Wind-driven fire into Santa Rosa that destroyed 5,636 buildings. The state fire agency CAL FIRE found that a private electrical system next to a house caused it.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $9.44B | $12.6B | $17.8B |
| Loss to society | $9.44B | $12.6B | $17.8B |
| Loss to those harmed, lives and injuries priced | $9.49B | $12.7B | $18.1B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Property: property_damage | 8,300.7 | 10,953.8 | 15,104.2 | 1 | calculated |
| 2 | Debris and firefighting: response_cleanup | 1,029.7 | 1,288.5 | 1,615.5 | 1 | calculated |
| 3 | Lawyers: legal_admin | 110.2 | 330.9 | 1,102.1 | 1 | calculated |

### 1. Property

Insurers reported losses of $7.84B in Sonoma County to the state regulator by January 2018. The Tubbs Fire destroyed 5,636 of the 6,991 buildings lost to the two large fires of the county, so its part is $6.3B. This is raised by 1.32, the ratio of overall to insured loss that Munich Re reports for the Camp Fire (1.30 for Woolsey, 1.33 for Los Angeles). It covers buildings, contents, vehicles, living costs and insured business loss. Nothing is taken off for age: insurance payments are capped by the policy and no source gives the age of the houses. Low is the reported insured loss alone. High starts from Aon's estimate of insured loss, $8.7B.

| | Formula | Gives | Stored, USD of 2017 |
|---|---|---|---|
| low | `claims` | 6,320,021,464 | 6,320,000,000 |
| central | `claims * overall_per_insured` | 8,342,428,332 | 8,340,000,000 |
| high | `insured_aon * overall_per_insured` | 11,484,000,000 | 11,500,000,000 |

To 2025 US dollars: multiply by 1.3134 (US consumer prices).

### 2. Debris and firefighting

Debris removal for all North Bay fires cost $1.3B (KQED 2018). This fire destroyed 5,636 of the 8,320 buildings lost to the four large fires there, 68 percent = $0.88B. Fighting the fire cost $100M. Low and high are the standard range for costs that were paid, because the division between the fires is ours.

| | Formula | Gives | Stored, USD of 2017 |
|---|---|---|---|
| low | `(debris_all * buildings / (buildings + buildings_nuns + buildings_other) + firefighting) * range_reported_low` | 784,500,000 | 784,000,000 |
| central | `debris_all * buildings / (buildings + buildings_nuns + buildings_other) + firefighting` | 980,625,000 | 981,000,000 |
| high | `(debris_all * buildings / (buildings + buildings_nuns + buildings_other) + firefighting) * range_reported_high` | 1,225,781,250 | 1,230,000,000 |

To 2025 US dollars: multiply by 1.3134 (US consumer prices).

### 3. Lawyers

3 percent (1 to 10) of Pacific Gas and Electric's $25.5B of wildfire settlements, of which 35 percent is for this fire. The share is this fire's part of the losses that insurers reported for the North Bay fires of 2017 and the Camp Fire together ($18.2B). The company settled although the state found another cause.

| | Formula | Gives | Stored, USD of 2020 |
|---|---|---|---|
| low | `legal_other_low * settlements * share_tubbs` | 88,573,362 | 88,600,000 |
| central | `legal_other_central * settlements * share_tubbs` | 265,720,085 | 266,000,000 |
| high | `legal_other_high * settlements * share_tubbs` | 885,733,618 | 886,000,000 |

To 2025 US dollars: multiply by 1.2439 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `camp_overall` | 16,500,000,000 | USD | [Munich Re, January 2019](https://munichre.com/en/company/media-relations/media-information-and-corporate-news/media-information/2019/2019-01-08-media-information.html) “caused overall losses of US$ 16.5bn, with US$ 12.5bn in insured losses” Camp Fire. |
| `camp_insured` | 12,500,000,000 | USD | [Munich Re, January 2019](https://munichre.com/en/company/media-relations/media-information-and-corporate-news/media-information/2019/2019-01-08-media-information.html) “caused overall losses of US$ 16.5bn, with US$ 12.5bn in insured losses” Camp Fire. |
| `overall_per_insured` | 1.32 | ratio | `camp_overall / camp_insured` 1.32. The same source gives 1.30 for Woolsey and 1.33 for the Los Angeles fires of 2025. |
| `insured_aon` | 8,700,000,000 | USD | [Aon, via the Insurance Information Institute](https://web.archive.org/web/20210428204545/www.iii.org/fact-statistic/facts-statistics-wildfires) “Aon estimates that insured losses from the Tubbs Fire totaled $8.7 billion when it occurred” |
| `debris_all` | 1,300,000,000 | USD | [KQED 2018](https://www.kqed.org/news/11681280/cleaning-up-inside-the-wildfire-debris-removal-job-that-cost-taxpayers-1-3-billion) “Debris Removal Job That Cost Taxpayers $1.3 Billion” All North Bay fires of October 2017. |
| `buildings` | 5,636 | buildings | [Aon, via the Insurance Information Institute](https://web.archive.org/web/20210428204545/www.iii.org/fact-statistic/facts-statistics-wildfires) Destroyed by this fire. |
| `firefighting` | 100,000,000 | USD | [Wikipedia, Tubbs Fire](https://en.wikipedia.org/wiki/Hanly_Fire) “incurred an additional $100 million in fire suppression costs” The address leads to the page of the Tubbs Fire. |
| `settlements` | 25,500,000,000 | USD | [Pacific Gas and Electric, testimony to the California Public Utilities Commission, 2020](https://docs.cpuc.ca.gov/PublishedDocs/SupDoc/A2009019/3694/386755587.pdf) “together commit it to contribute $25.5 billion” All its fires of 2015 to 2018. |
| `claims_homes` | 7,002,896,691 | USD | [California Department of Insurance, table of January 2018](https://www.insurance.ca.gov/0400-news/0100-press-releases/2018/upload/nr013-2018NorthBayFireUpdate013118.pdf) “SONOMA \| 14,942 \| 4,832 \| $ 7,002,896,691” Sonoma County. Losses that insurers reported, paid or not yet paid. |
| `claims_firms` | 717,057,197 | USD | [California Department of Insurance, table of January 2018](https://www.insurance.ca.gov/0400-news/0100-press-releases/2018/upload/nr013-2018NorthBayFireUpdate013118.pdf) “SONOMA \| 1,733 \| 165 \| $ 717,057,197” Sonoma County, commercial property. |
| `claims_other` | 119,519,152 | USD | [California Department of Insurance, table of January 2018](https://www.insurance.ca.gov/0400-news/0100-press-releases/2018/upload/nr013-2018NorthBayFireUpdate013118.pdf) “SONOMA \| 4,052 \| \| $ 66,867,522” Sonoma County, vehicles $66,867,522 and other lines $52,651,630. |
| `buildings_nuns` | 1,355 | buildings | [California State Assembly, Committee on Insurance, hearing paper](https://ains.assembly.ca.gov/sites/ains.assembly.ca.gov/files/Oct%2030%20Wildfire%20Hearing%20Background%20Final.With%20Intro.pdf) “1,355” Nuns Fire, the other large fire in Sonoma County. |
| `buildings_other` | 1,329 | buildings | [California State Assembly, Committee on Insurance, hearing paper](https://ains.assembly.ca.gov/sites/ains.assembly.ca.gov/files/Oct%2030%20Wildfire%20Hearing%20Background%20Final.With%20Intro.pdf) “783” Atlas Fire 783 and Redwood Valley Fire 546, in other counties of the North Bay. |
| `claims` | 6,320,021,464 | USD | `(claims_homes + claims_firms + claims_other) * buildings / (buildings + buildings_nuns)` $6.3B. The reports are by county, so the two fires of Sonoma County are divided by buildings destroyed. |
| `claims_north_bay` | 9,553,047,901 | USD | [California Department of Insurance, table of January 2018](https://www.insurance.ca.gov/0400-news/0100-press-releases/2018/upload/nr013-2018NorthBayFireUpdate013118.pdf) “GRAND TOTAL \| 26,892 \| \| $ 9,553,047,901” All fires of the North Bay, October 2017. |
| `claims_camp` | 8,642,100,630 | USD | [California Department of Insurance, table of May 2019](https://www.insurance.ca.gov/0400-news/0100-press-releases/2019/upload/nr041-19InsuredLosses2018Wildfires050819.pdf) “$ 8,473,363,059” Camp Fire: Butte County $8,473,363,059 and other counties $168,737,571. |
| `share_tubbs` | 0.347347 | share | `claims / (claims_north_bay + claims_camp)` 35 percent of the losses that insurers reported for the fires of 2017 and 2018 for which the company settled. |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01, `range_reported_high` = 1.25, `range_reported_low` = 0.8.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Property | Reported insured loss is raised by 1.32 to get the whole loss. | Munich Re reports about this ratio for three California fires. No better measure of uninsured loss was found. | Count the insured loss alone. | −$2.66B |
| Property | Nothing is taken off for the age of the houses. | Insurance payments are capped by the policy, and no source gives the age of the houses. |  |  |
| Lawyers | The settlement of Pacific Gas and Electric is the measure for lawyers although the state cleared the company. | The company settled the claims for this fire all the same. | Leave the row out. | −$331M |
| Property | Insured loss is what insurers reported on claims, not the estimate of Aon. | Claims reported by insurers exist for all six fires in this data set, so the fires are treated alike. The figures of Aon are early estimates and lie above the reports for each of the five fires in the United States. For Tubbs the reports are from the first four months, and the University of California (UCLA) prints claims of $8.76B, a figure we could not trace. The high case covers it. | Start from the figure of Aon. | +$4.13B |
| Property | The reported losses of Sonoma County are divided between two fires by buildings destroyed. | The regulator reports by county and not by fire. | Take the whole county. | +$2.71B |
| Lawyers | The part of the settlements that belongs to this fire is set by reported insured loss. | No source divides the $25.5B by fire. It also covers a smaller fire of 2015, which is not in the divisor. |  |  |

## Lives and injuries

Deaths: 22 / 22 / 22 (low / central / high). III

Serious injuries: not known (low / central / high). not sourced

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

CAL FIRE cleared Pacific Gas and Electric, but the company still paid claims for this fire in its wildfire settlements. Settlements pay for the same damage and are not added.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Aon via III](https://web.archive.org/web/20210428204545/www.iii.org/fact-statistic/facts-statistics-wildfires) | insured | USD 8,700,000,000 (2017) | Insured; 5,636 structures. |
| [KQED, North Bay debris removal](https://www.kqed.org/news/11681280/cleaning-up-inside-the-wildfire-debris-removal-job-that-cost-taxpayers-1-3-billion) | response_cleanup | USD 1,300,000,000 (2017) | All North Bay fires of October 2017, not only this one. |
