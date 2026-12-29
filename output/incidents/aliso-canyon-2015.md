# Aliso Canyon gas well blowout

`aliso-canyon-2015` · environmental · started 2015-10-23 · confidence medium

A storage well casing failed and leaked methane for nearly four months, displacing thousands of households.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $1.48B | $2.14B | $3.09B |
| Loss to society | $1.48B | $2.14B | $3.09B |
| Loss to those harmed, lives and injuries priced | $1.48B | $2.14B | $3.09B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Temporary homes and cleaning of houses: relocation | 592.3 | 730.8 | 912.9 | 1 | adjusted |
| 2 | Well control, lost gas, cause study, methane offsets: response_cleanup | 197.4 | 306.4 | 621.8 | 1 | adjusted |
| 3 | Lost property value and business of residents: property_damage | 78.8 | 196.9 | 492.8 | 1 | assumed |
| 4 | Treatment of residents: health_care | not measured | not measured | not measured | 1 |  |
| 5 | Lawyers and regulatory work: legal_admin | 610.5 | 906.5 | 1,063.8 | 1 | calculated |
| 6 | Settlement with residents, injury part: death_injury_compensation (beside the loss, not added) | 1,474.1 | 1,771.1 | 1,892.1 | 0 | adjusted |

### 1. Temporary homes and cleaning of houses

Temporary homes for residents and cleaning of houses: 54 percent of the $1,055M that the company estimated at the end of 2018. Low is the $461.8M the regulator lists, without cleaning. High is 1.25 times the central amount.

| | Formula | Gives | Stored, USD of 2018 |
|---|---|---|---|
| low | `relocation_regulator` | 461,800,000 | 462,000,000 |
| central | `cost_estimate_2018 * relocation_share` | 569,700,000 | 570,000,000 |
| high | `cost_estimate_2018 * relocation_share * range_reported_high` | 712,125,000 | 712,000,000 |

To 2025 US dollars: multiply by 1.2821 (US consumer prices).

### 2. Well control, lost gas, cause study, methane offsets

The rest of the company's estimate of 2018, $485M, less $74M of penalties and projects in the settlement with governments and less about $172M for legal work to that date, which is counted with the lawyers. It covers well control, lost gas, the cause study ($108.8M), methane offsets ($26.5M) and $19M of state and local costs. Low is only these last three, which are on record. High takes nothing off. The amount for early legal work spreads the $376.5M evenly over seven years.

| | Formula | Gives | Stored, USD of 2018 |
|---|---|---|---|
| low | `cause_study + methane_offsets + government_costs` | 154,300,000 | 154,000,000 |
| central | `cost_estimate_2018 * (1 - relocation_share) - (governments - methane_offsets - government_costs) - early_legal` | 239,185,714 | 239,000,000 |
| high | `cost_estimate_2018 * (1 - relocation_share)` | 485,300,000 | 485,000,000 |

To 2025 US dollars: multiply by 1.2821 (US consumer prices).

### 3. Lost property value and business of residents

A tenth of the $1.79B settlement as lost property value and business of residents. The suits claim both injury and property, and no split was published. The tenth is ours, so the range is wide: 4 to 25 percent.

| | Formula | Gives | Stored, USD of 2022 |
|---|---|---|---|
| low | `property_part * range_allowance_low` | 71,600,000 | 71,600,000 |
| central | `property_part` | 179,000,000 | 179,000,000 |
| high | `property_part * range_allowance_high` | 447,500,000 | 448,000,000 |

To 2025 US dollars: multiply by 1.1001 (US consumer prices).

### 4. Treatment of residents

Treatment of nosebleeds, headaches and other symptoms near the leak. No count of attributable cases or cost was found.

### 5. Lawyers and regulatory work

The company's outside lawyers and related work $376.5M (regulator, 2023) plus a quarter (10 to 33 percent) of the $1.79B settlement for the residents' lawyers.

| | Formula | Gives | Stored, USD of 2022 |
|---|---|---|---|
| low | `company_lawyers + legal_injury_low * residents_paid` | 555,500,000 | 555,000,000 |
| central | `company_lawyers + legal_injury_central * residents_paid` | 824,000,000 | 824,000,000 |
| high | `company_lawyers + legal_injury_high * residents_paid` | 967,200,000 | 967,000,000 |

To 2025 US dollars: multiply by 1.1001 (US consumer prices).

### 6. Settlement with residents, injury part

The $1.79B paid to about 36,000 residents less a tenth for property (4 to 25 percent). Our split.

| | Formula | Gives | Stored, USD of 2022 |
|---|---|---|---|
| low | `residents_paid - property_part * range_allowance_high` | 1,342,500,000 | 1,340,000,000 |
| central | `residents_paid - property_part` | 1,611,000,000 | 1,610,000,000 |
| high | `residents_paid - property_part * range_allowance_low` | 1,718,400,000 | 1,720,000,000 |

