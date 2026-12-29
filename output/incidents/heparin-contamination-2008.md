# Contaminated heparin

`heparin-contamination-2008` · product_health · started 2007-11 · confidence low

A cheap synthetic substance was added to raw heparin in China to mimic the drug in standard tests; patients had severe reactions.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $44.9M | $97.9M | $245M |
| Loss to society | $44.9M | $97.9M | $245M |
| Loss to those harmed, lives and injuries priced | $199M | $485M | $2.11B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Hospital care after reactions: health_care | 16.4 | 41.1 | 102.7 | 1 | calculated |
| 2 | Recall and new tests: response_cleanup | 28.4 | 56.8 | 142.1 | 1 | calculated |

### 1. Hospital care after reactions

785 severe reactions reported to the US authorities, at $35,000 each, the middle of an assumed $20,000 to $50,000. Tests of dialysis patients are not priced. Low and high are the standard range for our own assumptions (0.4 and 2.5 times).

| | Formula | Gives | Stored, USD of 2008 |
|---|---|---|---|
| low | `(reactions * mean(cost_reaction_low, cost_reaction_high)) * range_allowance_low` | 10,990,000 | 11,000,000 |
| central | `reactions * mean(cost_reaction_low, cost_reaction_high)` | 27,475,000 | 27,500,000 |
| high | `(reactions * mean(cost_reaction_low, cost_reaction_high)) * range_allowance_high` | 68,687,500 | 68,700,000 |

To 2025 US dollars: multiply by 1.4953 (US consumer prices).

### 2. Recall and new tests

Baxter, which supplied about half of the US market, booked $19M for its recall in the first quarter of 2008. The recalls of other makers, new test methods and the investigation are an allowance of the same size. Low is Baxter alone. High is the standard range for our own assumptions (2.5 times).

| | Formula | Gives | Stored, USD of 2008 |
|---|---|---|---|
| low | `baxter_recall` | 19,000,000 | 19,000,000 |
| central | `baxter_recall * (1 + others_factor)` | 38,000,000 | 38,000,000 |
| high | `baxter_recall * (1 + others_factor) * range_allowance_high` | 95,000,000 | 95,000,000 |

To 2025 US dollars: multiply by 1.4953 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `reactions` | 785 | people | [US House of Representatives, hearing on the heparin disaster, 2008](https://www.govinfo.gov/content/pkg/CHRG-110hhrg53183/html/CHRG-110hhrg53183.htm) “at least 785 severe allergic reactions associated with heparin since January 2007” |
| `cost_reaction_high` | 50,000 | USD of 2008 a case | **Our judgement.** Assumed, for cases with longer care. |
| `cost_reaction_low` | 20,000 | USD of 2008 a case | **Our judgement.** Assumed: some days in intensive or hospital care after a severe allergic reaction. |
| `baxter_recall` | 19,000,000 | USD of 2008 | [Bloomberg, on the results of Baxter, April 2008](https://www.bloomberg.com/news/articles/2008-04-17/baxter-profit-rises-6-5-on-hemophilia-drugs-dollar) Cost of the recall in the first quarter of 2008. |
| `others_factor` | 1 | times Baxter | **Our judgement.** Allowance. Baxter supplied about half of the US market. Recalls by the other makers in the US and abroad, new test methods and the investigation are taken to have cost as much again. |

Standard values from `data/cost_model.toml`: `range_allowance_high` = 2.5, `range_allowance_low` = 0.4.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Hospital care after reactions | $20,000 to $50,000 for each severe reaction, the middle in the central case. | No study of the cost was found. | The upper cost. | +$17.6M |
| Recall and new tests | The rest of the industry cost as much as Baxter. | Baxter had about half of the market. | Baxter alone. | −$28.4M |

## Lives and injuries

Deaths: 62 / 81 / 149 (low / central / high). 81 deaths since January 2007 reported to Congress; Pew cites 149 FDA reports with allergic symptoms. Causation uncertain for many.

Serious injuries: 785 / 785 / 1000 (low / central / high). At least 785 severe allergic reactions (Congressional hearing).

Priced at 6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Many of the patients were on dialysis. US dialysis patients aged 60 to 64 can expect 5.5 more years (US Renal Data System), which is used for the deaths.
