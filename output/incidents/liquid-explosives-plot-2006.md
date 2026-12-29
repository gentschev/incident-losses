# Transatlantic liquid explosives plot

`liquid-explosives-plot-2006` · terrorism_cbrn · started 2006-08-10 · confidence medium

British police arrested a group planning to bomb several transatlantic flights with liquid explosives. Nobody was hurt, but the emergency security rules stopped much UK air travel for a week.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $294M | $588M | $999M |
| Loss to society | $147M | $294M | $500M |
| Loss to those harmed, lives and injuries priced | $294M | $588M | $999M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | UK aviation industry cost: business_interruption | 293.8 | 587.7 | 999.1 | 0.5 | adopted |

### 1. UK aviation industry cost

UK aviation industry cost (Guardian). Low is British Airways alone. High is the standard range for an estimate. Some of this is a cost of the security response and could be classed as mitigation. Trains, later flights and foreign airlines replaced part, so the share is 0.5.

| | Formula | Gives | Stored, GBP of 2006 |
|---|---|---|---|
| low | `ba_cost` | 100,000,000 | 100,000,000 |
| central | `industry_cost` | 200,000,000 | 200,000,000 |
| high | `industry_cost * range_estimate_high` | 340,000,000 | 340,000,000 |

To 2025 US dollars: divide by 0.5435 GBP for a dollar, then multiply by 1.5970 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `ba_cost` | 100,000,000 | GBP | [British Airways, via BBC](http://news.bbc.co.uk/1/hi/business/6112252.stm) “Tough airport security measures brought in after August's terror alert have cost British Airways £100m.” |
| `industry_cost` | 200,000,000 | GBP | [Guardian](https://www.theguardian.com/uk/2008/sep/08/airline.security) “Bomb plot allegations cost UK aviation industry at least £200m” |

Standard values from `data/cost_model.toml`: `range_estimate_high` = 1.7.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| UK aviation industry cost | The industry cost is counted although part is a cost of the security response. | Some of it could be classed as mitigation. No split is available. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). None attributed

Serious injuries: 0 / 0 / 0 (low / central / high). None attributed

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

EVIDENCE ON WHY: mitigation by police and intelligence work before the attack, which is well documented by convictions (not opened here). Airport screening did not stop it. The loss averted was several full airliners; with seven flights, the number usually cited but not sourced here, that is on the order of 1,500 or more deaths. The lasting restriction on liquids is an ongoing mitigation cost with no estimate found.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [British Airways, via BBC](http://news.bbc.co.uk/1/hi/business/6112252.stm) | business_interruption | GBP 100,000,000 (2006) | One airline, including weaker later bookings. Its first estimate was £40M for direct costs only. |
| [Guardian](https://www.theguardian.com/uk/2008/sep/08/airline.security) | business_interruption | GBP 200,000,000 (2006) | UK aviation industry. A floor ("at least"), with no method shown. |
