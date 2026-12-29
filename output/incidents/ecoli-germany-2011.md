# E. coli O104:H4 outbreak, Germany

`ecoli-germany-2011` · product_health · started 2011-05 · confidence medium

Sprouts grown from contaminated Egyptian fenugreek seed infected nearly 4,000 people; officials first blamed Spanish cucumbers by mistake.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $506M | $1.23B | $1.78B |
| Loss to society | $281M | $661M | $967M |
| Loss to those harmed, lives and injuries priced | $676M | $2.27B | $5.63B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Lost sales of vegetable growers: business_interruption | 450.2 | 1,135.6 | 1,619.7 | 0.5 | adjusted |
| 2 | Hospital and kidney care: health_care | 55.7 | 92.7 | 157.4 | 1 | calculated |

### 1. Lost sales of vegetable growers

Vegetable growers lost 812.6M euros of sales in the first two weeks (European Commission review). The crops were ripe and few costs were saved, so we take 70 percent. Low is the 226M euros of destroyed or unharvested crops that growers declared. The European Union repaid 227M euros of it. Shoppers bought other food.

| | Formula | Gives | Stored, EUR of 2011 |
|---|---|---|---|
| low | `declared_damage` | 226,200,000 | 226,000,000 |
| central | `growers_sales * margin_growers` | 568,820,000 | 570,000,000 |
| high | `growers_sales` | 812,600,000 | 813,000,000 |

To 2025 US dollars: divide by 0.7184 EUR for a dollar, then multiply by 1.4312 (US consumer prices).

### 2. Hospital and kidney care

855 patients with kidney failure at $31,000 and 1,613 other hospital patients at $5,600 (US unit costs for this disease, Frenzen 2005, 2003 dollars), plus lifetime kidney treatment at $620,000 for 3.3 percent of the first group (same study). The costly drugs used in 2011 are not priced apart. Low and high are the standard range for estimates (0.6 and 1.7 times).

| | Formula | Gives | Stored, USD of 2011 |
|---|---|---|---|
| low | `((kidney_patients * cost_kidney + hospital_share * other_cases * cost_other + kidney_patients * lasting_share * cost_lasting) * cpi(2003, 2011)) * range_estimate_low` | 38,904,500 | 38,900,000 |
| central | `(kidney_patients * cost_kidney + hospital_share * other_cases * cost_other + kidney_patients * lasting_share * cost_lasting) * cpi(2003, 2011)` | 64,840,833 | 64,800,000 |
| high | `((kidney_patients * cost_kidney + hospital_share * other_cases * cost_other + kidney_patients * lasting_share * cost_lasting) * cpi(2003, 2011)) * range_estimate_high` | 110,229,416 | 110,000,000 |

To 2025 US dollars: multiply by 1.4312 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `growers_sales` | 812,600,000 | EUR of 2011 | [European Commission review, as reported by Food Safety News](https://www.foodsafetynews.com/2012/07/eu-tallies-human-economic-damages-from-o104-outbreak/) “losses totaled 812.6 million euros” Growers in all of the European Union, first two weeks. |
| `margin_growers` | 0.7 | share of sales | **Our judgement.** The crops were ripe and few costs were saved. |
| `declared_damage` | 226,200,000 | EUR of 2011 | [European Commission review, as reported by Food Safety News](https://www.foodsafetynews.com/2012/07/eu-tallies-human-economic-damages-from-o104-outbreak/) “declared damages of 226.2 million euros” |
| `kidney_patients` | 855 | people | [Robert Koch Institute, final report 2011](https://edoc.rki.de/bitstream/handle/176904/163/23NXL3JomOyAA.pdf) “A total of 855 cases of HUS and 2,987 cases of acute gastroenteritis” |
| `other_cases` | 2,987 | people | [Robert Koch Institute, final report 2011](https://edoc.rki.de/bitstream/handle/176904/163/23NXL3JomOyAA.pdf) |
| `hospital_share` | 0.54 | share of other cases | [Robert Koch Institute, Abschlussbericht 2011](https://edoc.rki.de/bitstream/handle/176904/162/262b4Pk2TGGs.pdf?isAllowed=y&sequence=1) “bei EHEC für 54% übermittelt” Gives the 1,613 of the basis. |
| `cost_kidney` | 30,998 | USD of 2003 a patient | [Frenzen, Drake and Angulo 2005](https://doi.org/10.4315/0362-028x-68.12.2623) “26 \| 441 \| 5,599 \| 30,998” |
| `cost_other` | 5,599 | USD of 2003 a patient | [Frenzen, Drake and Angulo 2005](https://doi.org/10.4315/0362-028x-68.12.2623) |
| `lasting_share` | 0.033 | share of kidney patients | [Frenzen, Drake and Angulo 2005](https://doi.org/10.4315/0362-028x-68.12.2623) “the mean proportion of surviving patients who developed ESRD (3.3%)” The basis says about 3 percent. |
| `cost_lasting` | 620,000 | USD of 2003 a patient | [Frenzen, Drake and Angulo 2005](https://doi.org/10.4315/0362-028x-68.12.2623) Lifetime medical care: $6.2M for 10 patients. The basis does not state the amount. |

Standard values from `data/cost_model.toml`: `range_estimate_high` = 1.7, `range_estimate_low` = 0.6.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Lost sales of vegetable growers | 70 percent of the lost sales is loss. | The crops were ripe and few costs were saved. | The standard margin for other business. | −$488M |
| Hospital and kidney care | US unit costs stand for German hospitals. | The study is for this disease. | German hospital prices. | not worked out |

## Lives and injuries

Deaths: 53 / 53 / 54 (low / central / high). McEvoy, citing the European Food Safety Authority.

Serious injuries: 820 / 2415 / 2433 (low / central / high). 855 patients with kidney failure and 54 percent of 2,987 others were in hospital (Robert Koch Institute), less 53 deaths. Low: survivors of kidney failure.

Priced at 10 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Median age at death was 74 years for patients with kidney failure and 83 for the others (Robert Koch Institute), about 10 remaining years of life on average.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [World Health Organization, as cited by Swiss Re](https://www.swissre.com/dam/jcr:53d2ac5b-4497-4c63-957f-9e2827fc7788/Food_safety_in_a_globalised_world_final.pdf) | total_economic | USD 1,300,000,000 (2011) | Losses to farmers and industry. No published method. Emergency aid of $236M (227M euros) compensates part of the same loss and must not be added. |
| [European Commission, lessons learned (Food Safety News)](https://www.foodsafetynews.com/2012/07/eu-tallies-human-economic-damages-from-o104-outbreak/) | business_interruption | EUR 812,600,000 (2011) | Fruit and vegetable growers in the European Union. 226.2M euros of declared crop damage is inside. |
