# Ali Enterprises garment factory fire

`ali-enterprises-2012` · industrial · started 2012-09-11 · confidence low

A fire in a factory with blocked exits killed more than 250 workers.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $3.21M | $13.5M | $32.3M |
| Loss to society | $1.8M | $9.24M | $18.3M |
| Loss to those harmed, lives and injuries priced | $544M | $1.34B | $3.8B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Damage to the factory and stock: property_damage | 1.2 | 7.5 | 12.8 | 1 | adjusted |
| 2 | Lost margin on garment sales: business_interruption | 1.9 | 5.6 | 18.8 | 0.25 | calculated |
| 3 | Firefighting, identification and inquiries: response_cleanup | 0.1 | 0.3 | 0.8 | 1 | assumed |
| 4 | Compensation to families: death_injury_compensation (beside the loss, not added) | 6.9 | 8.9 | 8.9 | 0 | adopted |

### 1. Damage to the factory and stock

Owners told police that the loss was over Rs 500M besides lives. Low is the Rs 80M that insurers expected to pay on an underinsured plant. High is the standard range for an estimate, because the owners said more than this amount.

| | Formula | Gives | Stored, PKR of 2012 |
|---|---|---|---|
| low | `insurer_payment` | 80,000,000 | 80,000,000 |
| central | `owners_loss` | 500,000,000 | 500,000,000 |
| high | `(owners_loss)*range_estimate_high` | 850,000,000 | 850,000,000 |

To 2025 US dollars: divide by 93.4 PKR for a dollar, then multiply by 1.4022 (US consumer prices).

### 2. Lost margin on garment sales

Three months of Rs 5bn annual sales = Rs 1.25bn, at 30 percent margin (default for manufacturing) = Rs 375M. The length is a judgement. Low is one month. High is the gross sales of three months. Share 0.25: other garment makers could take the orders at once.

| | Formula | Gives | Stored, PKR of 2012 |
|---|---|---|---|
| low | `annual_sales*months_low/12*margin_manufacturing` | 125,000,000 | 125,000,000 |
| central | `annual_sales*months_lost/12*margin_manufacturing` | 375,000,000 | 375,000,000 |
| high | `annual_sales*months_lost/12` | 1,250,000,000 | 1,250,000,000 |

To 2025 US dollars: divide by 93.4 PKR for a dollar, then multiply by 1.4022 (US consumer prices).

### 3. Firefighting, identification and inquiries

DNA tests for 259 victims at about Rs 25,000 each = Rs 6.5M, plus an allowance of Rs 15M for two days of firefighting and recovery and for the inquiries. No published total was found. Low and high are the standard range for an assumption.

| | Formula | Gives | Stored, PKR of 2012 |
|---|---|---|---|
| low | `(victims_tested*dna_test+response_rest)*range_allowance_low` | 8,590,000 | 8,590,000 |
| central | `victims_tested*dna_test+response_rest` | 21,475,000 | 21,500,000 |
| high | `(victims_tested*dna_test+response_rest)*range_allowance_high` | 53,687,500 | 53,700,000 |

To 2025 US dollars: divide by 93.4 PKR for a dollar, then multiply by 1.4022 (US consumer prices).

### 4. Compensation to families

Compensation and the loss-of-income calculation behind it.

| | Formula | Gives | Stored, USD of 2016 |
|---|---|---|---|
| low | `compensation_kik` | 5,150,000 | 5,150,000 |
| central | `compensation_income` | 6,600,000 | 6,600,000 |
| high | `compensation_income` | 6,600,000 | 6,600,000 |

