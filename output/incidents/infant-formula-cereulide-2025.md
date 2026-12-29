# Cereulide in infant formula (Nestlé, Danone, Lactalis and others)

`infant-formula-cereulide-2025` · product_health · started 2025-12 · confidence medium

One supplier's contaminated oil put a vomiting toxin into several makers' baby formula, leading to the largest recalls in the companies' recent history.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $328M | $535M | $914M |
| Loss to society | $245M | $331M | $568M |
| Loss to those harmed, lives and injuries priced | $328M | $535M | $914M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Recalled and destroyed formula: response_cleanup | 215.1 | 255.8 | 434.8 | 1 | calculated |
| 2 | Lost margin on formula: business_interruption | 110.1 | 272.1 | 461.6 | 0.25 | calculated |
| 3 | Medical checks of infants: health_care | 2.8 | 7.0 | 17.4 | 1 | assumed |

### 1. Recalled and destroyed formula

Recalled and destroyed formula. Nestlé booked 185M francs in 2025: 75M of customer returns and 110M of stock. The other makers are added by size: in the worst cases of Barclays Danone loses about a tenth of what Nestlé loses, and Lactalis with the smaller makers is counted as one more Danone. Low is Nestlé alone. High is the standard range for estimates (1.7 times).

| | Formula | Gives | Stored, CHF of 2026 |
|---|---|---|---|
| low | `nestle_returns + nestle_stock` | 185,000,000 | 185,000,000 |
| central | `(nestle_returns + nestle_stock) * (1 + danones * (danone_worst / fx("EUR", 2026) * fx("CHF", 2026)) / nestle_worst)` | 219,758,469 | 220,000,000 |
| high | `(nestle_returns + nestle_stock) * (1 + danones * (danone_worst / fx("EUR", 2026) * fx("CHF", 2026)) / nestle_worst) * range_estimate_high` | 373,589,397 | 374,000,000 |

To 2025 US dollars: divide by 0.8314 CHF for a dollar, then multiply by 0.9666 (US consumer prices).

### 2. Lost margin on formula

Lost margin on formula that was not sold. Nestlé lost about 200M francs of sales in the first quarter of 2026, when the recall cut its growth by 0.9 points; the next two quarters cut 0.3 and 0.2 points. Returns are taken off, because they are in the recall row. Danone expected 35M to 70M euros in the first quarter; the middle is carried through the next quarters in the same way, and doubled for Lactalis and smaller makers. 60 percent of the lost sales was margin, our assumption. Low counts only the first quarter for Nestlé and Danone. High is the standard range for estimates (1.7 times). Parents bought other brands.

| | Formula | Gives | Stored, CHF of 2026 |
|---|---|---|---|
| low | `(nestle_q1_sales - nestle_returns + danone_q1_low / fx("EUR", 2026) * fx("CHF", 2026)) * margin_formula` | 94,727,780 | 94,700,000 |
| central | `(nestle_lost + others_lost) * margin_formula` | 233,729,638 | 234,000,000 |
| high | `(nestle_lost + others_lost) * margin_formula * range_estimate_high` | 397,340,384 | 397,000,000 |

To 2025 US dollars: divide by 0.8314 CHF for a dollar, then multiply by 0.9666 (US consumer prices).

### 3. Medical checks of infants

Medical checks of worried parents' infants: an allowance of 20,000 infants at 300 francs. No count was found; the UK had 53 cases. Low and high are the standard range for our own assumptions (0.4 and 2.5 times).

| | Formula | Gives | Stored, CHF of 2026 |
|---|---|---|---|
| low | `(infants_seen * cost_visit) * range_allowance_low` | 2,400,000 | 2,400,000 |
| central | `infants_seen * cost_visit` | 6,000,000 | 6,000,000 |
| high | `(infants_seen * cost_visit) * range_allowance_high` | 15,000,000 | 15,000,000 |

