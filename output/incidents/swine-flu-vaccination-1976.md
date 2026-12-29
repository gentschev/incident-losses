# 1976 US swine flu vaccination programme

`swine-flu-vaccination-1976` · biological · started 1976-02 · confidence medium

After one soldier died of a swine-type flu at Fort Dix, the US vaccinated about 45 million people. No pandemic came, and the vaccine was linked to several hundred cases of Guillain-Barre paralysis.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $78.6M | $153M | $206M |
| Loss to society | $78.6M | $153M | $206M |
| Loss to those harmed, lives and injuries priced | $131M | $439M | $1.47B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Medical care of paralysis cases: health_care | 18.1 | 30.2 | 40.6 | 1 | calculated |
| 2 | Lost work of paralysis cases: output_loss | 33.6 | 55.9 | 75.2 | 1 | calculated |
| 3 | Lawyers and claims handling: legal_admin | 26.9 | 67.3 | 89.8 | 1 | calculated |
| 4 | Payments on vaccine claims: death_injury_compensation (beside the loss, not added) | 269.4 | 269.4 | 335.2 | 0 | adopted |

### 1. Medical care of paralysis cases

396 cases of Guillain-Barré paralysis caused by the vaccine (8.8 for each million of 45 million people, Institute of Medicine) times $44,700 of medical cost each: 14 percent of $318,966 (Frenzen 2008). High counts all 532 cases among vaccinated people. Low is 0.6 times the central amount.

| | Formula | Gives | Stored, USD of 2004 |
|---|---|---|---|
| low | `cases * range_estimate_low * cost_case * medical_share` | 10,610,085 | 10,600,000 |
| central | `cases * cost_case * medical_share` | 17,683,475 | 17,700,000 |
| high | `cases_high * cost_case * medical_share` | 23,756,588 | 23,800,000 |

To 2025 US dollars: multiply by 1.7045 (US consumer prices).

### 2. Lost work of paralysis cases

The same cases times about $83,000 of lost work: $318,966 less medical cost and less the value of deaths, about 60 percent of the total by the author's own account.

| | Formula | Gives | Stored, USD of 2004 |
|---|---|---|---|
| low | `cases * range_estimate_low * cost_case * (1 - medical_share - death_share)` | 19,704,444 | 19,700,000 |
| central | `cases * cost_case * (1 - medical_share - death_share)` | 32,840,739 | 32,800,000 |
| high | `cases_high * cost_case * (1 - medical_share - death_share)` | 44,119,377 | 44,100,000 |

To 2025 US dollars: multiply by 1.7045 (US consumer prices).

### 3. Lawyers and claims handling

A quarter (10 to 33 percent) of $90M paid on about 4,000 claims against the government.

| | Formula | Gives | Stored, USD of 1985 |
|---|---|---|---|
| low | `legal_injury_low * claims_paid` | 9,000,000 | 9,000,000 |
| central | `legal_injury_central * claims_paid` | 22,500,000 | 22,500,000 |
| high | `legal_injury_high * claims_paid` | 29,700,000 | 30,000,000 |

To 2025 US dollars: multiply by 2.9930 (US consumer prices).

### 4. Payments on vaccine claims

Paid by the US government to people injured by the vaccine. The source says "more than $90 million", so high is 1.25 times that.

| | Formula | Gives | Stored, USD of 1985 |
|---|---|---|---|
| low | `claims_paid` | 90,000,000 | 90,000,000 |
| central | `claims_paid` | 90,000,000 | 90,000,000 |
| high | `claims_paid * range_reported_high` | 112,500,000 | 112,000,000 |

To 2025 US dollars: multiply by 2.9930 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `risk_per_million` | 8.8 | cases per million vaccinated | [Institute of Medicine](https://www.ncbi.nlm.nih.gov/books/NBK222009/) Attributable risk. With 45 million vaccinated it gives 396 cases. |
| `vaccinated_millions` | 45 | million people | [Institute of Medicine](https://www.ncbi.nlm.nih.gov/books/NBK222009/) “about 45 million people in the civilian population were vaccinated” |
| `cases_high` | 532 | cases | [Institute of Medicine](https://www.ncbi.nlm.nih.gov/books/NBK222009/) “532 were considered vaccinated with the A/New Jersey/76 influenza vaccine prior to their GBS onset” All cases among vaccinated people. |
| `cost_case` | 318,966 | USD of 2004 a case | [Frenzen 2008, Neurology](https://pubmed.ncbi.nlm.nih.gov/18591502/) “The mean cost per patient with GBS was $318,966” |
| `medical_share` | 0.14 | share | [Frenzen 2008, Neurology](https://pubmed.ncbi.nlm.nih.gov/18591502/) “$0.2 billion (14%) in direct medical costs” |
| `death_share` | 0.6 | share | [Reply of the author of the study, August 2008](https://www.neurology.org/doi/10.1212/01.wnl.0000316393.54258.d1) “about 60% of the total cost of GBS is due to deaths” Taken out, because deaths are counted separately. |
| `claims_paid` | 90,000,000 | USD of 1985 | [Institute of Medicine](https://www.ncbi.nlm.nih.gov/books/NBK222009/) “More than $90 million was paid by the government to cover claims on these cases” Price year approximate; payments ran for years. |
| `cases` | 396 | cases | `risk_per_million * vaccinated_millions` Cases caused by the vaccine. |

Standard values from `data/cost_model.toml`: `legal_injury_central` = 0.25, `legal_injury_high` = 0.33, `legal_injury_low` = 0.1, `range_estimate_low` = 0.6, `range_reported_high` = 1.25.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Medical care of paralysis cases | Only harm from the vaccine counts. The cost of the programme itself, $137M, is not a loss row. | No reason on record. The $137M is listed as an outside estimate. |  |  |
| Payments on vaccine claims | All payments are priced in 1985 dollars. | Payments ran for years, so the price year is approximate. |  |  |

## Lives and injuries

Deaths: 1 / 25 / 33 (low / central / high). One soldier at Fort Dix; plus up to 32 deaths among vaccinated Guillain-Barre cases (Keenlyside 1980 via Institute of Medicine), of which about three quarters are taken as attributable (our assumption).

Serious injuries: 300 / 400 / 532 (low / central / high). Attributable risk of 8.8 per million over 45 million vaccinees gives about 400; 532 cases in total had been vaccinated (Institute of Medicine).

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

EVIDENCE ON WHY: overestimation. The virus never spread beyond Fort Dix, so vaccination cannot explain the outcome; the programme stopped in December 1976 with no transmission seen. Claims of $3.2B against about $90M paid is a 35-to-1 gap between claimed and accepted loss.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Sencer and Millar, Emerging Infectious Diseases (CDC)](https://wwwnc.cdc.gov/eid/article/12/1/05-1007_article) | mitigation_pre | USD 137,000,000 (1976) | Programme budget for vaccine and state grants. |
| [Institute of Medicine](https://www.ncbi.nlm.nih.gov/books/NBK222009/) | settlement_compensation | USD 90,000,000 (1985) | Federal payments on vaccine-injury claims; claimants had asked for about $3.2B. Price year is approximate because payments ran for years. |
| [Frenzen, Neurology](https://pubmed.ncbi.nlm.nih.gov/18591502/) | other | USD 318,966 (2004) | Average cost of one case of Guillain-Barré syndrome. About 60 percent is the value of deaths; 14 percent is medical care. |