To 2025 US dollars: multiply by 1.3414 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `insurer_payment` | 80,000,000 | PKR | [Express Tribune, 15 September 2012](https://tribune.com.pk/story/437032/garment-factory-karachi-factory-partially-insured-with-reliance) “Only Rs80 million will be paid to the owners for the destruction of their property” The plant was underinsured. |
| `owners_loss` | 500,000,000 | PKR | [Express News, owners' statement to police, September 2012](https://www.express.pk/story/24554/far-brygyd-ky-ghyr-mamwly-takhyr-se-ag-pyly-bynk-akawnts-mnjmd-krne-kyle-astyt-bynk-kw-kht-24554) “انسانی جانوں کے علاوہ 50 کروڑ سے زائد کا نقصان ہوا” More than Rs 500 million besides lives. |
| `annual_sales` | 5,000,000,000 | PKR | [Express Tribune, September 2012](https://tribune.com.pk/story/438777/factory-inferno-ali-enterprises%e2%80%99-assets-frozen-on-sbp-orders) “had annual sales of around Rs5 billion” Statement of the chairman of the local industry association. |
| `months_lost` | 3 | months | **Our judgement.** The length is a judgement. Our assumption, without a source. |
| `compensation_kik` | 5,150,000 | USD | [International Labour Organization, 2018](https://www.ilo.org/resource/news/victims-2012-ali-enterprises-factory-fire-receive-additional-compensation) “US$ 5.15 million additional compensation package financed by German retailer KiK Textilien” |
| `compensation_income` | 6,600,000 | USD | [Clean Clothes Campaign, 2016](https://cleanclothes.org/news/2016/statement-ali-enterprises) “amounts to US$6.6 million” Calculated loss of income of the families. |
| `months_low` | 1 | months | **Our judgement.** Shortest time in which other plants of the owners or their suppliers could take over the orders. Our choice. |
| `victims_tested` | 259 | people | [Asian Human Rights Commission, 2014](http://www.humanrights.asia/news/forwarded-news/AHRC-FST-068-2014/) “caused the deaths of 259 workers and serious injuries to 55 more” One test for each of the dead, as in the research notes. |
| `dna_test` | 25,000 | PKR | **Our judgement.** About Rs 25,000 for each test. From the research notes; no page was kept. |
| `response_rest` | 15,000,000 | PKR | **Our judgement.** Allowance. Two days of firefighting and recovery, and the inquiries. A round number, about twice the cost of the DNA tests, because no published total was found. |

Standard values from `data/cost_model.toml`: `margin_manufacturing` = 0.3, `range_allowance_high` = 2.5, `range_allowance_low` = 0.4, `range_estimate_high` = 1.7.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Damage to the factory and stock | Use the owners' statement to police | It is the only figure for the whole loss. The insurers' payment is on an underinsured plant and is used for the low value. | Use the insurers' payment | −$6.31M |
| Lost margin on garment sales | Count three months of lost sales, a quarter of it lost to society | The length is a judgement. Other garment makers could take the orders at once. | Count all sales until the owners could rebuild | not worked out |

## Lives and injuries

Deaths: 255 / 259 / 260 (low / central / high). ILO: more than 255

Serious injuries: 57 / 57 / 57 (low / central / high). ILO

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Unit prices used in the build-up: https://tribune.com.pk/story/438777/factory-inferno-ali-enterprises%e2%80%99-assets-frozen-on-sbp-orders.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Clean Clothes Campaign](https://cleanclothes.org/news/2016/statement-ali-enterprises) | settlement_compensation | USD 6,600,000 (2016) | Calculated loss of income |
| [Express News (owners' statement to police)](https://www.express.pk/story/24554/far-brygyd-ky-ghyr-mamwly-takhyr-se-ag-pyly-bynk-akawnts-mnjmd-krne-kyle-astyt-bynk-kw-kht-24554) | direct_damage | PKR 500,000,000 (2012) | More than Rs 500M (50 crore) besides lives. |
| [Express Tribune](https://tribune.com.pk/story/437032/garment-factory-karachi-factory-partially-insured-with-reliance) | insured | PKR 80,000,000 (2012) | Insurance expected for plant and machinery; the plant was heavily underinsured. |
