# Avian influenza H5N2, United States

`avian-influenza-us-2014` · biological · started 2014-12 · confidence medium

Highly pathogenic avian influenza led to the loss of about 50 million laying hens and turkeys and a doubling of wholesale egg prices.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $2.87B | $4.48B | $5.73B |
| Loss to society | $2.43B | $3.75B | $4.49B |
| Loss to those harmed, lives and injuries priced | $2.87B | $4.48B | $5.73B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Turkeys and laying hens lost: property_damage | 1,279.5 | 2,132.5 | 2,132.5 | 1 | adopted |
| 2 | Culling, disposal and cleaning paid by the state: response_cleanup | 706.3 | 882.9 | 1,102.9 | 1 | calculated |
| 3 | Export bans and empty barns: business_interruption | 880.2 | 1,467.0 | 2,499.3 | 0.5 | calculated |
| 4 | Dearer eggs for shoppers: victim_financial_loss | not measured | not measured | not measured | 0 |  |

### 1. Turkeys and laying hens lost

Value of the birds that died or were culled: $530M for turkeys and $1.04B for laying hens (Congressional Research Service). It already contains the eggs that the hens would have laid, so nothing is added for high. Low is the standard range for a published estimate.

| | Formula | Gives | Stored, USD of 2015 |
|---|---|---|---|
| low | `(turkeys + laying_hens) * range_estimate_low` | 942,000,000 | 942,000,000 |
| central | `turkeys + laying_hens` | 1,570,000,000 | 1,570,000,000 |
| high | `turkeys + laying_hens` | 1,570,000,000 | 1,570,000,000 |

To 2025 US dollars: multiply by 1.3583 (US consumer prices).

### 2. Culling, disposal and cleaning paid by the state

Culling, disposal, cleaning and field work paid by the state. The US Department of Agriculture committed nearly $850M, of which just over $200M was indemnity for birds that are already counted. Low and high are the standard range for spending that was booked.

| | Formula | Gives | Stored, USD of 2015 |
|---|---|---|---|
| low | `(federal_total - indemnity) * range_reported_low` | 520,000,000 | 520,000,000 |
| central | `federal_total - indemnity` | 650,000,000 | 650,000,000 |
| high | `(federal_total - indemnity) * range_reported_high` | 812,500,000 | 812,000,000 |

To 2025 US dollars: multiply by 1.3583 (US consumer prices).

### 3. Export bans and empty barns

Export bans and idle barns: what is left of the $3.3B for the whole economy that the US Department of Agriculture quotes, after the birds ($1.57B) and the response ($0.65B). The source gives no method for the $3.3B. Low and high are the standard range for an estimate. Share 0.5: farms without the disease made up part.

| | Formula | Gives | Stored, USD of 2015 |
|---|---|---|---|
| low | `(whole_economy - (turkeys + laying_hens) - (federal_total - indemnity)) * range_estimate_low` | 648,000,000 | 648,000,000 |
| central | `whole_economy - (turkeys + laying_hens) - (federal_total - indemnity)` | 1,080,000,000 | 1,080,000,000 |
| high | `(whole_economy - (turkeys + laying_hens) - (federal_total - indemnity)) * range_estimate_high` | 1,836,000,000 | 1,840,000,000 |

To 2025 US dollars: multiply by 1.3583 (US consumer prices).

### 4. Dearer eggs for shoppers

Shoppers paid more for eggs, whose wholesale price about doubled. The gain went to farms without the disease. No study was read.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `turkeys` | 530,000,000 | USD | [Congressional Research Service, R44114, 2015](https://www.congress.gov/crs-product/R44114) “$530 million for turkeys and $1.04 billion for laying hens” |
| `laying_hens` | 1,040,000,000 | USD | [Congressional Research Service, R44114, 2015](https://www.congress.gov/crs-product/R44114) “$530 million for turkeys and $1.04 billion for laying hens” Includes future laying. |
| `federal_total` | 850,000,000 | USD | [US Department of Agriculture (APHIS), final report 2016](https://www.aphis.usda.gov/sites/default/files/2015-hpai-final-report.pdf) “APHIS obligated nearly $850 million to respond to the 2014–2015 HPAI outbreak” |
| `indemnity` | 200,000,000 | USD | [US Department of Agriculture (APHIS), final report 2016](https://www.aphis.usda.gov/sites/default/files/2015-hpai-final-report.pdf) “all indemnity commitments had been paid, equaling just over $200 million” Taken off because it pays for birds already counted. |
| `whole_economy` | 3,300,000,000 | USD | [US Department of Agriculture (APHIS), final report 2016](https://www.aphis.usda.gov/sites/default/files/2015-hpai-final-report.pdf) “the impact to the U.S. economy is thought to be closer to $3.3 billion” From a trade source, quoted by the report. No method. |

Standard values from `data/cost_model.toml`: `range_estimate_high` = 1.7, `range_estimate_low` = 0.6, `range_reported_high` = 1.25, `range_reported_low` = 0.8.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Export bans and empty barns | The remainder of a published total stands for exports lost and idle barns. | No separate figure was found. | Take off all of the federal money. It would count the indemnity twice. | −$272M |
| Export bans and empty barns | Half is a loss to society. | Farms without the disease made up part. |  |  |
| Dearer eggs for shoppers | Not measured. | No study was read. The gain went to farms without the disease, so the loss to society does not change. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No human cases in the US.

Serious injuries: 0 / 0 / 0 (low / central / high). None.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Higher egg prices moved money from shoppers to farms without the disease. That part is listed as not measured.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [USDA APHIS final report](https://www.aphis.usda.gov/sites/default/files/2015-hpai-final-report.pdf) | total_economic | USD 3,300,000,000 (2015) | Economy-wide estimate from a trade source quoted by CRS, including restocking and lost future production. Of this about $1.6B is the direct loss of birds. |
| [Congressional Research Service R44114](https://www.congress.gov/crs-product/R44114) | direct_damage | USD 1,600,000,000 (2015) | Turkeys $530M and laying hens $1.04B, before clean-up and restocking. |
