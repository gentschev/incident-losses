# PBF Martinez refinery fire

`martinez-refinery-2025` · industrial · started 2025-02-01 · confidence medium

A contractor crew opened the wrong flange; the fire disabled the refinery for over a year.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $1.25B | $1.33B | $1.59B |
| Loss to society | $1.01B | $1.04B | $1.11B |
| Loss to those harmed, lives and injuries priced | $1.25B | $1.33B | $1.6B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Rebuilding the damaged units: property_damage | 924.0 | 950.0 | 950.0 | 1 | adopted |
| 2 | Refinery owner's lost margin: business_interruption | 330.0 | 379.0 | 644.0 | 0.25 | calculated |

### 1. Rebuilding the damaged units

Company estimate of $924M (Chemical Safety Board) and Marsh's $950M. This is the cost of rebuilding. Nothing is deducted for the age of the units because it is not given, so the value just before the fire was lower.

| | Formula | Gives | Stored, USD of 2025 |
|---|---|---|---|
| low | `property_company` | 924,000,000 | 924,000,000 |
| central | `property_marsh` | 950,000,000 | 950,000,000 |
| high | `property_marsh` | 950,000,000 | 950,000,000 |

To 2025 US dollars: multiply by 1.0000 (US consumer prices).

### 2. Refinery owner's lost margin

Insurance paid by September 2026, $1.25B plus $30M retained by the company, less the property loss of $950M = $330M for lost trade. The first 60 days were not insured, so central adds them at the average loss per insured day (407 days to the middle of May 2026). Low is the insured part alone. High is the standard range for an estimate, because the claim is still open. Share 0.25: other refineries and imports supplied California.

| | Formula | Gives | Stored, USD of 2025 |
|---|---|---|---|
| low | `(insurance_paid+retained-property_marsh)` | 330,000,000 | 330,000,000 |
| central | `(insurance_paid+retained-property_marsh)*(1+uninsured_days/insured_days)` | 378,648,649 | 379,000,000 |
| high | `((insurance_paid+retained-property_marsh)*(1+uninsured_days/insured_days))*range_estimate_high` | 643,702,703 | 644,000,000 |

To 2025 US dollars: multiply by 1.0000 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `property_company` | 924,000,000 | USD | [US Chemical Safety Board, incident reports volume 4, February 2026](https://www.csb.gov/assets/1/6/incident_reports_volume_4_2026-02-18.pdf) “$924 million” The company's estimate. |
| `property_marsh` | 950,000,000 | USD | [Marsh, 100 Largest Losses in the Hydrocarbon Industry, 29th edition](https://assets-usa.mkt.dynamics.com/f8e4c16b-724b-4dd9-ab8b-d4814f7b9f23/digitalassets/docs/a78dd833-1329-f111-8342-7c1e5246c77a) “The actual property damage loss as quantified at the time of occurrence” Original loss value in US dollars of 2025. Covers property, debris removal and clean-up. Leaves out lost trade, injuries and liability. The quote is the definition of the column; the amount stands in the table entry for this accident. |
| `insurance_paid` | 1,250,000,000 | USD | [PBF Energy, third quarter 2026 results](https://investors.pbfenergy.com/news/news-details/2026/PBF-Energy-Announces-Third-Quarter-2026-Results-Declares-Dividend-of-0-325-per-Share/default.aspx) “on an unallocated basis, insurance proceeds totaling $1.25 billion to date” Property and lost trade together, not split by the insurers. |
| `retained` | 30,000,000 | USD | [PBF Energy, third quarter 2026 results](https://investors.pbfenergy.com/news/news-details/2026/PBF-Energy-Announces-Third-Quarter-2026-Results-Declares-Dividend-of-0-325-per-Share/default.aspx) “subject to the company's deductible and retentions totaling $30 million” |
| `uninsured_days` | 60 | days | [PBF Energy, first quarter 2026 results](https://investors.pbfenergy.com/news/news-details/2026/PBF-Energy-Announces-First-Quarter-2026-Results-Declares-Dividend-of-0-275-per-Share-and-Update-on-Restart-of-Martinez-Refinery/default.aspx) “beyond the initial 60-day waiting period” |
| `insured_days` | 407 | days | [PBF Energy, first quarter 2026 results](https://investors.pbfenergy.com/news/news-details/2026/PBF-Energy-Announces-First-Quarter-2026-Results-Declares-Dividend-of-0-275-per-Share-and-Update-on-Restart-of-Martinez-Refinery/default.aspx) “This coverage commenced on April 3, 2025” Counted by us from that day to the middle of May 2026. PBF says that full operations returned in May 2026. |

Standard values from `data/cost_model.toml`: `range_estimate_high` = 1.7.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Rebuilding the damaged units | Deduct nothing for age | The age of the units is not given. The basis says the value just before the fire was lower. | Take off 40 percent, as the low value of other refinery records does | not worked out |
| Refinery owner's lost margin | Take all insurance above the property loss as lost margin | The insurers paid one sum without a split, so the split rests on the property figure. | Use the company's property figure | +$3.83M |
| Refinery owner's lost margin | Count a quarter as a loss to society | Other refineries and imports supplied California. The share is not measured. |  |  |
| the whole record | Leave out higher fuel prices in California | No reason on record. | Add a row for drivers' extra cost, which other refiners gained | not worked out |
| Refinery owner's lost margin | Insurance paid stands in for the lost margin, with the 60 uninsured days added at the same daily loss | No figure from the owner was found. The whole refinery stood still in the first weeks, so their daily loss was probably higher. | Count only the insured part *Disputed:* A reviewer would keep the insurance as evidence of the firm's own loss only, and adjust openly for fuel that others supplied. | −$48.6M |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). none

Serious injuries: 1 / 4 / 6 (low / central / high). Six workers were hurt and four were taken into hospital, three of them for one night (press reports, February 2025).

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [US Chemical Safety Board incident report](https://www.csb.gov/assets/1/6/incident_reports_volume_4_2026-02-18.pdf) | direct_damage | USD 924,000,000 (2025) | Company property damage estimate |
| [PBF Energy 10-Q (SEC)](https://www.sec.gov/Archives/edgar/data/1534504/000153450426000030/R11.htm) | insured | USD 1,250,000,000 (2026) | Cumulative net insurance proceeds (property plus business interruption) |
| [Marsh, 100 Largest Losses in the Hydrocarbon Industry, 29th edition](https://assets-usa.mkt.dynamics.com/f8e4c16b-724b-4dd9-ab8b-d4814f7b9f23/digitalassets/docs/a78dd833-1329-f111-8342-7c1e5246c77a) | direct_damage | USD 950,000,000 (2025) | Property damage, debris removal and clean-up only; original loss US$950M; excludes business interruption, deaths, liability |
