# Reported deepfake fraud losses, first three quarters of 2026

`deepfake-fraud-aggregate-2026` · ai_automation · started 2026 · confidence low

Media-reported deepfake fraud losses compiled by Surfshark.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $940M | $940M | $940M |
| Loss to society | $0 | $0 | $0 |
| Loss to those harmed, lives and injuries priced | $940M | $940M | $940M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Reported deepfake fraud losses: victim_financial_loss | 939.5 | 939.5 | 939.5 | 0 | adopted |

### 1. Reported deepfake fraud losses

Sum of reported cases as published. Unreported cases are missing, so it is a lower bound.

| | Formula | Gives | Stored, USD of 2026 |
|---|---|---|---|
| low | `reported_losses` | 972,000,000 | 972,000,000 |
| central | `reported_losses` | 972,000,000 | 972,000,000 |
| high | `reported_losses` | 972,000,000 | 972,000,000 |

To 2025 US dollars: multiply by 0.9666 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `reported_losses` | 972,000,000 | USD | [Surfshark deepfake statistics](https://surfshark.com/research/study/deepfake-statistics) “$972 million” First three quarters of 2026, media reports, includes claimed amounts. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Reported deepfake fraud losses | The published sum is used as it is. | Unreported cases are missing, so it is a lower bound. The record is a yearly total and is never counted in the distribution. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in sources opened.

Serious injuries: 0 / 0 / 0 (low / central / high). None reported in sources opened.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Overlaps named fraud records.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Surfshark deepfake statistics](https://surfshark.com/research/study/deepfake-statistics) | victim_financial_loss | USD 972,000,000 (2026) | Q1-Q3 2026, media-reported, includes claimed amounts |
