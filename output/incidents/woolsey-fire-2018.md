# Woolsey Fire (utility-caused)

`woolsey-fire-2018` · power_infrastructure · started 2018-11-08 · confidence medium

Slack wires on Southern California Edison poles arced and started two fires that merged. They destroyed 1,643 structures.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $4.57B | $6.14B | $8.58B |
| Loss to society | $4.57B | $6.14B | $8.58B |
| Loss to those harmed, lives and injuries priced | $4.58B | $6.16B | $8.62B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Property: property_damage | 4,359.1 | 5,756.6 | 7,692.6 | 1 | calculated |
| 2 | Debris and firefighting: response_cleanup | 157.7 | 214.1 | 312.8 | 1 | calculated |
| 3 | Lawyers: legal_admin | 57.5 | 172.4 | 574.7 | 1 | calculated |

### 1. Property

Insurers reported losses of $3.40B for the Woolsey Fire and the small Hill Fire to the state regulator by May 2019. This is raised by 1.32, the ratio of overall to insured loss that Munich Re reports for the Camp Fire (1.30 for Woolsey, 1.33 for Los Angeles). It covers buildings, contents, vehicles, living costs and insured business loss. Nothing is taken off for age: insurance payments are capped by the policy and no source gives the age of the houses. Low is the reported insured loss alone. High is the California Public Utilities Commission estimate of $6B. Aon's $4.2B of insured loss would give $5.5B.

| | Formula | Gives | Stored, USD of 2018 |
|---|---|---|---|
| low | `claims` | 3,401,734,103 | 3,400,000,000 |
| central | `claims * overall_per_insured` | 4,490,289,016 | 4,490,000,000 |
| high | `cpuc_property` | 6,000,000,000 | 6,000,000,000 |

To 2025 US dollars: multiply by 1.2821 (US consumer prices).

### 2. Debris and firefighting

Debris removal about $110M for 1,000 properties (CalRecycle contract notice 2018) plus $57M to fight the fire (state recovery plan 2020). The contract figure was given before the work, so low and high use the standard range for an estimate. The debris table of the recovery plan, $300M, is a number of buildings times an average and not spending, so it is not used. The evacuation of 295,000 people is not costed.

| | Formula | Gives | Stored, USD of 2018 |
|---|---|---|---|
| low | `debris_contract * range_estimate_low + firefighting` | 122,943,320 | 123,000,000 |
| central | `debris_contract + firefighting` | 166,943,320 | 167,000,000 |
| high | `debris_contract * range_estimate_high + firefighting` | 243,943,320 | 244,000,000 |

To 2025 US dollars: multiply by 1.2821 (US consumer prices).

### 3. Lawyers

3 percent (1 to 10) of the $5.6B of losses that Southern California Edison recorded for this fire, mostly settlements. The other California fires are done in the same way.

| | Formula | Gives | Stored, USD of 2024 |
|---|---|---|---|
| low | `legal_other_low * settlements` | 56,000,000 | 56,000,000 |
| central | `legal_other_central * settlements` | 168,000,000 | 168,000,000 |
| high | `legal_other_high * settlements` | 560,000,000 | 560,000,000 |

