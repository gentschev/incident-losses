# Air Canada chatbot misstatement (Moffatt)

`air-canada-chatbot-2022` · ai_automation · started 2022-11 · confidence high

A website chatbot gave wrong bereavement-fare advice; a tribunal held the airline liable.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $94 | $94 | $644 |
| Loss to society | $94 | $94 | $94 |
| Loss to those harmed, lives and injuries priced | $94 | $94 | $644 |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Fare overcharge, repaid: victim_financial_loss | 0.0 | 0.0 | 0.0 | 0 | calculated |
| 2 | Tribunal fee: legal_admin | 0.0 | 0.0 | 0.0 | 1 | adopted |

### 1. Fare overcharge, repaid

The tribunal ordered the airline to repay the C$650.88 of overcharge with interest, so nothing remains. High is the overcharge if it was never paid.

| | Formula | Gives | Stored, CAD of 2022 |
|---|---|---|---|
| low | `0` | 0 | 0 |
| central | `0` | 0 | 0 |
| high | `overcharge` | 651 | 651 |

To 2025 US dollars: divide by 1.302 CAD for a dollar, then multiply by 1.1001 (US consumer prices).

### 2. Tribunal fee

Tribunal fee (British Columbia Civil Resolution Tribunal, 2024). Staff time is not known.

| | Formula | Gives | Stored, CAD of 2024 |
|---|---|---|---|
| low | `tribunal_fee` | 125 | 125 |
| central | `tribunal_fee` | 125 | 125 |
| high | `tribunal_fee` | 125 | 125 |

To 2025 US dollars: divide by 1.369 CAD for a dollar, then multiply by 1.0263 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `overcharge` | 650.88 | CAD | [BC Civil Resolution Tribunal](https://decisions.civilresolutionbc.ca/crt/crtd/en/525448/1/document.do) Overcharge of C$650.88 that the tribunal ordered repaid with interest. |
| `tribunal_fee` | 125 | CAD | [BC Civil Resolution Tribunal](https://decisions.civilresolutionbc.ca/crt/crtd/en/525448/1/document.do) Tribunal fee, part of the C$812.02 award. Staff time is not known. |

## Judgement calls

None recorded beyond the general rules.

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in sources opened.

Serious injuries: 0 / 0 / 0 (low / central / high). None reported in sources opened.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Far below the size threshold; kept as the liability precedent.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [BC Civil Resolution Tribunal](https://decisions.civilresolutionbc.ca/crt/crtd/en/525448/1/document.do) | settlement_compensation | CAD 812 (2024) | Award incl. interest and fees |
