# Cigarette smoking, United States (components are one year, 2018)

`tobacco-us-1950` · product_health · started 1950 · confidence medium

Cigarettes sold with concealed knowledge of their harm. The components below cover the single year 2018.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $245B | $475B | $684B |
| Loss to society | $245B | $475B | $684B |
| Loss to those harmed, lives and injuries priced | $621B | $1.39T | $3.24T |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Health care, one year: health_care | 132,312.2 | 309,497.7 | 370,397.2 | 1 | adjusted |
| 2 | Lost work of living smokers, one year: output_loss | 112,721.8 | 165,903.1 | 313,215.8 | 1 | adjusted |

### 1. Health care, one year

CDC-derived figure for 2014 moved to 2018 dollars. It takes 11.7 percent of all health spending as caused by smoking. Earlier studies range from 5 to 14 percent; low and high use these shares.

| | Formula | Gives | Stored, USD of 2018 |
|---|---|---|---|
| low | `health_2018 * smoking_share_low / smoking_share` | 103,162,393,162 | 103,200,000,000 |
| central | `health_2018` | 241,400,000,000 | 241,400,000,000 |
| high | `health_2018 * smoking_share_high / smoking_share` | 288,854,700,855 | 288,900,000,000 |

To 2025 US dollars: multiply by 1.2821 (US consumer prices).

### 2. Lost work of living smokers, one year

Shrestha and co-authors 2022: $184.9B in 2018 (interval $125.6B to $244.3B) for living smokers: absence $9.4B, reduced work $46.8B, lost housework $12.8B, unable to work $116.0B. Lost earnings from early death ($180B) are a separate figure and are left out. The authors say the method probably overstates; our central value takes 70 percent. Low is 70 percent of the lower end of the interval. High is the upper end as published.

| | Formula | Gives | Stored, USD of 2018 |
|---|---|---|---|
| low | `work_published_low * work_share` | 87,920,000,000 | 87,920,000,000 |
| central | `work_published * work_share` | 129,430,000,000 | 129,400,000,000 |
| high | `work_published_high` | 244,300,000,000 | 244,300,000,000 |

To 2025 US dollars: multiply by 1.2821 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `health_2018` | 241,400,000,000 | USD | [CDC authors, Shrestha and co-authors 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC10108669/) “$226.7 billion in 2014 ($241.4 billion in 2018 dollars)” The level of 2014 at the prices of 2018. |
| `work_published` | 184,900,000,000 | USD | [CDC authors, Shrestha and co-authors 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC10108669/) “morbidity-related productivity losses attributable to cigarette smoking in the U.S. in 2018 was $184.9 billion” Published interval $125.6B to $244.3B. |
| `work_share` | 0.7 | share | **Our judgement.** The authors say that the method probably overstates. The 70 percent is ours. |
| `smoking_share` | 0.117 | share | [Xu and co-authors 2021, Preventive Medicine](https://www.sciencedirect.com/science/article/abs/pii/S0091743521001134?via%3Dihub=) “Cigarette smoking contributed to 11.7% (more than $225 billion) of annual healthcare spending in the U.S. in 2014” The share behind the $226.7B of 2014. |
| `smoking_share_low` | 0.05 | share | [Xu and co-authors 2021, Preventive Medicine](https://www.sciencedirect.com/science/article/abs/pii/S0091743521001134?via%3Dihub=) “smoking-attributable healthcare spending fractions ranging from 5% to 14%” Earlier studies, lowest. |
| `smoking_share_high` | 0.14 | share | [Xu and co-authors 2021, Preventive Medicine](https://www.sciencedirect.com/science/article/abs/pii/S0091743521001134?via%3Dihub=) “smoking-attributable healthcare spending fractions ranging from 5% to 14%” Earlier studies, highest. |
| `work_published_low` | 125,600,000,000 | USD | [CDC authors, Shrestha and co-authors 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC10108669/) Lower end of the published interval. |
| `work_published_high` | 244,300,000,000 | USD | [CDC authors, Shrestha and co-authors 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC10108669/) Upper end of the published interval. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Lost work of living smokers, one year | About 70 percent of the published figure is used. | The authors say that the method probably overstates. | Use the published figure. | +$71.2B |
| Health care, one year | Yearly spending on sick smokers counts in full. | The other costs in the data set are also yearly spending on people who are ill. People who die earlier need less care later, which this leaves out. | Use lifetime spending. | not worked out |
| Lost work of living smokers, one year | Lost earnings from early death, $180B, are left out. | Deaths are counted separately. |  |  |
| the whole record | One year stands for the record. It is not added to the events. | It is a yearly flow and serves only as a scale reference. |  |  |

## Lives and injuries

Deaths: not known / 527736 / not known (low / central / high). Per year: 527,736 premature deaths (Nargis and co-authors, Lancet Public Health 2022).

Serious injuries: not known (low / central / high). Not counted: 16 million adults live with a disease caused by smoking (Nargis), which is a stock of ill people and not a yearly number of new hospital cases.

Priced at 11.5 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Annual figure, not an event. Exclude from event counts and use only as a scale reference. Years per death: 5.1 million years of life lost over 443,000 deaths a year (CDC, 2000-2004). People living with a smoking disease are not counted as injuries.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [CDC authors, Shrestha and co-authors](https://pmc.ncbi.nlm.nih.gov/articles/PMC10108669/) | total_economic | USD 606,000,000,000 (2018) | 2018. Health care $241.4B; lost work of living smokers and ex-smokers $184.9B; lost earnings from early death $180B (30% of the total). Deaths are valued at earnings, not at a value of statistical life (about $340,000 each on 527,736 deaths). With $10M per life the same deaths would add about $5.3T. Most of the harm falls on smokers themselves. |
