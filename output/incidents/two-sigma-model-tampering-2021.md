# Two Sigma algorithmic model tampering

`two-sigma-model-tampering-2021` · ai_automation · started 2021-11 · confidence medium

A researcher secretly changed investment models, harming client funds by at least $165M.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $177M | $182M | $201M |
| Loss to society | $2.69M | $8.08M | $26.9M |
| Loss to those harmed, lives and injuries priced | $177M | $182M | $201M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Harm to client funds: victim_financial_loss | 174.3 | 174.3 | 174.3 | 0 | adopted |
| 2 | Lawyers and investigation: legal_admin | 2.7 | 8.1 | 26.9 | 1 | assumed |

### 1. Harm to client funds

US Securities and Exchange Commission figure for client funds that did worse because of the changes. The firm repaid it. Other clients gained more than $400 million, which is not netted.

| | Formula | Gives | Stored, USD of 2023 |
|---|---|---|---|
| low | `client_harm` | 165,000,000 | 165,000,000 |
| central | `client_harm` | 165,000,000 | 165,000,000 |
| high | `client_harm` | 165,000,000 | 165,000,000 |

To 2025 US dollars: multiply by 1.0566 (US consumer prices).

### 2. Lawyers and investigation

Not published. 3 percent of $165 million repaid and $90 million in penalties, with a range of 1 to 10 percent.

| | Formula | Gives | Stored, USD of 2023 |
|---|---|---|---|
| low | `legal_other_low * (client_harm + penalties)` | 2,550,000 | 2,550,000 |
| central | `legal_other_central * (client_harm + penalties)` | 7,650,000 | 7,650,000 |
| high | `legal_other_high * (client_harm + penalties)` | 25,500,000 | 25,500,000 |

To 2025 US dollars: multiply by 1.0566 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `client_harm` | 165,000,000 | USD | [US Securities and Exchange Commission, complaint, 2025](https://www.sec.gov/files/litigation/briefs/2025/comp26398.pdf) “harm to them of at least $165 million” Repaid by the firm. |
| `penalties` | 90,000,000 | USD | US Securities and Exchange Commission, January 2025 (no link kept) Named in the basis. Not counted as a loss. Used only to estimate legal cost. |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Harm to client funds | Gains of more than $400 million for other clients are not taken off. | They went to other people. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in sources opened.

Serious injuries: 0 / 0 / 0 (low / central / high). None reported in sources opened.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Weak fit for AI risk; useful for model-integrity failures.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [SEC complaint](https://www.sec.gov/files/litigation/briefs/2025/comp26398.pdf) | victim_financial_loss | USD 165,000,000 (2023) | Harm to certain clients; repaid by the firm |