To 2025 US dollars: divide by 0.8314 CHF for a dollar, then multiply by 0.9666 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `nestle_returns` | 75,000,000 | CHF | [Nestlé, 2025 results call](https://www.nestle.com/sites/default/files/2026-02/full-year-results-transcript-2025.pdf) Customer returns booked for 2025. |
| `nestle_stock` | 110,000,000 | CHF | [Nestlé, 2025 results call](https://www.nestle.com/sites/default/files/2026-02/full-year-results-transcript-2025.pdf) Stock written off. |
| `nestle_worst` | 1,000,000,000 | CHF of 2026 | [Barclays, as reported by eDairyNews](https://en.edairynews.com/dairy-giants-face-over-1b-in-infant-formula-losses) Worst case for Nestlé, near 1 billion francs. Used only to compare the size of the two companies in this market. |
| `danone_worst` | 100,000,000 | EUR of 2026 | [Barclays, as reported by eDairyNews](https://en.edairynews.com/dairy-giants-face-over-1b-in-infant-formula-losses) Worst case for Danone, about 100 million euros. |
| `danones` | 2 | times Danone | **Our judgement.** Allowance. Danone itself, and Lactalis with the smaller makers together counted as one more Danone. They recalled fewer batches than Nestlé. |
| `nestle_q1_sales` | 200,000,000 | CHF of 2026 | [Nestlé, 2025 results call](https://www.nestle.com/sites/default/files/2026-02/full-year-results-transcript-2025.pdf) “We estimate that this will be approximately 200 million Swiss francs” Sales lost in the first quarter of 2026 through customer returns and empty shelves. |
| `growth_q1` | 0.9 | points of growth | [Nestlé, notes for the nine-month results 2026](https://www.nestle.com/sites/default/files/2026-09/nine-month-sales-aide-memoire-2026.pdf) “approximately 90 bps in Q1-26 and 30 bps in Q2-26” |
| `growth_q2` | 0.3 | points of growth | [Nestlé, notes for the nine-month results 2026](https://www.nestle.com/sites/default/files/2026-09/nine-month-sales-aide-memoire-2026.pdf) “approximately 90 bps in Q1-26 and 30 bps in Q2-26” |
| `growth_q3` | 0.2 | points of growth | [Nestlé, third-quarter sales 2026](https://mfn.se/all/a/nestle/third-quarter-and-nine-month-2026-sales-cdbafc89) “The impact of the infant formula recall on group OG was 20 bps in the quarter” |
| `danone_q1_low` | 35,000,000 | EUR of 2026 | [Danone, as reported by Insurance Journal, February 2026](https://amp.insurancejournal.com/news/international/2026/02/23/859203.htm) “it expects a €35 million to €70 million” First quarter of 2026. Few products came back. |
| `danone_q1_high` | 70,000,000 | EUR of 2026 | [Danone, as reported by Insurance Journal, February 2026](https://amp.insurancejournal.com/news/international/2026/02/23/859203.htm) “it expects a €35 million to €70 million” |
| `margin_formula` | 0.6 | share of sales | **Our judgement.** Assumed. Infant formula earns more than most food; makers that sell little else report gross margins of about 60 percent. No source was opened for this. The standard margin for makers of goods is 0.30. |
| `later_quarters` | 1.55556 | times the first quarter | `(growth_q1 + growth_q2 + growth_q3) / growth_q1` Three quarters against the first: 1.56. |
| `nestle_lost` | 236,111,111 | CHF of 2026 | `nestle_q1_sales * later_quarters - nestle_returns` Lost sales without the returns, which are in the recall row. |
| `others_lost` | 153,438,285 | CHF of 2026 | `danones * mean(danone_q1_low, danone_q1_high) / fx("EUR", 2026) * fx("CHF", 2026) * later_quarters` Danone, Lactalis and smaller makers. |
| `infants_seen` | 20,000 | infants | **Our judgement.** Allowance. Infants taken to a doctor in all countries together. Few were ill: the UK counted 53 cases (https://www.gov.uk/government/publications/cereulide-toxin-in-infant-formula-2026-outbreak-report/outbreak-report-investigation-of-cereulide-toxin-contamination-in-infant-formula). In the melamine scandal of 2008, a far more dangerous one, 15,000 children went to special clinics in Hong Kong alone (https://pmc.ncbi.nlm.nih.gov/articles/PMC7127001). |
| `cost_visit` | 300 | CHF of 2026 | **Our judgement.** Assumed: a visit to a doctor or an emergency room, some with a stool test. |

Standard values from `data/cost_model.toml`: `range_allowance_high` = 2.5, `range_allowance_low` = 0.4, `range_estimate_high` = 1.7.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Recalled and destroyed formula | The other makers together lost 19 percent of what Nestlé lost. | They recalled less, and Danone had few returns because most of its formula had been used. They gave no figure for the recall itself. | Nestlé alone. | −$40.7M |
| Lost margin on formula | 60 percent of the lost sales was margin. | Formula earns more than most food. | The standard margin for other business, 40 percent. | −$90.9M |
| Lost margin on formula | Sales lost after September 2026 are not counted. | Nestlé expects sales to have largely recovered by the end of 2026. | Add the last quarter once it is published. | not worked out |

## Lives and injuries

Deaths: not known (low / central / high). No death confirmed as caused; some were investigated.

Serious injuries: not known (low / central / high). Dozens of ill infants reported; no causal count.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Fell short of $1B on company figures. Danone's and Lactalis's own cost figures were not opened.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Nestlé, 2025 results call](https://www.nestle.com/sites/default/files/2026-02/full-year-results-transcript-2025.pdf) | business_interruption | CHF 385,000,000 (2026) | Dollar amount worked out by us from the source. Our sum of Nestlé's own figures: CHF75M of customer returns and CHF110M of stock written off in 2025, plus about CHF200M of lost sales in the first quarter of 2026. The last is revenue, not profit. Nestlé only. |
| [Analyst estimate reported by Reuters](https://www.reuters.com/business/healthcare-pharmaceuticals/french-food-producer-vitagermine-recalls-bacthes-baby-formula-2026-01-26/) | business_interruption | USD 1,290,000,000 (2026) | Upper estimate for Nestlé made during the crisis (Jefferies, CHF1.3B per another report). About three times what the company later reported for the first months. |
