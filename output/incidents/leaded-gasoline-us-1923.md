# Leaded gasoline, United States (components are one year, 2015)

`leaded-gasoline-us-1923` · product_health · started 1923 · confidence low

Tetraethyl lead in petrol exposed most Americans born from 1950 to 1980 to lead levels that reduce childhood IQ.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $121B | $428B | $1.04T |
| Loss to society | $121B | $428B | $1.04T |
| Loss to those harmed, lives and injuries priced | $121B | $428B | $1.04T |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Lower earnings after childhood lead: output_loss | 121,025.6 | 427,868.2 | 1,044,541.8 | 1 | calculated |

### 1. Lower earnings after childhood lead

Earnings lost in one year, 2015, by people born 1940 to 1995 (219 million, aged 20 to 75), who were children while leaded petrol was sold. McFarland 2022 gives the IQ points lost to all childhood lead, 3.67 on average for these people. The same study relates blood lead of children in the national surveys of 1976 to 1993 to petrol lead; without petrol 0.87 points would have been lost. The rest is 2.80 points or 76 percent. That may include lead from paint, pipes and food cans, which fell in the same years, and the US EPA put the petrol part at about half in 1985. Central takes the middle of the two, 63 percent. Times 1.4 percent of earnings a point (Lin, Lutter and Ruhm 2018, the estimate used by the review of Grosse and Zhou 2021), times $9.7 trillion of pay to employees in 2015. Low takes half of all blood lead as the petrol part (US EPA 1985) and 0.5 percent a point. High counts all lead above the level of children born just after the ban, 86 percent, and 2.5 percent a point. The effect on earnings is disputed.

| | Formula | Gives | Stored, USD of 2015 |
|---|---|---|---|
| low | `points_per_adult * share_half * effect_low * labour_income` | 89,077,528,220 | 89,100,000,000 |
| central | `mean(points_petrol, points_per_adult * share_half) * effect * labour_income` | 314,891,088,720 | 315,000,000,000 |
| high | `(points_per_adult - exposed_after_ban * points_5_to_9) * effect_high * labour_income` | 768,557,146,876 | 769,000,000,000 |

