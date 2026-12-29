# Gatwick drone disruption

`gatwick-drone-2018` · transport · started 2018-12-19 · confidence low

Reported drone sightings closed the runway for about 33 hours; no perpetrator found.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $51.3M | $85.5M | $145M |
| Loss to society | $51.3M | $85.5M | $145M |
| Loss to those harmed, lives and injuries priced | $51.3M | $85.5M | $145M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Airline and passenger care costs: business_interruption | 51.3 | 85.5 | 145.4 | 1 | adopted |
| 2 | Passengers' time, no figure: time_loss (beside the loss, not added) | not measured | not measured | not measured | not known |  |

### 1. Airline and passenger care costs

Press figure of £50 million for all airlines, scaled up from easyJet, which reported £15 million: £5 million of lost revenue and £10 million for care of passengers. Most of it is extra cost that nobody could avoid, so the share is 1. Low and high are the standard range for an estimate (0.6 and 1.7 times).

| | Formula | Gives | Stored, GBP of 2018 |
|---|---|---|---|
| low | `(press_total) * range_estimate_low` | 30,000,000 | 30,000,000 |
| central | `press_total` | 50,000,000 | 50,000,000 |
| high | `(press_total) * range_estimate_high` | 85,000,000 | 85,000,000 |

To 2025 US dollars: divide by 0.7495 GBP for a dollar, then multiply by 1.2821 (US consumer prices).

### 2. Passengers' time, no figure

Time of the passengers whose flights were stopped for about 33 hours. No figure was found.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `press_total` | 50,000,000 | GBP | [Independent, 2019](https://www.independent.co.uk/travel/news-and-advice/gatwick-drone-airport-cost-easyjet-runway-security-passenger-cancellation-a8739841.html) “Gatwick drone disruption cost over £50m” Extrapolated from easyJet. |

Standard values from `data/cost_model.toml`: `range_estimate_high` = 1.7, `range_estimate_low` = 0.6.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Airline and passenger care costs | The press figure scaled up from easyJet is used and counted fully as a loss to society. | Most of it is extra cost nobody could avoid. easyJet alone reported £15M. | Count easyJet only. | not worked out |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). none

Serious injuries: 0 / 0 / 0 (low / central / high). Set to 0: flights were stopped and nobody was hurt.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [easyJet trading update](https://s203.q4cdn.com/522538739/files/doc_financials/2019/q1/q1-fy19-trading-update.pdf) | business_interruption | GBP 15,000,000 (2018) | One airline: £5M revenue plus £10M welfare cost. |
| [Independent](https://www.independent.co.uk/travel/news-and-advice/gatwick-drone-airport-cost-easyjet-runway-security-passenger-cancellation-a8739841.html) | total_economic | GBP 50,000,000 (2018) | Extrapolated from easyJet. |
