# Cloudflare global outage

`cloudflare-outage-2025` · software_it · started 2025-11-18 · confidence low

A Cloudflare configuration fault took many large websites offline for hours.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $150M | $250M | $425M |
| Loss to society | $75M | $125M | $212M |
| Loss to those harmed, lives and injuries priced | $150M | $250M | $425M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Losses of affected businesses: business_interruption | 150.0 | 250.0 | 425.0 | 0.5 | adopted |

### 1. Losses of affected businesses

Forrester figure, which it calls conservative. Its method is not published, so the low case goes below it. Part of the sales and work was made up later, so the share is 0.5. Low and high are the standard range for an estimate.

| | Formula | Gives | Stored, USD of 2025 |
|---|---|---|---|
| low | `forrester_loss * range_estimate_low` | 150,000,000 | 150,000,000 |
| central | `forrester_loss` | 250,000,000 | 250,000,000 |
| high | `forrester_loss * range_estimate_high` | 425,000,000 | 425,000,000 |

To 2025 US dollars: multiply by 1.0000 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `forrester_loss` | 250,000,000 | USD | [Forrester](https://www.forrester.com/blogs/cloudflares-outage-another-wake-up-call-for-cloud-resilience/) “conservative estimate for this single event lands north of $250 million” |

Standard values from `data/cost_model.toml`: `range_estimate_high` = 1.7, `range_estimate_low` = 0.6.

## Judgement calls

None recorded beyond the general rules.

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in sources opened.

Serious injuries: 0 / 0 / 0 (low / central / high). None reported in sources opened.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Share-price fall (about $1.8B) excluded.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Forrester](https://www.forrester.com/blogs/cloudflares-outage-another-wake-up-call-for-cloud-resilience/) | total_economic | USD 250,000,000 (2025) | All affected businesses; floor, method not published |
