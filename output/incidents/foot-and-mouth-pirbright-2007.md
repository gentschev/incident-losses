# Foot-and-mouth leak from Pirbright laboratories

`foot-and-mouth-pirbright-2007` · biological · started 2007-08-03 · confidence high

Live virus from a vaccine and research site leaked from drains, was carried by vehicles and infected nearby farms.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $303M | $457M | $649M |
| Loss to society | $210M | $301M | $416M |
| Loss to those harmed, lives and injuries priced | $303M | $457M | $649M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Response of the state: response_cleanup | 116.8 | 146.0 | 182.7 | 1 | adopted |
| 2 | Bans on movement and export: business_interruption | 186.4 | 310.7 | 466.0 | 0.5 | adopted |

### 1. Response of the state

Cost of the response to the state, GBP 47M (Anderson review, from Defra). Low and high are the standard range for spending that was booked.

| | Formula | Gives | Stored, GBP of 2007 |
|---|---|---|---|
| low | `state_cost * range_reported_low` | 37,600,000 | 37,600,000 |
| central | `state_cost` | 47,000,000 | 47,000,000 |
| high | `state_cost * range_reported_high` | 58,750,000 | 58,800,000 |

To 2025 US dollars: divide by 0.4998 GBP for a dollar, then multiply by 1.5527 (US consumer prices).

### 2. Bans on movement and export

Loss of the livestock industry from bans on movement and export, GBP 100M (Anderson review, from Defra). High allows for the wider economy, which the review did not assess. Low is the standard range for a published estimate. Share 0.5: much of the stock was sold later or at home for less.

| | Formula | Gives | Stored, GBP of 2007 |
|---|---|---|---|
| low | `industry_loss * range_estimate_low` | 60,000,000 | 60,000,000 |
| central | `industry_loss` | 100,000,000 | 100,000,000 |
| high | `trade_high` | 150,000,000 | 150,000,000 |

To 2025 US dollars: divide by 0.4998 GBP for a dollar, then multiply by 1.5527 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `state_cost` | 47,000,000 | GBP | [Anderson review (HC 312), 2008, figures of the environment department](https://assets.publishing.service.gov.uk/media/5a7c7289e5274a5255bceb57/0312.pdf) “estimated at £47 million) and to the British livestock industry (£100 million)” |
| `industry_loss` | 100,000,000 | GBP | [Anderson review (HC 312), 2008, figures of the environment department](https://assets.publishing.service.gov.uk/media/5a7c7289e5274a5255bceb57/0312.pdf) “estimated at £47 million) and to the British livestock industry (£100 million)” Leaves out the wider economy, which was not assessed. |
| `trade_high` | 150,000,000 | GBP | **Our judgement.** Allows for the wider economy, which the review did not assess. The size is ours. |

Standard values from `data/cost_model.toml`: `range_estimate_low` = 0.6, `range_reported_high` = 1.25, `range_reported_low` = 0.8.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Bans on movement and export | Half is a loss to society. | Much of the stock was sold later or at home for less. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No human deaths.

Serious injuries: 0 / 0 / 0 (low / central / high). None.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

About 2,160 animals were culled, so nearly all of the loss came from trade and movement restrictions.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Anderson review (HC 312), Defra figures](https://assets.publishing.service.gov.uk/media/5a7c7289e5274a5255bceb57/0312.pdf) | total_economic | GBP 147,000,000 (2007) | £47M cost to the department plus £100M to the livestock industry. Excludes the wider economy, which the review says was not assessed. |
