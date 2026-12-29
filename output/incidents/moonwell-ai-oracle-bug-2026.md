# Moonwell oracle bug in AI co-authored code

`moonwell-ai-oracle-bug-2026` · ai_automation · started 2026-02-15 · confidence medium

Faulty price-oracle code co-authored by an AI model left a lending protocol with bad debt.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $1.72M | $1.72M | $1.72M |
| Loss to society | $0 | $0 | $0 |
| Loss to those harmed, lives and injuries priced | $1.72M | $1.72M | $1.72M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Bad debt left with lenders: victim_financial_loss | 1.7 | 1.7 | 1.7 | 0 | adopted |

### 1. Bad debt left with lenders

Bad debt left with lenders after the wrong price let borrowers and liquidators take collateral too cheaply. They gained what the lenders lost.

| | Formula | Gives | Stored, USD of 2026 |
|---|---|---|---|
| low | `bad_debt` | 1,780,000 | 1,780,000 |
| central | `bad_debt` | 1,780,000 | 1,780,000 |
| high | `bad_debt` | 1,780,000 | 1,780,000 |

To 2025 US dollars: multiply by 0.9666 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `bad_debt` | 1,780,000 | USD | [OECD AI Incidents Monitor](https://oecd.ai/en/incidents/2026-02-18-a018) “suffered a $1.78 million loss” |

## Judgement calls

None recorded beyond the general rules.

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in sources opened.

Serious injuries: 0 / 0 / 0 (low / central / high). None reported in sources opened.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Below the size threshold; kept as the clearest priced case of AI-written code causing loss.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [OECD AI Incidents Monitor](https://oecd.ai/en/incidents/2026-02-18-a018) | victim_financial_loss | USD 1,780,000 (2026) | Protocol bad debt |
