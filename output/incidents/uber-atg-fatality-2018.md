# Uber self-driving test vehicle kills pedestrian

`uber-atg-fatality-2018` · ai_automation · started 2018-03-18 · confidence low

A developmental Uber automated vehicle struck and killed a pedestrian while the safety driver was distracted.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $128,209 | $961,571 | $4.23M |
| Loss to society | $128,209 | $961,571 | $4.23M |
| Loss to those harmed, lives and injuries priced | $2.21M | $6M | $18.4M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Lawyers and administration: legal_admin | 0.1 | 1.0 | 4.2 | 1 | calculated |
| 2 | Payment to the family (beside loss): death_injury_compensation (beside the loss, not added) | 1.3 | 3.8 | 12.8 | 0 | assumed |

### 1. Lawyers and administration

Lawyers and administration at 25 percent (10 to 33 percent) of an assumed settlement of $3 million ($1 million to $10 million). The settlement is confidential.

| | Formula | Gives | Stored, USD of 2018 |
|---|---|---|---|
| low | `legal_injury_low * settlement_low` | 100,000 | 100,000 |
| central | `legal_injury_central * settlement_central` | 750,000 | 750,000 |
| high | `legal_injury_high * settlement_high` | 3,300,000 | 3,300,000 |

To 2025 US dollars: multiply by 1.2821 (US consumer prices).

### 2. Payment to the family (beside loss)

Confidential settlements with family stand in.

| | Formula | Gives | Stored, USD of 2018 |
|---|---|---|---|
| low | `settlement_low` | 1,000,000 | 1,000,000 |
| central | `settlement_central` | 3,000,000 | 3,000,000 |
| high | `settlement_high` | 10,000,000 | 10,000,000 |

To 2025 US dollars: multiply by 1.2821 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `settlement_low` | 1,000,000 | USD | **Our judgement.** Assumed. The settlement is confidential; press described it as low millions. |
| `settlement_central` | 3,000,000 | USD | **Our judgement.** Assumed. Same reason. |
| `settlement_high` | 10,000,000 | USD | **Our judgement.** Assumed. Same reason. |

Standard values from `data/cost_model.toml`: `legal_injury_central` = 0.25, `legal_injury_high` = 0.33, `legal_injury_low` = 0.1.

## Judgement calls

None recorded beyond the general rules.

## Lives and injuries

Deaths: 1 / 1 / 1 (low / central / high). NTSB.

Serious injuries: 0 / 0 / 0 (low / central / high). None reported in sources opened.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Sale of the Uber autonomy unit is a business decision.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [WIRED](https://www.wired.com/story/uber-self-driving-car-fatal-crash/) | settlement_compensation | USD 1,000,000 to 4,000,000 (2018) | Daughter and husband settlement, described as low millions; numeric bounds are our reading |
