# Roundup (glyphosate) litigation

`roundup-glyphosate-2015` · product_health · started 2015-03 · confidence low

After a World Health Organization agency classed glyphosate as probably carcinogenic in 2015, more than 100,000 US users with lymphoma sued Monsanto; most regulators disagree with the classification.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $2.06B | $5.14B | $6.8B |
| Loss to society | $2.06B | $5.14B | $6.8B |
| Loss to those harmed, lives and injuries priced | $2.06B | $5.14B | $6.8B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Treatment of lymphoma: health_care | not measured | not measured | not measured | 1 |  |
| 2 | Lawyers and court: legal_admin | 2,058.9 | 5,142.3 | 6,795.2 | 1 | calculated |
| 3 | Settlements and awards: death_injury_compensation (beside the loss, not added) | 10,632.6 | 20,588.6 | 20,588.6 | 0 | calculated |

### 1. Treatment of lymphoma

Treatment of lymphoma caused by the weedkiller. Most regulators find no cancer risk and no number of attributable cases exists, so no amount is given.

### 2. Lawyers and court

A quarter (10 to 33 percent) of about $21.3B paid by late 2025 and provided for US injury claims. Lawyers ask $675M in the class settlement alone. Bayer does not itemise its own defence.

| | Formula | Gives | Stored, USD of 2026 |
|---|---|---|---|
| low | `legal_injury_low * (paid_2025 + provision)` | 2,130,000,000 | 2,130,000,000 |
| central | `legal_injury_central * (paid_2025 + provision)` | 5,325,000,000 | 5,320,000,000 |
| high | `legal_injury_high * (paid_2025 + provision)` | 7,029,000,000 | 7,030,000,000 |

To 2025 US dollars: multiply by 0.9666 (US consumer prices).

### 3. Settlements and awards

More than $10B paid by late 2025 plus a provision of $11.3B at the end of 2025 (Bayer annual report). Low is the $11B paid by May 2026, part of it out of the provision.

| | Formula | Gives | Stored, USD of 2026 |
|---|---|---|---|
| low | `paid` | 11,000,000,000 | 11,000,000,000 |
| central | `paid_2025 + provision` | 21,300,000,000 | 21,300,000,000 |
| high | `paid_2025 + provision` | 21,300,000,000 | 21,300,000,000 |

To 2025 US dollars: multiply by 0.9666 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `paid` | 11,000,000,000 | USD | [The New Lede, May 2026](https://www.thenewlede.org/2026/05/bayer-roundup-settlement-lawyer-fees/) “paying more than $11 billion so far” Paid by May 2026. Only for the low value of the payments. |
| `provision` | 11,300,000,000 | USD | [Bayer, annual report 2025](https://reports.bayer.com/annual-report-2025/en/_assets/downloads/entire-bayer-ar25.pdf?h=CvSp0Z_Z) “provision and liabilities for the glyphosate litigation totaled US$11.3 billion” At the end of 2025. |
| `paid_2025` | 10,000,000,000 | USD | [Legal Clarity, on the settlement of 2026](https://legalclarity.org/bayers-7-25-billion-roundup-settlement-explained) “on top of the more than $10 billion it had already spent” Paid by late 2025. A weak source. It fits the $11B paid by May 2026. |

Standard values from `data/cost_model.toml`: `legal_injury_central` = 0.25, `legal_injury_high` = 0.33, `legal_injury_low` = 0.1.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Treatment of lymphoma | Left without an amount. | Most regulators find no cancer risk, and no number of attributable cases exists. | Count a share of the payments as medical cost. | not worked out |
| Lawyers and court | A quarter of the payments covers all lawyers. | Bayer does not itemise its own defence. | Use a third. | +$1.65B |
| Settlements and awards | The amount paid by late 2025 is added to the provision of December 2025. | Payments of early 2026 come out of the provision, so the $11B paid by May 2026 would count them twice. | Use only the amount paid by May 2026, as in the low case. | −$9.96B |

## Lives and injuries

Deaths: not known (low / central / high). Causation disputed; US EPA and EU regulators say not carcinogenic.

Serious injuries: not known (low / central / high). No count compiled.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The US Supreme Court ruled for the company in June 2026 (Durnell); the class settlement won final court approval on 20 November 2026. Bayer's loss of market value since buying Monsanto is far larger and is not a social loss.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Bayer, February 2026 announcement](https://www.bayer.com/en-us/united-states/news-and-stories/2026/monsanto-announces-roundup-class-settlement) | settlement_compensation | EUR 9,600,000,000 (2026) | Glyphosate provision at February 2026, including the class settlement of up to $7.25B over 21 years. Excludes the $10B or more agreed in 2020 (Drugwatch list). |
| [The New Lede](https://www.thenewlede.org/2026/05/bayer-roundup-settlement-lawyer-fees/) | settlement_compensation | USD 11,000,000,000 (2026) | Paid by May 2026. |
