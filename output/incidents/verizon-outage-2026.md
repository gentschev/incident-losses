# Verizon wireless outage

`verizon-outage-2026` · software_it · started 2026-01-14 · confidence low

A software issue cut Verizon mobile service for about ten hours.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $290M | $483M | $822M |
| Loss to society | $290M | $483M | $822M |
| Loss to those harmed, lives and injuries priced | $290M | $483M | $822M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Lost value of mobile service: output_loss | 290.0 | 483.3 | 821.6 | 1 | adopted |

### 1. Lost value of mobile service

Forrester estimates about $500 million for the US economy. It assumes a value per user; output was not measured. Customer credits are transfers and are left out. Its separate figure of up to $1.5 billion is a possible effect on Verizon itself and is not used. Low and high are the standard range for an estimate.

| | Formula | Gives | Stored, USD of 2026 |
|---|---|---|---|
| low | `forrester_loss * range_estimate_low` | 300,000,000 | 300,000,000 |
| central | `forrester_loss` | 500,000,000 | 500,000,000 |
| high | `forrester_loss * range_estimate_high` | 850,000,000 | 850,000,000 |

To 2025 US dollars: multiply by 0.9666 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `forrester_loss` | 500,000,000 | USD | [Forrester](https://www.forrester.com/blogs/verizon-outage-reignites-reliability-concerns/) “we estimate the total impact on the US economy to be about $500 million” |

Standard values from `data/cost_model.toml`: `range_estimate_high` = 1.7, `range_estimate_low` = 0.6.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Lost value of mobile service | Customer credits are left out. | They are transfers. |  |  |
| Lost value of mobile service | Forrester's figure for the economy is adopted. | It is the only estimate found of what customers lost. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in sources opened.

Serious injuries: 0 / 0 / 0 (low / central / high). None reported in sources opened.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Forrester](https://www.forrester.com/blogs/verizon-outage-reignites-reliability-concerns/) | other | USD 1,500,000,000 (2026) | Possible impact on Verizon, upper bound |
