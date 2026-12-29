# West Fertilizer explosion

`west-fertilizer-2013` · industrial · started 2013-04-17 · confidence high

A fire at a fertiliser retailer detonated ammonium nitrate, wrecking much of a small town.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $151M | $372M | $507M |
| Loss to society | $151M | $372M | $507M |
| Loss to those harmed, lives and injuries priced | $190M | $472M | $1.11B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Damage to homes, schools and the plant: property_damage | 138.2 | 317.9 | 345.5 | 1 | adopted |
| 2 | Emergency aid and investigations: response_cleanup | 8.6 | 22.4 | 56.0 | 1 | adjusted |
| 3 | Payments to victims: death_injury_compensation (beside the loss, not added) | 40.2 | 127.4 | 319.3 | 0 | assumed |
| 4 | Legal cost of the victims' claims: legal_admin | 4.0 | 31.9 | 105.2 | 1 | calculated |

### 1. Damage to homes, schools and the plant

Insurance-related losses of about $230M (Chemical Safety Board, 2016). High is the Board's figure of nearly $250M for all losses. Low is the Board's earlier statement that damage outside the plant exceeded $100M. The amounts may include some lost trade and medical claims.

| | Formula | Gives | Stored, USD of 2013 |
|---|---|---|---|
| low | `first_estimate` | 100,000,000 | 100,000,000 |
| central | `insured_losses` | 230,000,000 | 230,000,000 |
| high | `all_losses` | 250,000,000 | 250,000,000 |

To 2025 US dollars: multiply by 1.3820 (US consumer prices).

### 2. Emergency aid and investigations

Federal aid of more than $6.2M (Chemical Safety Board), which is also the low value, plus an allowance of $10M for firefighting, the federal investigations and state costs, for which no figure was found. The other $9M of federal aid was loans to rebuild property, so it is not added. High is the standard range for an assumption.

| | Formula | Gives | Stored, USD of 2013 |
|---|---|---|---|
| low | `fema_aid` | 6,200,000 | 6,200,000 |
| central | `fema_aid+other_response` | 16,200,000 | 16,200,000 |
| high | `(fema_aid+other_response)*range_allowance_high` | 40,500,000 | 40,500,000 |

To 2025 US dollars: multiply by 1.3820 (US consumer prices).

### 3. Payments to victims

Settlements with victims are confidential. 15 deaths at $2M = $30M, plus 260 injured at $250,000 on average = $65M. Both amounts are our assumptions. Low is the deaths alone, high is the standard range for an assumption. The seller carried only $1M of liability insurance; makers of the fertiliser paid the rest.

| | Formula | Gives | Stored, USD of 2016 |
|---|---|---|---|
| low | `deaths*pay_per_death` | 30,000,000 | 30,000,000 |
| central | `deaths*pay_per_death+injured*pay_per_injured` | 95,000,000 | 95,000,000 |
| high | `(deaths*pay_per_death+injured*pay_per_injured)*range_allowance_high` | 237,500,000 | 238,000,000 |

To 2025 US dollars: multiply by 1.3414 (US consumer prices).

### 4. Legal cost of the victims' claims

Rule of this data set: 25 percent (10 to 33 percent) of the payments to victims, which are themselves assumed ($95M, range $30M to $238M).

| | Formula | Gives | Stored, USD of 2016 |
|---|---|---|---|
| low | `deaths*pay_per_death*legal_injury_low` | 3,000,000 | 3,000,000 |
| central | `(deaths*pay_per_death+injured*pay_per_injured)*legal_injury_central` | 23,750,000 | 23,800,000 |
| high | `(deaths*pay_per_death+injured*pay_per_injured)*range_allowance_high*legal_injury_high` | 78,375,000 | 78,400,000 |

To 2025 US dollars: multiply by 1.3414 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `insured_losses` | 230,000,000 | USD | [US Chemical Safety Board, final report, 2016](https://www.csb.gov/assets/1/6/west_fertilizer_final_report_for_website_021216.pdf) “$230 million” Insurance-related losses. |
| `all_losses` | 250,000,000 | USD | [US Chemical Safety Board, final report, 2016](https://www.csb.gov/assets/1/6/west_fertilizer_final_report_for_website_021216.pdf) “all losses related to the fire and explosion totaled nearly $250 million” |
| `fema_aid` | 6,200,000 | USD | [US Chemical Safety Board, final report, 2016](https://www.csb.gov/assets/1/6/west_fertilizer_final_report_for_website_021216.pdf) “more than $6.2 million in FEMA Public Assistance funding” |
| `deaths` | 15 | people | [KXXV, 2018](https://www.kxxv.com/story/37341405/city-of-west-approves-nearly-105m-settlement-in-west-explosion) “the explosion killed 15 people” The Chemical Safety Board gives the same number. |
| `pay_per_death` | 2,000,000 | USD | **Our judgement.** Settlements with victims are confidential. $2 million for each death is our assumption. |
| `first_estimate` | 100,000,000 | USD | [US Chemical Safety Board, 15 January 2016](https://www.csb.gov/chemical-safety-board-to-convene-january-28-public-meeting-at-6-pm-cdt-in-waco-texas-to-release-final-report-and-safety-recommendations-resulting-from-west-fertilizer-investigation) “Offsite damage was estimated to exceed $100 million” Damage outside the plant only. |
| `injured` | 260 | people | [US Chemical Safety Board, final report, 2016](https://www.csb.gov/assets/1/6/west_fertilizer_final_report_for_website_021216.pdf) “15 Fatalities, More Than 260 Injured” Slight injuries included. |
| `other_response` | 10,000,000 | USD | **Our judgement.** Allowance. Firefighting, the federal investigations and state costs. A round number, about a sixth of what the company spent on the response to the San Bruno pipeline explosion in this data set, because the fire burned out within a day and there was no pipeline system to check. |
| `pay_per_injured` | 250,000 | USD | **Our judgement.** Average for all injured. Settlements are confidential, so this is our assumption. |

Standard values from `data/cost_model.toml`: `legal_injury_central` = 0.25, `legal_injury_high` = 0.33, `legal_injury_low` = 0.1, `range_allowance_high` = 2.5.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Damage to homes, schools and the plant | Use the insured losses for the central value | The Chemical Safety Board gives them. They may include some lost trade and medical claims. | Use all losses | +$27.6M |
| Payments to victims | Build the payments from assumed amounts per person | The settlements are confidential. The seller carried only $1 million of liability insurance, and the makers of the fertiliser paid the rest. | Count the deaths alone | −$87.2M |

## Lives and injuries

Deaths: 15 / 15 / 15 (low / central / high). CSB

Serious injuries: 50 / 60 / 260 (low / central / high). Almost a quarter of 252 patients were admitted to hospital, about 60 (Metzger and co-authors, 2016). High is all injured.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [US Chemical Safety Board](https://www.csb.gov/assets/1/6/west_fertilizer_final_report_for_website_021216.pdf) | insured | USD 230,000,000 (2013) | Insurance-related losses; firm carried only US$1M liability |
| [US Chemical Safety Board](https://www.csb.gov/assets/1/6/west_fertilizer_final_report_for_website_021216.pdf) | response_cleanup | USD 6,200,000 (2013) | FEMA public assistance only. |
| [KXXV](https://www.kxxv.com/story/37341405/city-of-west-approves-nearly-105m-settlement-in-west-explosion) | settlement_compensation | USD 10,443,000 (2018) | City's own uninsured damage, not victims; settled with fertiliser makers. Price year assumed. |