To 2025 US dollars: multiply by 1.0263 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `insured_aon` | 4,200,000,000 | USD | [Aon, via the Insurance Information Institute](https://web.archive.org/web/20210428204545/www.iii.org/fact-statistic/facts-statistics-wildfires) “insured losses from the Woolsey Fire totaled $4.2 billion when it occurred” |
| `camp_overall` | 16,500,000,000 | USD | [Munich Re, January 2019](https://munichre.com/en/company/media-relations/media-information-and-corporate-news/media-information/2019/2019-01-08-media-information.html) “caused overall losses of US$ 16.5bn, with US$ 12.5bn in insured losses” Camp Fire. |
| `camp_insured` | 12,500,000,000 | USD | [Munich Re, January 2019](https://munichre.com/en/company/media-relations/media-information-and-corporate-news/media-information/2019/2019-01-08-media-information.html) “caused overall losses of US$ 16.5bn, with US$ 12.5bn in insured losses” Camp Fire. |
| `overall_per_insured` | 1.32 | ratio | `camp_overall / camp_insured` 1.32. The same source gives 1.30 for Woolsey and 1.33 for the Los Angeles fires of 2025. |
| `cpuc_property` | 6,000,000,000 | USD | [California Public Utilities Commission, Safety and Enforcement Division](https://www.cpuc.ca.gov/-/media/cpuc-website/divisions/safety-and-enforcement-division/investigations-wildfires/sed-investigation-report---woolsey-fire---redacted.pdf) “The total damage to property is estimated to be approximately $6 billion.” Method not given. |
| `debris_contract` | 110,000,000 | USD | [CalRecycle contract notice 2018](https://www2.calrecycle.ca.gov/Contracts/Advertisement/1698) “will cost approximately $110,000,000” About 1,000 properties, Woolsey and Hill fires. |
| `firefighting` | 56,943,320 | USD | [National Interagency Fire Center, in the California recovery plan for 2018](https://www.hcd.ca.gov/community-development/disaster-recovery-programs/cdbg-dr/cdbg-dr-2018/docs/hcd-cdbg-dr-2018_ap-final-ada-english.pdf) “\|Woolsey\|$56,943,320\|” |
| `debris_plan` | 300,281,252 | USD | [California recovery plan for 2018, debris table](https://www.hcd.ca.gov/community-development/disaster-recovery-programs/cdbg-dr/cdbg-dr-2018/docs/hcd-cdbg-dr-2018_ap-final-ada-english.pdf) “multiplying the number of destroyed structures from the CAL FIRE dataset by an average cost of $182,764 per destroyed structure” A calculation, not a bill. |
| `claims_los_angeles` | 2,932,132,215 | USD | [California Department of Insurance, table of May 2019](https://www.insurance.ca.gov/0400-news/0100-press-releases/2019/upload/nr041-19InsuredLosses2018Wildfires050819.pdf) “$ 2,932,132,215” Losses that insurers reported, paid or not yet paid. Los Angeles County. |
| `claims_ventura` | 387,897,062 | USD | [California Department of Insurance, table of May 2019](https://www.insurance.ca.gov/0400-news/0100-press-releases/2019/upload/nr041-19InsuredLosses2018Wildfires050819.pdf) “$ 387,897,062” Ventura County. Includes the small Hill Fire. |
| `claims_elsewhere` | 81,704,826 | USD | [California Department of Insurance, table of May 2019](https://www.insurance.ca.gov/0400-news/0100-press-releases/2019/upload/nr041-19InsuredLosses2018Wildfires050819.pdf) “$ 81,704,826” Woolsey and Hill fires, other counties. |
| `claims` | 3,401,734,103 | USD | `claims_los_angeles + claims_ventura + claims_elsewhere` $3.40B. |
| `settlements` | 5,600,000,000 | USD | [California Public Utilities Commission, on the Woolsey claims of Southern California Edison](https://docs.cpuc.ca.gov/PublishedDocs/Efile/G000/M586/K598/586598163.PDF) Mostly settlements. Priced as 2024. |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01, `range_estimate_high` = 1.7, `range_estimate_low` = 0.6.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Property | Reported insured loss is raised by 1.32 to get the whole loss. | Munich Re reports about this ratio for three California fires. No better measure of uninsured loss was found. | Count the insured loss alone. | −$1.4B |
| Property | Insured loss is what insurers reported on claims, not the estimate of Aon. | Claims reported by insurers exist for all six fires in this data set, so the fires are treated alike. The figures of Aon are early estimates and lie above the reports for each of the five fires in the United States. For Woolsey the regulator had $2.05B in December 2018, $2.98B in January and $3.40B in May 2019. AIR Worldwide gave $2.5B from a model in December 2018. The $1.42B of claims printed by the University of California (UCLA) does not agree with the regulator and is not used. | Start from the figure of Aon. | +$1.35B |
| Property | Nothing is taken off for the age of the houses. | Insurance payments are capped by the policy, and no source gives the age of the houses. |  |  |
| the whole record | The evacuation of 295,000 people is not costed. | No figure was found. | *Disputed:* A reviewer would add a blank row for it, as other records do for parts not measured. | not worked out |
| Debris and firefighting | The debris contract is used and not the table of the recovery plan. | The table multiplies the number of buildings by an average. No fire in this data set uses it. | Use the plan. | +$244M |

## Lives and injuries

Deaths: 3 / 3 / 3 (low / central / high). California Public Utilities Commission

Serious injuries: not known (low / central / high). not sourced

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The spread depended on weather and fuels. The same method is used for all California fires here. Settlements pay for the same damage and are not added.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [California Public Utilities Commission, Safety and Enforcement Division](https://www.cpuc.ca.gov/-/media/cpuc-website/divisions/safety-and-enforcement-division/investigations-wildfires/sed-investigation-report---woolsey-fire---redacted.pdf) | direct_damage | USD 6,000,000,000 (2018) | Property damage; method not given |
| [AIR Worldwide, via Reinsurance News](https://www.reinsurancene.ws/2-5-billion-industry-hit-from-woolsey-wildfire-air/) | insured | USD 2,500,000,000 (2018) | Modelled insured loss, issued within weeks |
| [National Interagency Fire Center, in the California recovery plan](https://www.hcd.ca.gov/community-development/disaster-recovery-programs/cdbg-dr/cdbg-dr-2018/docs/hcd-cdbg-dr-2018_ap-final-ada-english.pdf) | response_cleanup | USD 56,943,320 (2018) | Cost of fighting the fire. |
| [Aon via III](https://web.archive.org/web/20210428204545/www.iii.org/fact-statistic/facts-statistics-wildfires) | insured | USD 4,200,000,000 (2018) | Insured loss. |
| [CalRecycle contract notice](https://www2.calrecycle.ca.gov/Contracts/Advertisement/1698) | response_cleanup | USD 110,000,000 (2018) | Debris removal expected for about 1,000 properties, Woolsey and Hill fires. |
