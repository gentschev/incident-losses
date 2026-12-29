# Rogers network outage

`rogers-outage-2022` · software_it · started 2022-07-08 · confidence low

A network upgrade error cut Rogers wireless and internet service nationwide for most of a day or more, including some emergency calling.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $72M | $120M | $204M |
| Loss to society | $72M | $120M | $204M |
| Loss to those harmed, lives and injuries priced | $72M | $120M | $204M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Lost value of connection: output_loss | 72.0 | 120.0 | 203.7 | 1 | adopted |

### 1. Lost value of connection

City of Toronto report. It is an assumed value of lost connection, not a measured fall in output. Card payments were also down that day, and no figure for that was found. Low and high are the standard range for an estimate.

| | Formula | Gives | Stored, CAD of 2022 |
|---|---|---|---|
| low | `toronto_loss * range_estimate_low` | 85,200,000 | 85,200,000 |
| central | `toronto_loss` | 142,000,000 | 142,000,000 |
| high | `toronto_loss * range_estimate_high` | 241,400,000 | 241,000,000 |

To 2025 US dollars: divide by 1.302 CAD for a dollar, then multiply by 1.1001 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `toronto_loss` | 142,000,000 | CAD | [City of Toronto report](https://www.toronto.ca/legdocs/mmis/2023/ex/bgrd/backgroundfile-239381.pdf) “approximately $142 million” |

Standard values from `data/cost_model.toml`: `range_estimate_high` = 1.7, `range_estimate_low` = 0.6.

## Judgement calls

None recorded beyond the general rules.

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in sources opened.

Serious injuries: 0 / 0 / 0 (low / central / high). None reported in sources opened.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [City of Toronto report](https://www.toronto.ca/legdocs/mmis/2023/ex/bgrd/backgroundfile-239381.pdf) | total_economic | CAD 142,000,000 (2022) | Modelled cost to the Canadian economy (NetBlocks-based) |
| [Rogers MD&A](https://www.sec.gov/Archives/edgar/data/733099/000073309922000012/rci-06302022xexhibit991.htm) | settlement_compensation | CAD 150,000,000 (2022) | Customer credits, a transfer |
