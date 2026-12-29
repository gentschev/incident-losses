# Social media and youth mental health

`social-media-youth-harm-2012` · product_health · started 2012 · confidence low

Claims that platforms designed to hold attention worsened anxiety, depression and self-harm in teenagers, now settled in part by large payments.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $181M | $541M | $1.81B |
| Loss to society | $181M | $541M | $1.81B |
| Loss to those harmed, lives and injuries priced | $181M | $541M | $1.81B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Treatment of anxiety, depression and self-harm: health_care | not measured | not measured | not measured | 1 |  |
| 2 | Lawyers and settlement handling: legal_admin | 180.8 | 541.3 | 1,807.5 | 1 | calculated |
| 3 | Settlements and awards: death_injury_compensation (beside the loss, not added) | 12,952.5 | 18,075.4 | 18,075.4 | 0 | calculated |

### 1. Treatment of anxiety, depression and self-harm

Treatment of anxiety, depression and self-harm caused by the platforms. The size of the effect is disputed and no number of attributable cases is established, so no amount is given.

### 2. Lawyers and settlement handling

3 percent (1 to 10) of about $18.7B of settlements and awards, nearly all with states and school districts.

| | Formula | Gives | Stored, USD of 2026 |
|---|---|---|---|
| low | `legal_other_low * (meta_most + new_mexico + alabama + school_district + verdict)` | 187,160,000 | 187,000,000 |
| central | `legal_other_central * (meta_most + new_mexico + alabama + school_district + verdict)` | 561,480,000 | 560,000,000 |
| high | `legal_other_high * (meta_most + new_mexico + alabama + school_district + verdict)` | 1,871,600,000 | 1,870,000,000 |

To 2025 US dollars: multiply by 0.9666 (US consumer prices).

### 3. Settlements and awards

Meta's settlement with US states of up to $18B, of which about $12.7B is guaranteed, plus New Mexico $567M, TikTok and Alabama $116M, a school district $27M and one verdict of $6M. Partly a penalty. Not a measure of harm.

| | Formula | Gives | Stored, USD of 2026 |
|---|---|---|---|
| low | `meta_guaranteed + new_mexico + alabama + school_district + verdict` | 13,416,000,000 | 13,400,000,000 |
| central | `meta_most + new_mexico + alabama + school_district + verdict` | 18,716,000,000 | 18,700,000,000 |
| high | `meta_most + new_mexico + alabama + school_district + verdict` | 18,716,000,000 | 18,700,000,000 |

To 2025 US dollars: multiply by 0.9666 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `meta_most` | 18,000,000,000 | USD | [Reuters, 26 August 2026](https://www.reuters.com/business/meta-reaches-18-billion-settlements-over-childrens-social-media-addiction-2026-08-26/) “will pay up to $18 billion over the next decade” |
| `meta_guaranteed` | 12,700,000,000 | USD | [Reuters, 26 August 2026](https://www.reuters.com/business/meta-reaches-18-billion-settlements-over-childrens-social-media-addiction-2026-08-26/) “The settlement includes guaranteed payments of about $12.7 billion” |
| `new_mexico` | 567,000,000 | USD | [Albuquerque Journal 2026](https://www.abqjournal.com/news/judge-orders-meta-to-pay-567-million-over-harm-to-new-mexico-youth/3098391) “to pay $567 million to repair harm caused by the company's platforms” |
| `alabama` | 116,000,000 | USD | [American Enterprise Institute, November 2026](https://www.aei.org/research-products/report/metas-multistate-settlement-over-alleged-harm-to-minors-and-deception-context-review-and-analysis/) “TikTok will pay Alabama slightly more than $116 million” |
| `school_district` | 27,000,000 | USD | [American Enterprise Institute, November 2026](https://www.aei.org/research-products/report/metas-multistate-settlement-over-alleged-harm-to-minors-and-deception-context-review-and-analysis/) “collectively pay about $27 million” Paid by four companies. |
| `verdict` | 6,000,000 | USD | [American Enterprise Institute, November 2026](https://www.aei.org/research-products/report/metas-multistate-settlement-over-alleged-harm-to-minors-and-deception-context-review-and-analysis/) “awarded $6 million in combined compensatory and punitive damages” |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Treatment of anxiety, depression and self-harm | Left without an amount. | The size of the effect is disputed and no number of attributable cases is established. | Scale New Mexico's court-ordered cost to the country by population. That would be about $90B. | not worked out |
| Settlements and awards | Meta's settlement counts at its highest amount in the central case. | No reason on record. $5.3B of it depends on what other companies do. | Use the guaranteed amount. | −$5.11B |

## Lives and injuries

Deaths: not known (low / central / high). No accepted estimate; suicide effects are disputed.

Serious injuries: not known (low / central / high). No count compiled.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Low confidence by design. No peer-reviewed total was found and the number of affected teenagers is disputed, so the harm has no amount. What remains is the cost of the legal cases. The settlements, up to $18B from Meta alone, are shown beside the loss.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Reuters, Meta settlement with US states](https://www.reuters.com/business/meta-reaches-18-billion-settlements-over-childrens-social-media-addiction-2026-08-26/) | settlement_compensation | USD 18,000,000,000 (2026) | Up to $18B over ten years to nearly all US states. A transfer, partly penal. No admission. |
| [Bloomberg Intelligence, theoretical liability](https://www.bloomberg.com/news/articles/2026-05-21/meta-settles-school-suit-over-social-media-averting-first-trial) | settlement_compensation | USD 400,000,000,000 (2026) | Upper bound on what school districts could claim from all platforms. Not a loss estimate. |
| [New Mexico court order, second phase](https://www.abqjournal.com/news/judge-orders-meta-to-pay-567-million-over-harm-to-new-mexico-youth/3098391) | settlement_compensation | USD 567,000,000 (2026) | Court-ordered five-year cost of treatment ($420M) and prevention for one state with about 0.6% of the US population. Scaled nationally by population that is about $90B, for Meta's share as this court saw it. |
