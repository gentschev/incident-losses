# FBI IC3 complaints referencing AI, 2025

`ic3-ai-complaints-2025` · ai_automation · started 2025 · confidence medium

First year of an AI descriptor in FBI internet crime complaints.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $893M | $893M | $893M |
| Loss to society | $0 | $0 | $0 |
| Loss to those harmed, lives and injuries priced | $893M | $893M | $893M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Losses in complaints mentioning AI: victim_financial_loss | 893.3 | 893.3 | 893.3 | 0 | adopted |

### 1. Losses in complaints mentioning AI

Losses in complaints to the FBI's Internet Crime Complaint Center that mention artificial intelligence, 2025. US figure as reported by victims; money recovered is not deducted because it is not given for this group.

| | Formula | Gives | Stored, USD of 2025 |
|---|---|---|---|
| low | `ic3_ai_losses` | 893,346,472 | 893,346,472 |
| central | `ic3_ai_losses` | 893,346,472 | 893,346,472 |
| high | `ic3_ai_losses` | 893,346,472 | 893,346,472 |

To 2025 US dollars: multiply by 1.0000 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `ic3_ai_losses` | 893,346,472 | USD | [FBI IC3 2025 report](https://www.ic3.gov/AnnualReport/Reports/2025_IC3Report.pdf) “$893,346,472” |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Losses in complaints mentioning AI | Recovered money is not deducted. | It is not given for this group of complaints. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in sources opened.

Serious injuries: 0 / 0 / 0 (low / central / high). None reported in sources opened.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Overlaps named fraud records. Do not add to them.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [FBI IC3 2025 report](https://www.ic3.gov/AnnualReport/Reports/2025_IC3Report.pdf) | victim_financial_loss | USD 893,346,472 (2025) | Self-reported complaints referencing AI |
| [Surfshark deepfake statistics](https://surfshark.com/research/study/deepfake-statistics) | victim_financial_loss | USD 2,520,000,000 (2025) | Worldwide deepfake fraud from media-reported cases; overlaps IC3 |