To 2025 US dollars: multiply by 1.1001 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `cost_estimate_2018` | 1,055,000,000 | USD | [Sempra, Form 10-K 2018](https://www.sec.gov/Archives/edgar/data/92108/000008652119000014/R25.htm) “SoCalGas estimates its costs related to the Leak are $1,055 million” At the end of 2018. In June 2018 it was $1,014M. |
| `relocation_share` | 0.54 | share | [Sempra, Form 10-K 2018](https://www.sec.gov/Archives/edgar/data/92108/000008652119000014/R25.htm) “Approximately 54 percent of the cost estimate is for the temporary relocation program” 55 percent in the estimate of June 2018. |
| `relocation_regulator` | 461,800,000 | USD | [California Public Utilities Commission, August 2023](https://www.cpuc.ca.gov/news-and-updates/all-news/cpuc-issues-presiding-officer-decision-adopting-settlement-penalizing-socalgas-for-aliso-2023) “$461.8 million for relocating and lodging residents of the community” Without cleaning. |
| `governments` | 119,500,000 | USD | [California Air Resources Board, questions and answers](https://ww2.arb.ca.gov/sites/default/files/2023-04/Aliso_Canyon_FAQ.pdf) “a $119.5 million settlement with the Southern California Gas Company” Penalties, environmental projects, costs of the state, the city and the county, and methane offsets. |
| `methane_offsets` | 26,500,000 | USD | [California Air Resources Board, questions and answers](https://ww2.arb.ca.gov/sites/default/files/2023-04/Aliso_Canyon_FAQ.pdf) “SoCalGas will pay $26.5 million to cause the construction of dairy digester projects” Stays in, because it repairs the damage. |
| `residents_paid` | 1,790,000,000 | USD | [Sempra, Form 10-K 2023](https://www.sec.gov/Archives/edgar/data/1032208/000103220824000007/R39.htm) “SoCalGas paid $1.79 billion in 2022 under the agreement” To about 36,000 people. |
| `property_share` | 0.1 | share | **Our judgement.** The suits claim both injury and property, and no split was published. The share is ours. |
| `company_lawyers` | 376,500,000 | USD | [California Public Utilities Commission, August 2023](https://www.cpuc.ca.gov/news-and-updates/all-news/cpuc-issues-presiding-officer-decision-adopting-settlement-penalizing-socalgas-for-aliso-2023) “$376.5 million for outside counsel, litigation, regulatory, and community related work” |
| `government_costs` | 19,000,000 | USD | [California Air Resources Board, on the settlement](https://ww2.arb.ca.gov/news/carb-announces-1195-million-settlement-socal-gas-over-aliso-canyon-natural-gas-leak/printable/print) Response and legal cost of the state, the city and the county, repaid in the settlement. A real cost, so it stays in. |
| `cause_study` | 108,800,000 | USD | [California Public Utilities Commission, August 2023](https://www.cpuc.ca.gov/news-and-updates/all-news/cpuc-issues-presiding-officer-decision-adopting-settlement-penalizing-socalgas-for-aliso-2023) “$108.8 million for root cause analysis” |
| `early_legal_share` | 0.457143 | share | **Our judgement.** Part of the company's $376.5M for lawyers and related work that fell before the end of 2018: 3.2 of about 7 years, October 2015 to the end of 2022, taken as even. |
| `early_legal` | 172,114,286 | USD | `early_legal_share * company_lawyers` Inside the estimate of 2018 and counted in the row for lawyers. |
| `property_part` | 179,000,000 | USD | `residents_paid * property_share`  |

Standard values from `data/cost_model.toml`: `legal_injury_central` = 0.25, `legal_injury_high` = 0.33, `legal_injury_low` = 0.1, `range_allowance_high` = 2.5, `range_allowance_low` = 0.4, `range_reported_high` = 1.25.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Lost property value and business of residents | A tenth of the settlement with residents is property, the rest injury. | The suits claim both and no split was published. The tenth is ours. | Count half as property. | +$788M |
| Well control, lost gas, cause study, methane offsets | The company estimate of 2018 is used and not its later total of $3,486M. | The later total includes the settlements and penalties. |  |  |
| Well control, lost gas, cause study, methane offsets | $172M is taken off for legal work to 2018. | It is inside the $376.5M counted with the lawyers. The company does not give the amount by year, so it is spread evenly. | Take nothing off for legal work. | +$221M |
| Treatment of residents | Illness near the leak has no amount. | No count of attributable cases or cost was found. | Use part of the settlement as a stand-in. | not worked out |
| Temporary homes and cleaning of houses | The company share of 54 percent is used and not the $461.8M of the regulator. | The company figure includes the cleaning of houses and labour. | Use the regulator's figure. | −$139M |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). none recorded

Serious injuries: not known (low / central / high). not sourced

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Sempra 2022 10-K (SEC)](https://www.sec.gov/Archives/edgar/data/92108/000103220823000008/sre-20221231.htm) | total_economic | USD 3,486,000,000 (2022) | Company cost estimate including litigation settlements and penalties |
| [CPUC](https://www.cpuc.ca.gov/news-and-updates/all-news/cpuc-issues-presiding-officer-decision-adopting-settlement-penalizing-socalgas-for-aliso-2023) | settlement_compensation | USD 1,800,000,000 (2022) | Civil settlements; also $461.8M relocation, $71M penalty. |
| [CPUC joint motion](https://docs.cpuc.ca.gov/PublishedDocs/Efile/G000/M498/K053/498053503.PDF) | total_economic | USD 3,300,000,000 (2022) | Utility's tracked costs as of Sept 2022, includes transfers. |
| [California Public Utilities Commission](https://www.cpuc.ca.gov/news-and-updates/all-news/cpuc-issues-presiding-officer-decision-adopting-settlement-penalizing-socalgas-for-aliso-2023) | other | USD 376,500,000 (2022) | The company's cost of lawyers, regulatory and community work. |
