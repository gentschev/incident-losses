# Camp Fire (utility-caused)

`camp-fire-2018` · power_infrastructure · started 2018-11-08 · confidence medium

A failed PG&E transmission line ignited the fire that destroyed Paradise.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $13B | $17B | $25B |
| Loss to society | $13B | $17B | $25B |
| Loss to those harmed, lives and injuries priced | $13.2B | $17.4B | $26.2B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Property: property_damage | 11,077.3 | 14,615.9 | 21,154.6 | 1 | calculated |
| 2 | Debris and firefighting: response_cleanup | 1,820.6 | 1,884.7 | 2,359.1 | 1 | calculated |
| 3 | Lawyers: legal_admin | 150.5 | 451.5 | 1,505.2 | 1 | calculated |

### 1. Property

Insurers reported losses of $8.64B to the state regulator by May 2019. This is raised by 1.32, the ratio of overall to insured loss that Munich Re reports for the Camp Fire (1.30 for Woolsey, 1.33 for Los Angeles). It covers buildings, contents, vehicles, living costs and insured business loss. Nothing is taken off for age: insurance payments are capped by the policy and no source gives the age of the houses. Low is the reported insured loss alone. High is the Munich Re total of $16.5B. A separate study gives $14.6B of capital loss (Wang and others 2021).

| | Formula | Gives | Stored, USD of 2018 |
|---|---|---|---|
| low | `claims` | 8,642,100,630 | 8,640,000,000 |
| central | `claims * overall_per_insured` | 11,407,572,832 | 11,400,000,000 |
| high | `camp_overall` | 16,500,000,000 | 16,500,000,000 |

To 2025 US dollars: multiply by 1.2821 (US consumer prices).

### 2. Debris and firefighting

Debris removal $1.35B (California waste agency CalRecycle, 2019; an earlier press figure is $1.3B and is the low case) plus $120M to fight the fire (National Interagency Fire Center, in the state recovery plan 2020). High is the standard range for costs that were paid, for work outside the state programme. The debris table of the recovery plan, $3.4B, is a number of buildings times an average and not spending, so it is not used.

| | Formula | Gives | Stored, USD of 2018 |
|---|---|---|---|
| low | `debris_press + firefighting` | 1,420,000,000 | 1,420,000,000 |
| central | `debris + firefighting` | 1,470,000,000 | 1,470,000,000 |
| high | `(debris + firefighting) * range_reported_high` | 1,837,500,000 | 1,840,000,000 |

To 2025 US dollars: multiply by 1.2821 (US consumer prices).

### 3. Lawyers

3 percent (1 to 10) of Pacific Gas and Electric's $25.5B of wildfire settlements, of which 47 percent is for this fire. The share is this fire's part of the losses that insurers reported for the North Bay fires of 2017 and the Camp Fire together ($18.2B).

| | Formula | Gives | Stored, USD of 2020 |
|---|---|---|---|
| low | `legal_other_low * settlements * share_camp` | 121,116,662 | 121,000,000 |
| central | `legal_other_central * settlements * share_camp` | 363,349,987 | 363,000,000 |
| high | `legal_other_high * settlements * share_camp` | 1,211,166,623 | 1,210,000,000 |

