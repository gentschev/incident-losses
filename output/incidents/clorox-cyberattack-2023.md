# Clorox cyberattack

`clorox-cyberattack-2023` · cyber · started 2023-08-11 · confidence medium

An intruder forced Clorox to take orders by hand for weeks, leaving shops short of its products.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $129M | $191M | $415M |
| Loss to society | $69.9M | $93.1M | $161M |
| Loss to those harmed, lives and injuries priced | $129M | $191M | $415M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Investigation and repair costs: response_cleanup | 50.3 | 60.6 | 75.7 | 1 | calculated |
| 2 | Lost margin on lost sales: business_interruption | 78.4 | 130.3 | 339.7 | 0.25 | calculated |

### 1. Investigation and repair costs

$29 million net plus $30 million of insurance (Clorox 10-K, fiscal 2024). Low is the $49 million of remedial costs in the company's claim against its contractor. High adds a quarter, the standard for booked costs.

| | Formula | Gives | Stored, USD of 2024 |
|---|---|---|---|
| low | `claim_remedial` | 49,000,000 | 49,000,000 |
| central | `net_cost + insured` | 59,000,000 | 59,000,000 |
| high | `(net_cost + insured) * range_reported_high` | 73,750,000 | 73,800,000 |

To 2025 US dollars: multiply by 1.0263 (US consumer prices).

### 2. Lost margin on lost sales

Net sales for the year fell $296 million, mainly because of the attack. Gross margin 43.0 percent (Clorox 10-K, fiscal 2024) gives $127 million. Low takes off 40 percent, the standard for an estimate, because part of the fall had other causes. High is what Clorox claims from its contractor Cognizant for business interruption: $380 million in all less $49 million of remedial costs. Rivals' products were on the shelves, so the share is 0.25.

| | Formula | Gives | Stored, USD of 2024 |
|---|---|---|---|
| low | `sales_fall * gross_margin * range_estimate_low` | 76,368,000 | 76,400,000 |
| central | `sales_fall * gross_margin` | 127,280,000 | 127,000,000 |
| high | `claim_total - claim_remedial` | 331,000,000 | 331,000,000 |

To 2025 US dollars: multiply by 1.0263 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `net_cost` | 29,000,000 | USD | [Clorox 10-K, fiscal 2024](https://www.sec.gov/Archives/edgar/data/21076/000002107624000030/clx-20240630_d2.htm) “The Company also incurred incremental costs, net of insurance recoveries, of approximately $29 in fiscal year 2024” Net of insurance, fiscal 2024. |
| `insured` | 30,000,000 | USD | [Clorox 10-K, fiscal 2024](https://www.sec.gov/Archives/edgar/data/21076/000002107624000030/clx-20240630_d2.htm) Insurance recoveries. |
| `sales_fall` | 296,000,000 | USD | [Clorox 10-K, fiscal 2024](https://www.sec.gov/Archives/edgar/data/21076/000002107624000030/clx-20240630_d2.htm) Fall in net sales for the year, mainly because of the attack. |
| `gross_margin` | 0.43 | share | [Clorox 10-K, fiscal 2024](https://www.sec.gov/Archives/edgar/data/21076/000002107624000030/clx-20240630_d2.htm) “Gross margin increased by 360 basis points to 43.0% in fiscal year 2024” |
| `claim_total` | 380,000,000 | USD | [The Clorox Company v. Cognizant, complaint, July 2025](https://files.lbr.cloud/public/2025-07/clorox-versus-cognizant-complaint.pdf) “The Cyberattack caused Clorox approximately $380 million in damages, including over $49 million in remedial costs alone” The claimant's figure, untested. |
| `claim_remedial` | 49,000,000 | USD | [The Clorox Company v. Cognizant, complaint, July 2025](https://files.lbr.cloud/public/2025-07/clorox-versus-cognizant-complaint.pdf) “including over $49 million in remedial costs alone” |

Standard values from `data/cost_model.toml`: `range_estimate_low` = 0.6, `range_reported_high` = 1.25.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Lost margin on lost sales | The fall in the year's sales is used, not the larger fall in the first quarter. | Customers restocked later in the year. | Use the company's claim against its contractor. | +$209M |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in the sources read.

Serious injuries: 0 / 0 / 0 (low / central / high). No serious injuries reported in the sources read.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Net sales fell far more in the first quarter, but customers restocked later in the year.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Clorox 10-K, fiscal 2024](https://www.sec.gov/Archives/edgar/data/21076/000002107624000030/clx-20240630_d2.htm) | response_cleanup | USD 29,000,000 (2024) | Costs net of $30 million of insurance, so $59 million gross. Excludes lost sales. |
| [The Clorox Company v. Cognizant, complaint, July 2025](https://files.lbr.cloud/public/2025-07/clorox-versus-cognizant-complaint.pdf) | total_economic | USD 380,000,000 (2024) | The claimant's own figure in a lawsuit against its contractor. Not tested in court. |
