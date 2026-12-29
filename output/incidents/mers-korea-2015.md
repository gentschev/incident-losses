# MERS outbreak, South Korea

`mers-korea-2015` · biological · started 2015-05-20 · confidence medium

One infected traveller led to 186 hospital-acquired cases, 16,000 quarantines and a sharp four-month fall in foreign visitors.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $2.33B | $3.09B | $3.79B |
| Loss to society | $1.55B | $2.03B | $2.49B |
| Loss to those harmed, lives and injuries priced | $2.43B | $3.34B | $4.57B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Fewer foreign visitors: output_loss | 1,548.5 | 2,119.0 | 2,608.0 | 0.5 | calculated |
| 2 | Response budget and treatment: response_cleanup | 777.0 | 971.2 | 1,184.4 | 1 | calculated |
| 3 | Lost income of hospitals: business_interruption | not measured | not measured | not measured | 0.5 |  |

### 1. Fewer foreign visitors

2.1 million fewer foreign visitors: $1.9B, $2.6B and $3.2B of lost spending (Joo and co-authors, 2019) at 60 percent value added. Share 0.5: visitors went elsewhere. An earlier assumed part for domestic services is dropped because national output showed no visible effect.

| | Formula | Gives | Stored, USD of 2015 |
|---|---|---|---|
| low | `spending_lost_low * tourism_value_added` | 1,140,000,000 | 1,140,000,000 |
| central | `spending_lost * tourism_value_added` | 1,560,000,000 | 1,560,000,000 |
| high | `spending_lost_high * tourism_value_added` | 1,920,000,000 | 1,920,000,000 |

To 2025 US dollars: multiply by 1.3583 (US consumer prices).

### 2. Response budget and treatment

The government's budget for the outbreak, $860M, plus $12M of treatment (Joo and co-authors, 2019). The 178.1bn won ($157M) that it paid to hospitals for lost income is taken out, because it is a payment for a loss and not spending on the response. High leaves it in. Low is the standard range for reported spending. The income that hospitals lost has no row of its own.

| | Formula | Gives | Stored, USD of 2015 |
|---|---|---|---|
| low | `(response_budget + treatment - hospital_payments_won / fx("KRW", 2015)) * range_reported_low` | 571,617,697 | 572,000,000 |
| central | `response_budget + treatment - hospital_payments_won / fx("KRW", 2015)` | 714,522,122 | 715,000,000 |
| high | `response_budget + treatment` | 872,000,000 | 872,000,000 |

To 2025 US dollars: multiply by 1.3583 (US consumer prices).

### 3. Lost income of hospitals

The state paid hospitals $157M for lost income. That is a floor, and part of the loss may be inside the row for lost visitors. The whole loss was not found.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `spending_lost_low` | 1,900,000,000 | USD | [Joo and co-authors, Health Security 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6560634/) Low end of the range of the study. |
| `spending_lost` | 2,600,000,000 | USD | [Joo and co-authors, Health Security 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6560634/) “2.1 million fewer non-citizen visitors, corresponding to about US $2.6 billion in lost tourism revenue for the ROK” June to September 2015. Revenue, not value added. |
| `spending_lost_high` | 3,200,000,000 | USD | [Joo and co-authors, Health Security 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6560634/) High end of the range of the study. |
| `response_budget` | 860,000,000 | USD | [Joo and co-authors, Health Security 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6560634/) “the central government's budget associated with MERS response activities (US $860 million)” |
| `treatment` | 12,000,000 | USD | [Joo and co-authors, Health Security 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6560634/) Treatment claims. |
| `hospital_payments_won` | 178,100,000,000 | KRW | [Yonhap News, 19 February 2017](https://en.yna.co.kr/view/AEN20170219001400320) Paid by the government to hospitals and firms for losses from the outbreak. |

Standard values from `data/cost_model.toml`: `range_reported_low` = 0.8, `tourism_value_added` = 0.6.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Fewer foreign visitors | Only foreign visitors are counted. An earlier part for services at home was dropped. | National output showed no visible effect. | Models from the time of the outbreak give $8B to $10B for the whole economy. | not worked out |
| Fewer foreign visitors | Half is a loss to society. | Visitors went elsewhere. |  |  |
| Response budget and treatment | Compensation to hospitals is taken out of the central value. | It pays for income that hospitals lost. It is not spending on the response. That lost income has no row of its own. | Count the whole budget. | +$213M |

## Lives and injuries

Deaths: 38 / 38 / 39 (low / central / high). Joo and co-authors: 186 hospitalizations and 38 deaths.

Serious injuries: 148 / 148 / 148 (low / central / high). 186 hospitalised less 38 deaths.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Broader model estimates of $8-10B circulate from the outbreak period; the 2019 retrospective found no visible GDP effect.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Joo and co-authors, Health Security (US CDC and Korea CDC)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6560634/) | business_interruption | USD 2,600,000,000 (2015) | Lost spending by 2.1 million foreign visitors, June-September 2015. Range $1.9-3.2B. Gross revenue, not value added. The accommodation ($542M), food ($359M) and transport ($106M) losses are parts of it. |
| [Joo and co-authors, government response budget](https://pmc.ncbi.nlm.nih.gov/articles/PMC6560634/) | response_cleanup | USD 860,000,000 (2015) | Central government budget for MERS response; treatment claims were only $12M. |
