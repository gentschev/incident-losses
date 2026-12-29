# Capital One cloud breach

`capital-one-breach-2019` · cyber · started 2019-03 · confidence high

A former cloud engineer used a misconfigured firewall to copy data on credit card applicants and customers.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $137M | $172M | $214M |
| Loss to society | $137M | $172M | $214M |
| Loss to those harmed, lives and injuries priced | $137M | $172M | $214M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Company cost of the breach: response_cleanup | 136.8 | 171.7 | 214.0 | 1 | adopted |

### 1. Company cost of the breach

Incremental expenses that the company booked to the end of 2020, before $73 million of insurance. Insurance moves a cost and does not remove it. The regulator penalty and the class settlement are not in it. Low and high are the standard range for booked costs (0.8 and 1.25 times).

| | Formula | Gives | Stored, USD of 2020 |
|---|---|---|---|
| low | `(company_cost) * range_reported_low` | 110,400,000 | 110,000,000 |
| central | `company_cost` | 138,000,000 | 138,000,000 |
| high | `(company_cost) * range_reported_high` | 172,500,000 | 172,000,000 |

To 2025 US dollars: multiply by 1.2439 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `company_cost` | 138,000,000 | USD | [Capital One 10-K, fiscal 2020](https://www.sec.gov/Archives/edgar/data/927628/000092762821000094/cof-20201231.htm) “To date, we have incurred $138 million of incremental expenses, offset by $73 million of insurance recoveries” Incremental expenses to the end of 2020, before insurance. Without the regulator penalty and the class settlement. |

Standard values from `data/cost_model.toml`: `range_reported_high` = 1.25, `range_reported_low` = 0.8.

## Judgement calls

None recorded beyond the general rules.

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in the sources read.

Serious injuries: 0 / 0 / 0 (low / central / high). No serious injuries reported in the sources read.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

No evidence that the data were used for fraud.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Capital One 10-K, fiscal 2020](https://www.sec.gov/Archives/edgar/data/927628/000092762821000094/cof-20201231.htm) | response_cleanup | USD 138,000,000 (2020) | Customer notices, credit monitoring, technology and legal help. Excludes an $80 million regulator's penalty and a later class settlement. |
