# South Australia statewide blackout

`south-australia-blackout-2016` · power_infrastructure · started 2016-09-28 · confidence medium

Storm damage plus wind-farm protection settings blacked out the state (850,000 customers).

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $219M | $366M | $622M |
| Loss to society | $219M | $366M | $622M |
| Loss to those harmed, lives and injuries priced | $219M | $366M | $622M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Business losses from survey: business_interruption | 219.4 | 366.0 | 622.2 | 1 | adopted |

### 1. Business losses from survey

A$367 million from a survey of members by Business SA (Australian Energy Market Commission review). It is measured by survey, not by an assumed value of power. Nobody in the state could supply, so the share is 1. Low and high are the standard range for an estimate.

| | Formula | Gives | Stored, AUD of 2016 |
|---|---|---|---|
| low | `survey_loss * range_estimate_low` | 220,200,000 | 220,000,000 |
| central | `survey_loss` | 367,000,000 | 367,000,000 |
| high | `survey_loss * range_estimate_high` | 623,900,000 | 624,000,000 |

To 2025 US dollars: divide by 1.345 AUD for a dollar, then multiply by 1.3414 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `survey_loss` | 367,000,000 | AUD | [AEMC review (Business SA survey)](https://www.aemc.gov.au/sites/default/files/documents/aemc_-_sa_black_system_review_-_final_report.pdf) “following the blackout estimated the cost to South Australian business at $367 million noting only 37% of businesses” |

Standard values from `data/cost_model.toml`: `range_estimate_high` = 1.7, `range_estimate_low` = 0.6.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Business losses from survey | A business lobby survey is adopted. | It is measured by survey, not by an assumed value of power. |  |  |

## Lives and injuries

Deaths: not known (low / central / high). not sourced

Serious injuries: not known (low / central / high). not sourced

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [AEMC review (Business SA survey)](https://www.aemc.gov.au/sites/default/files/documents/aemc_-_sa_black_system_review_-_final_report.pdf) | business_interruption | AUD 367,000,000 (2016) | Survey of about 200 businesses extrapolated; four firms were $115M. |