To 2025 US dollars: multiply by 1.2439 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `insured_aon` | 10,000,000,000 | USD | [Aon, via the Insurance Information Institute](https://web.archive.org/web/20210428204545/www.iii.org/fact-statistic/facts-statistics-wildfires) “Aon estimates that insured losses from the Camp Fire totaled $10.0 billion in dollars when it occurred” |
| `camp_overall` | 16,500,000,000 | USD | [Munich Re, January 2019](https://munichre.com/en/company/media-relations/media-information-and-corporate-news/media-information/2019/2019-01-08-media-information.html) “caused overall losses of US$ 16.5bn, with US$ 12.5bn in insured losses” Camp Fire. |
| `camp_insured` | 12,500,000,000 | USD | [Munich Re, January 2019](https://munichre.com/en/company/media-relations/media-information-and-corporate-news/media-information/2019/2019-01-08-media-information.html) “caused overall losses of US$ 16.5bn, with US$ 12.5bn in insured losses” Camp Fire. |
| `overall_per_insured` | 1.32 | ratio | `camp_overall / camp_insured` 1.32. The same source gives 1.30 for Woolsey and 1.33 for the Los Angeles fires of 2025. |
| `debris` | 1,350,000,000 | USD | [CalRecycle, via Waste Today, 2019](https://www.wastetodaymagazine.com/news/california-completes-year-long-camp-fire-debris-cleanup-effort) “It cost an estimated $1.35 billion” The final sum was still being worked out. |
| `debris_press` | 1,300,000,000 | USD | [KCRA, November 2019](https://www.kcra.com/article/california-debris-removal-butte-county-camp-fire/29852526) “The project came in under budget at $1.3 billion” |
| `firefighting` | 120,000,000 | USD | [National Interagency Fire Center, in the California recovery plan for 2018](https://www.hcd.ca.gov/community-development/disaster-recovery-programs/cdbg-dr/cdbg-dr-2018/docs/hcd-cdbg-dr-2018_ap-final-ada-english.pdf) “\|Camp\|$120,000,000\|” |
| `settlements` | 25,500,000,000 | USD | [Pacific Gas and Electric, testimony to the California Public Utilities Commission, 2020](https://docs.cpuc.ca.gov/PublishedDocs/SupDoc/A2009019/3694/386755587.pdf) “together commit it to contribute $25.5 billion” All its fires of 2015 to 2018. |
| `capital_loss` | 14,600,000,000 | USD | [Wang and others, Nature Sustainability, 2021](https://www.nature.com/articles/s41893-020-00646-7) “Camp fire in Butte County, which totalled $14.6 billion” |
| `debris_plan` | 3,436,694,256 | USD | [California recovery plan for 2018, debris table](https://www.hcd.ca.gov/community-development/disaster-recovery-programs/cdbg-dr/cdbg-dr-2018/docs/hcd-cdbg-dr-2018_ap-final-ada-english.pdf) “multiplying the number of destroyed structures from the CAL FIRE dataset by an average cost of $182,764 per destroyed structure” 18,804 structures. A calculation, not a bill. |
| `claims_butte` | 8,473,363,059 | USD | [California Department of Insurance, table of May 2019](https://www.insurance.ca.gov/0400-news/0100-press-releases/2019/upload/nr041-19InsuredLosses2018Wildfires050819.pdf) “$ 8,473,363,059” Losses that insurers reported, paid or not yet paid. Butte County. |
| `claims_elsewhere` | 168,737,571 | USD | [California Department of Insurance, table of May 2019](https://www.insurance.ca.gov/0400-news/0100-press-releases/2019/upload/nr041-19InsuredLosses2018Wildfires050819.pdf) “$ 168,737,571” Camp Fire, other counties. |
| `claims` | 8,642,100,630 | USD | `claims_butte + claims_elsewhere` $8.64B. |
| `claims_north_bay` | 9,553,047,901 | USD | [California Department of Insurance, table of January 2018](https://www.insurance.ca.gov/0400-news/0100-press-releases/2018/upload/nr013-2018NorthBayFireUpdate013118.pdf) “GRAND TOTAL \| 26,892 \| \| $ 9,553,047,901” All fires of the North Bay, October 2017. |
| `share_camp` | 0.474967 | share | `claims / (claims_north_bay + claims)` 47 percent of the losses that insurers reported for the fires of 2017 and 2018 for which the company settled. |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01, `range_reported_high` = 1.25.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Property | Insured loss is raised by 1.32 to get the whole loss. | Munich Re reports about this ratio for three California fires. No better measure of uninsured loss was found. | Use the capital loss of Wang and others. | +$4.1B |
| Property | The Munich Re total of $16.5B is the high case and not the central one. | The central value uses the same method as for the other fires. Munich Re has a higher insured loss, $12.5B, than the insurers reported. | Use Munich Re. | +$6.54B |
| Property | Nothing is taken off for the age of the houses. | Insurance payments are capped by the policy, and no source gives the age of the houses. |  |  |
| Debris and firefighting | The programme cost of $1.35B is used and not the $3.4B of the recovery plan. | It is the reported cost of the finished work. The plan multiplied the number of buildings by an average. No fire in this data set uses that table. | Use the plan. | +$2.68B |
| Lawyers | The part of the settlements that belongs to this fire is set by reported insured loss. | No source divides the $25.5B by fire. It also covers a smaller fire of 2015, which is not in the divisor. |  |  |
| Property | Insured loss is what insurers reported on claims, not the estimate of Aon. | Claims reported by insurers exist for all six fires in this data set, so the fires are treated alike. The figures of Aon are early estimates and lie above the reports for each of the five fires in the United States. | Start from the figure of Aon. | +$2.31B |

## Lives and injuries

Deaths: 85 / 85 / 85 (low / central / high). III

Serious injuries: not known (low / central / high). not sourced

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The spread of the fire depended on weather and fuels. Settlements by Pacific Gas and Electric pay for the same damage and are not added. The same method is used for all California fires here.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Aon via III](https://web.archive.org/web/20210428204545/www.iii.org/fact-statistic/facts-statistics-wildfires) | insured | USD 10,000,000,000 (2018) | Insured. |
| [Wang et al., Nature Sustainability](https://www.nature.com/articles/s41893-020-00646-7) | direct_damage | USD 14,600,000,000 (2018) | Camp Fire capital loss. All 2018 CA fires $148.5B including monetised health. |
| [PG&E testimony, CPUC](https://docs.cpuc.ca.gov/PublishedDocs/SupDoc/A2009019/3694/386755587.pdf) | settlement_compensation | USD 25,500,000,000 (2020) | Settlements for Camp, Tubbs/North Bay and Butte together; transfers. |
| [Munich Re](https://munichre.com/en/company/media-relations/media-information-and-corporate-news/media-information/2019/2019-01-08-media-information.html) | direct_damage | USD 16,500,000,000 (2018) | Overall loss; insured part $12.5B. |
| [CalRecycle, via Waste Today](https://www.wastetodaymagazine.com/news/california-completes-year-long-camp-fire-debris-cleanup-effort) | response_cleanup | USD 1,350,000,000 (2019) | Debris removal by the state programme. An estimate; the final sum was still being worked out. |
| [National Interagency Fire Center, in the California recovery plan](https://www.hcd.ca.gov/community-development/disaster-recovery-programs/cdbg-dr/cdbg-dr-2018/docs/hcd-cdbg-dr-2018_ap-final-ada-english.pdf) | response_cleanup | USD 120,000,000 (2018) | Cost of fighting the fire. |
