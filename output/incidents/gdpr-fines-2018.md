# European data-protection fines, 2018 to January 2026 (class of cases)

`gdpr-fines-2018` · misconduct_legal · started 2018-05-25 · confidence low

All reported fines under the General Data Protection Regulation.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $80.2M | $241M | $802M |
| Loss to society | $80.2M | $241M | $802M |
| Loss to those harmed, lives and injuries priced | $80.2M | $241M | $802M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Legal cost of the fines: legal_admin | 80.2 | 240.7 | 802.3 | 1 | assumed |
| 2 | Harm to people whose data were misused: victim_financial_loss | not measured | not measured | not measured | 0 |  |

### 1. Legal cost of the fines

Rule of this data set for fines and settlements: 3 percent (1 to 10 percent) of 7.1bn euros of fines for lawyers, investigations and administration. The fine itself is a transfer and is not counted.

| | Formula | Gives | Stored, EUR of 2025 |
|---|---|---|---|
| low | `fines*legal_other_low` | 71,000,000 | 71,000,000 |
| central | `fines*legal_other_central` | 213,000,000 | 213,000,000 |
| high | `fines*legal_other_high` | 710,000,000 | 710,000,000 |

To 2025 US dollars: divide by 0.885 EUR for a dollar, then multiply by 1.0000 (US consumer prices).

### 2. Harm to people whose data were misused

Harm to people whose data were misused, in thousands of cases. No measure exists.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `fines` | 7,100,000,000 | EUR | [DLA Piper, data breach survey, January 2026](https://blogs.dlapiper.com/advocatus/files/2026/01/dla-piper-gdpr-fines-and-data-breach-survey-2026.pdf) “now stands at EUR7.1bn” Public fines from May 2018 to 10 January 2026, before reductions on appeal. |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| the whole record | Leave out what firms spend to comply | It is the cost of prevention. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No direct deaths in the sources read. Suicides linked to the losses were not researched.

Serious injuries: 0 / 0 / 0 (low / central / high). 0 because the kind of event rules it out: business misconduct with no physical harm.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

A class of thousands of cases, not one event. Compliance spending is prevention cost and is not included.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [DLA Piper survey](https://blogs.dlapiper.com/advocatus/files/2026/01/dla-piper-gdpr-fines-and-data-breach-survey-2026.pdf) | fine_penalty | EUR 7,100,000,000 (2025) | Public fines only, before reductions on appeal. The largest is 1.2 billion for Meta in 2023. |