To 2025 US dollars: multiply by 1.3583 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `points_all` | 824,097,690 | IQ points | [McFarland, Hauer and Reuben 2022](https://www.pnas.org/doi/10.1073/pnas.2118631119) “a total loss of 824,097,690 IQ points” Everybody alive in the US in 2015, from all childhood lead. We reproduce this total from the tables of the study. |
| `people_working_age` | 219,197,384 | people | [McFarland, Hauer and Reuben 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC8931364/) Born 1940 to 1995, so 20 to 75 years old in 2015. Sum of the eleven birth cohorts in table 2. |
| `later_born_exposed` | 4,904,920 | people | [McFarland, Hauer and Reuben 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC8931364/) Born 1996 to 2015 and over 5 micrograms of lead per decilitre of blood in childhood: 2,752,836 + 1,275,797 + 588,995 + 287,292. |
| `points_5_to_9` | 3.8475 | IQ points a person | [McFarland, Hauer and Reuben 2022](https://www.pnas.org/doi/suppl/10.1073/pnas.2118631119/suppl_file/pnas.2118631119.sapp.pdf) Blood lead of 5 to 9.9: the middle, 7.5, times 0.513 points for each microgram. |
| `points_10_to_14` | 4.7975 | IQ points a person | [McFarland, Hauer and Reuben 2022](https://www.pnas.org/doi/suppl/10.1073/pnas.2118631119/suppl_file/pnas.2118631119.sapp.pdf) Blood lead of 10 to 14.9. Worked out by us from the loss for each microgram in the study. |
| `points_15_to_19` | 5.7475 | IQ points a person | [McFarland, Hauer and Reuben 2022](https://www.pnas.org/doi/suppl/10.1073/pnas.2118631119/suppl_file/pnas.2118631119.sapp.pdf) Blood lead of 15 to 19.9. Worked out the same way. |
| `no_petrol_under_5` | 0.87 | share of children | [McFarland, Hauer and Reuben 2022](https://www.pnas.org/doi/suppl/10.1073/pnas.2118631119/suppl_file/pnas.2118631119.sapp.pdf) Share of children aged 1 to 5 with blood lead under 5 if no leaded petrol were sold. Table S2, a regression of the national blood surveys of 1976 to 1993 on petrol lead. |
| `no_petrol_5_to_9` | 0.13 | share of children | [McFarland, Hauer and Reuben 2022](https://www.pnas.org/doi/suppl/10.1073/pnas.2118631119/suppl_file/pnas.2118631119.sapp.pdf) The same, 5 to 9.9. |
| `no_petrol_10_to_14` | 0.07 | share of children | [McFarland, Hauer and Reuben 2022](https://www.pnas.org/doi/suppl/10.1073/pnas.2118631119/suppl_file/pnas.2118631119.sapp.pdf) The same, 10 to 14.9. |
| `no_petrol_15_to_19` | 0.02 | share of children | [McFarland, Hauer and Reuben 2022](https://www.pnas.org/doi/suppl/10.1073/pnas.2118631119/suppl_file/pnas.2118631119.sapp.pdf) The same, 15 to 19.9. The higher classes are zero. The four shares add up to 1.09, so the formula divides by their sum. |
| `points_per_adult` | 3.67352 | IQ points a person | `(points_all - later_born_exposed * points_5_to_9) / people_working_age` Average loss of people of working age, from all lead. |
| `points_without_petrol` | 0.872431 | IQ points a person | `(no_petrol_5_to_9 * points_5_to_9 + no_petrol_10_to_14 * points_10_to_14 + no_petrol_15_to_19 * points_15_to_19) / (no_petrol_under_5 + no_petrol_5_to_9 + no_petrol_10_to_14 + no_petrol_15_to_19)` What would have been lost to paint, pipes, food cans and industry alone. |
| `points_petrol` | 2.80109 | IQ points a person | `points_per_adult - points_without_petrol` The part from petrol, 76 percent of the total. |
| `share_half` | 0.5 | share of blood lead | [US EPA 1985, Costs and Benefits of Reducing Lead in Gasoline](https://www.crywolfproject.org/sites/default/files/Costs%20and%20Benefits%20of%20Reducing%20Lead%20in%20Gasoline.pdf) “during the 1970s, gasoline was responsible on average for about half of the lead in blood” Low case. Isotope studies give floors below this: at least 38 percent in children of Washington in 1983 (Tera 1985). Schwartz and Pitcher 1989 give over half, https://osti.gov/etdeweb/biblio/6800125. |
| `exposed_after_ban` | 0.131 | share of children | [McFarland, Hauer and Reuben 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC8931364/) “1996–2000 \| 15–19 \| 2,752,836 \| 13.1” Children born 1996 to 2000, after the ban, who still had over 5. High case: this stands for all lead that did not come from petrol. |
| `effect` | 0.014 | share of earnings a point | [Grosse and Zhou 2021, review](https://pmc.ncbi.nlm.nih.gov/articles/PMC8146900) “conservative published estimate of a 1.4% difference in market productivity per IQ point” From Lin, Lutter and Ruhm 2018, which allows for family background. |
| `effect_low` | 0.005 | share of earnings a point | [Grosse and Zhou 2021, review](https://pmc.ncbi.nlm.nih.gov/articles/PMC8146900) “vary from 0.5% to 2.5% per IQ point” Low end of the published range. |
| `effect_high` | 0.025 | share of earnings a point | [Grosse and Zhou 2021, review](https://pmc.ncbi.nlm.nih.gov/articles/PMC8146900) “vary from 0.5% to 2.5% per IQ point” High end of the published range. |
| `labour_income` | 9,699,419,000,000 | USD of 2015 | [US Bureau of Economic Analysis, compensation of employees](https://fred.stlouisfed.org/data/A033RC1A027NBEA) “2015-01-01 \| 9699.419” |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Lower earnings after childhood lead | The petrol part is 63 percent of the IQ points lost, the middle of two published shares. | A regression of the national blood surveys on petrol lead gives 76 percent, but other sources of lead fell in the same years. The US EPA wrote about half in 1985. | 76 percent, as the regression gives. *Disputed:* A reviewer would say that cans, paint and pipes also lost their lead in these years. Isotope studies prove only smaller shares. | +$88.9B |
| Lower earnings after childhood lead | The petrol part is 63 percent of the IQ points lost, the middle of two published shares. | A regression of the national blood surveys on petrol lead gives 76 percent, but other sources of lead fell in the same years. The US EPA wrote about half in 1985. | Half, as the US EPA wrote in 1985. | −$88.9B |
| Lower earnings after childhood lead | Earnings fall by 1.4 percent for each IQ point. | A review chose this estimate because it allows for family background. | The middle of the published range of 0.5 to 2.5 percent. *Disputed:* A reviewer would doubt that the link between IQ and earnings is wholly causal. | −$86.1B |
| Lower earnings after childhood lead | Earnings fall by 1.4 percent for each IQ point. | Studies that do not allow for family background give more. | 2 percent, as in a study of all lead exposure in 2019 (Larsen and Sanchez-Triana 2023, https://www.thelancet.com/journals/lanplh/article/PIIS2542-5196(23)00166-3/fulltext). | +$183B |
| the whole record | The amount is one year, 2015. Losses since 1923 are not added up. | The total for the whole period is in the trillions and rests almost wholly on the assumed effect on earnings. | Add up all years. | not worked out |
| the whole record | People born 1940 to 1995 are covered. Those born later are left out. | Lead was taken out of petrol by 1996. Hardly any of the people born later worked in 2015. | Count the few who did. | not worked out |
| the whole record | People who came to the US as adults are treated like those who grew up there. | The study does the same. | Leave them out. Many grew up in countries that also used leaded petrol. | not worked out |
| the whole record | Heart disease and its deaths are not counted. | The death counts come from models and vary sixfold between studies. | A row without an amount. | not worked out |

## Lives and injuries

Deaths: not known (low / central / high). Heart-disease deaths attributed to lead are model-based and vary sixfold between studies.

Serious injuries: not known (low / central / high). Average loss 2.6 IQ points per person alive in 2015 (McFarland). The loss row uses 3.67 points for people of 20 to 75 years, of which 2.3 are from petrol.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Annual figure. The whole-period total is in the trillions and depends almost entirely on the assumed earnings effect per IQ point.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [McFarland, Hauer and Reuben, PNAS (IQ points, no dollars)](https://www.pnas.org/doi/10.1073/pnas.2118631119) | gdp_output | USD 250,000,000,000 (2015) | Dollar amount worked out by us from the source. The paper gives 824 million IQ points lost (2.6 per person) from all childhood lead, not dollars. The amount is our conversion: 2.6 points x 1% of earnings per point x about $9.7T of US labour income in 2015 = $250B a year. |
| [Larsen and Sanchez-Triana, Lancet Planetary Health (global, all lead, 2019)](https://www.thelancet.com/journals/lanplh/article/PIIS2542-5196(23)00166-3/fulltext) | total_economic | USD 6,000,000,000,000 (2019) | World, all lead sources, one year. $4.6T (77%) is 5,545,000 heart-disease deaths at an average of about $830,000 each; that death count is six times the Global Burden of Disease figure. Non-mortality remainder $1.4T is lost lifetime income from IQ, at 2% of income per IQ point. Leaded petrol is only part of today's exposure. |
