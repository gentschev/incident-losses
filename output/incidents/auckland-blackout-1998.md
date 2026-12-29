# Auckland CBD power crisis

`auckland-blackout-1998` · power_infrastructure · started 1998-02-20 · confidence low

Four supply cables failed and the central business district lacked supply for five weeks.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $215M | $347M | $486M |
| Loss to society | $215M | $347M | $486M |
| Loss to those harmed, lives and injuries priced | $215M | $347M | $486M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Utility cost of restoring supply: response_cleanup | 108.9 | 135.3 | 169.1 | 1 | adopted |
| 2 | Lost national output: output_loss | 105.7 | 211.4 | 317.1 | 1 | calculated |

### 1. Utility cost of restoring supply

The power company's cost of restoring supply, NZ$128.3 million, from a published study (OSTI database record). Low and high are the standard range for booked costs (0.8 and 1.25 times).

| | Formula | Gives | Stored, NZD of 1998 |
|---|---|---|---|
| low | `(utility_cost) * range_reported_low` | 102,640,000 | 103,000,000 |
| central | `utility_cost` | 128,300,000 | 128,000,000 |
| high | `(utility_cost) * range_reported_high` | 160,375,000 | 160,000,000 |

To 2025 US dollars: divide by 1.868 NZD for a dollar, then multiply by 1.9750 (US consumer prices).

### 2. Lost national output

National Hazardscape Report (New Zealand government, 2007): long-term effect of 0.1 to 0.3 percent of national output, on output of about NZ$100 billion. The report does not say how it was estimated. Many firms moved offices, which the national figure already allows for.

| | Formula | Gives | Stored, NZD of 1998 |
|---|---|---|---|
| low | `share_low * gdp` | 100,000,000 | 100,000,000 |
| central | `mean(share_low, share_high) * gdp` | 200,000,000 | 200,000,000 |
| high | `share_high * gdp` | 300,000,000 | 300,000,000 |

To 2025 US dollars: divide by 1.868 NZD for a dollar, then multiply by 1.9750 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `utility_cost` | 128,300,000 | NZD | [OSTI record of study](https://www.osti.gov/etdeweb/biblio/301605) “and caused a five weeks lasting blackout. This failure has caused costs of 128.3 Mio NZ Dollar for the affected” Cost to Mercury Energy only. |
| `share_low` | 0.001 | share of GDP | [New Zealand National Hazardscape Report 2007](https://www.civildefence.govt.nz/assets/Uploads/documents/publications/national-hazardscape/national-hazardscape-report-sept-2007-complete.pdf) “estimated at 0.1-0.3 per cent of GDP” The report does not say how it was estimated. |
| `share_high` | 0.003 | share of GDP | [New Zealand National Hazardscape Report 2007](https://www.civildefence.govt.nz/assets/Uploads/documents/publications/national-hazardscape/national-hazardscape-report-sept-2007-complete.pdf) “estimated at 0.1-0.3 per cent of GDP” |
| `gdp` | 100,000,000,000 | NZD | **Our judgement.** National output of New Zealand in 1998, rounded. |

Standard values from `data/cost_model.toml`: `range_reported_high` = 1.25, `range_reported_low` = 0.8.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Lost national output | The national figure is used without a further deduction for firms that moved. | Many firms moved offices, which the national figure already allows for. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). none reported

Serious injuries: not known (low / central / high). not sourced

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [OSTI record of study](https://www.osti.gov/etdeweb/biblio/301605) | direct_damage | NZD 128,300,000 (1998) | Cost to the utility Mercury Energy only; excludes business losses. |
| [New Zealand National Hazardscape Report](https://www.civildefence.govt.nz/assets/Uploads/documents/publications/national-hazardscape/national-hazardscape-report-sept-2007-complete.pdf) | gdp_output | NZD 200,000,000 (1998) | Share of national output, converted here at about NZ$100 billion a year. |
