# AWS us-east-1 outage

`aws-us-east-1-outage-2025` · software_it · started 2025-10-20 · confidence medium

A DNS automation failure in AWS us-east-1 disrupted thousands of services for most of a day.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $345M | $575M | $978M |
| Loss to society | $172M | $288M | $489M |
| Loss to those harmed, lives and injuries priced | $345M | $575M | $978M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Direct loss to companies: business_interruption | 345.0 | 575.0 | 978.0 | 0.5 | adopted |

### 1. Direct loss to companies

Parametrix estimate of direct loss to US companies, $500 million to $650 million; central is the middle. Firms outside the US are not in it, and work caught up the same day is not taken off. Part of the sales and work was made up later, so the share is 0.5. Low and high are the standard range for an estimate.

| | Formula | Gives | Stored, USD of 2025 |
|---|---|---|---|
| low | `mean(parametrix_low, parametrix_high) * range_estimate_low` | 345,000,000 | 345,000,000 |
| central | `mean(parametrix_low, parametrix_high)` | 575,000,000 | 575,000,000 |
| high | `mean(parametrix_low, parametrix_high) * range_estimate_high` | 977,500,000 | 978,000,000 |

To 2025 US dollars: multiply by 1.0000 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `parametrix_low` | 500,000,000 | USD | [Parametrix](https://www.parametrixinsurance.com/blog/aws-us-east-1-outage-what-parametrix-monitored-in-real-time) “between $500 million and $650 million” |
| `parametrix_high` | 650,000,000 | USD | [Parametrix](https://www.parametrixinsurance.com/blog/aws-us-east-1-outage-what-parametrix-monitored-in-real-time) “between $500 million and $650 million” |

Standard values from `data/cost_model.toml`: `range_estimate_high` = 1.7, `range_estimate_low` = 0.6.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Direct loss to companies | Half is a loss to society. | Part of the sales and work was made up later. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in sources opened.

Serious injuries: 0 / 0 / 0 (low / central / high). None reported in sources opened.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Parametrix](https://www.parametrixinsurance.com/blog/aws-us-east-1-outage-what-parametrix-monitored-in-real-time) | business_interruption | USD 500,000,000 to 650,000,000 (2025) | US companies only |
| [CyberCube](https://www.cybcube.com/news/insurance-loss-estimate-for-aws-amazonk-outage) | insured | USD 38,000,000 to 581,000,000 (2025) | Insured |
