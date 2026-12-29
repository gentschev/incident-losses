# AI impersonation fraud ring charged in New York

`sdny-ai-impersonation-ring-2024` · ai_automation · started 2024-07 · confidence low

Three foreign nationals were charged with using AI-generated personas to defraud victims.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $30.8M | $125M | $125M |
| Loss to society | $0 | $0 | $0 |
| Loss to those harmed, lives and injuries priced | $30.8M | $125M | $125M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Money taken by the ring: victim_financial_loss | 30.8 | 124.7 | 124.7 | 0 | adopted |

### 1. Money taken by the ring

Amount in the indictment. Low is the six victims whose payments are itemised.

| | Formula | Gives | Stored, USD of 2026 |
|---|---|---|---|
| low | `victims_itemised` | 31,900,000 | 31,900,000 |
| central | `indictment_total` | 129,000,000 | 129,000,000 |
| high | `indictment_total` | 129,000,000 | 129,000,000 |

To 2025 US dollars: multiply by 0.9666 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `indictment_total` | 129,000,000 | USD | [US Attorney SDNY](https://www.justice.gov/usao-sdny/pr/three-foreign-nationals-arrested-and-charged-scheme-use-super-intelligence-defraud) “approximately $129 million” Alleged total over 2024 to 2026. |
| `victims_itemised` | 31,900,000 | USD | [US Attorney SDNY](https://www.justice.gov/usao-sdny/pr/three-foreign-nationals-arrested-and-charged-scheme-use-super-intelligence-defraud) Sum of the payments of the six victims that are itemised. Our sum; the six amounts are not kept. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Money taken by the ring | The alleged total in the charges is the central case; low counts only the six itemised victims. | The basis gives the indictment figure. No recovery is on record. | Use only the itemised payments. | −$93.9M |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in sources opened.

Serious injuries: 0 / 0 / 0 (low / central / high). None reported in sources opened.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [US Attorney SDNY](https://www.justice.gov/usao-sdny/pr/three-foreign-nationals-arrested-and-charged-scheme-use-super-intelligence-defraud) | victim_financial_loss | USD 129,000,000 (2026) | Alleged total over 2024-2026 |
