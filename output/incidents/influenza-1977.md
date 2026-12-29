# 1977 'Russian' influenza (H1N1 re-emergence)

`influenza-1977` · biological · started 1977-05 · confidence low

An H1N1 strain nearly identical to early-1950s viruses reappeared in 1977, most likely from a vaccine trial or laboratory handling, and mainly infected people under 26.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $0 | $3.82B | $15.3B |
| Loss to society | $0 | $3.82B | $15.3B |
| Loss to those harmed, lives and injuries priced | $0 | $3.82B | $9.94T |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | World output below the path without influenza: output_loss | 0.0 | 3,819.2 | 15,276.9 | 1 | assumed |
| 2 | Treatment of the sick: health_care | not measured | not measured | not measured | 1 |  |

### 1. World output below the path without influenza

All influenza pandemics here use one method: world output of the year (Maddison, in 1990 international dollars) times the share of a year of output that was lost. The share is the middle of the published range. No share was ever published for 1977. The nearest case is 2009, also a mild pandemic of the young: 0.014 to 0.085 percent, middle 0.034 percent. In 1977 almost only people under about 26 fell ill, about a quarter of the workers, so central takes a quarter of that share. High takes all of it. The range includes no effect, and low is zero. World output in 1977 was about $18.1T, read between 1973 and 1998. This is a shortfall against a path without the epidemic. It is not a loss traced to victims.

| | Formula | Gives | Stored, USD of 1990 |
|---|---|---|---|
| low | `gap_low` | 0 | 0 |
| central | `world_output_1977 * geomean(drop_2009_low, drop_2009_high) * workers_at_risk` | 1,550,232,266 | 1,550,000,000 |
| high | `world_output_1977 * geomean(drop_2009_low, drop_2009_high)` | 6,200,929,066 | 6,200,000,000 |

To 2025 US dollars: multiply by 2.4640 (US consumer prices).

### 2. Treatment of the sick

Treatment of the sick worldwide. No figure for the whole epidemic was found.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `gap_low` | 0 | 1990 international dollars | **Our judgement.** Nobody has measured an effect. The pandemic of 1968 left none that could be seen, and this one was milder. |
| `world_output_1973` | 16,059,180,000,000 | 1990 international dollars | [Maddison, The World Economy, table B-18](https://www.theworldeconomy.org/MaddisonTables/MaddisontableB-18.pdf) “World \| 2 704 782 \| 5 336 101 \| 16 059 180 \| 33 725 635” Columns 1913, 1950, 1973 and 1998 of the row for the world, in millions. |
| `world_output_1998` | 33,725,635,000,000 | 1990 international dollars | [Maddison, The World Economy, table B-18](https://www.theworldeconomy.org/MaddisonTables/MaddisontableB-18.pdf) “World \| 2 704 782 \| 5 336 101 \| 16 059 180 \| 33 725 635” Columns 1913, 1950, 1973 and 1998 of the row for the world, in millions. |
| `world_output_1977` | 18,083,448,308,457 | 1990 international dollars | `world_output_1973 * (world_output_1998 / world_output_1973) ** (4 / 25)` Between the two years of the table, at constant growth. |
| `us_work_lost_2009` | 2,000,000,000 | USD | [Duarte and co-authors, RAND working paper WR-1176, 2016](https://www.rand.org/content/dam/rand/pubs/working_papers/WR1100/WR1176/RAND_WR1176.pdf) “we calculate that the pandemic would have led to a labor productivity loss of approximately $2 billion” United States, from sick leave measured in Chile in 2009. |
| `us_output_2009` | 14,478,067,000,000 | USD | [World Bank, GDP of the United States in current dollars](https://api.worldbank.org/v2/country/US/indicator/NY.GDP.MKTP.CD?format=json) 2009. |
| `drop_2009_low` | 0.00013814 | share | `us_work_lost_2009 / us_output_2009` 0.014 percent, the smallest share published for any pandemic here. |
| `korea_cost_share` | 0.0014 | share of output | [Study of the cost of the 2009 influenza in Korea, 2013](https://pubmed.ncbi.nlm.nih.gov/23240778) “The annual socioeconomic costs of the 2009 pandemic H1N1 influenza were US$1.09 billion (0.14% of the national GDP)” Health insurance claims of 3.1 million patients. |
| `korea_work_part` | 0.608 | share | [Study of the cost of the 2009 influenza in Korea, 2013](https://pubmed.ncbi.nlm.nih.gov/23240778) “The indirect costs totaled US$662.5 million (60.8% of total cost)” Lost work. The abstract does not say whether lost earnings of the dead are inside; with few deaths they are small. |
| `drop_2009_high` | 0.0008512 | share | `korea_cost_share * korea_work_part` 0.085 percent. |
| `workers_at_risk` | 0.25 | share | **Our judgement.** Almost only people under about 26 fell ill, because older ones had met the same virus before 1957. They were about a quarter of the workers. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| World output below the path without influenza | The share of 2009, cut to a quarter, stands for 1977. | There is no study of 1977. | Zero. | −$3.82B |
| Treatment of the sick | Not measured. | No figure for the whole epidemic was found. |  |  |

## Lives and injuries

Deaths: not known / not known / 700000 (low / central / high). No reliable count. The widely repeated 700,000 deaths is disputed: Debarre and Huneman (PLOS Pathogens, December 2026) trace it to a probable line-shift error that moved the 1968 figure onto 1977, and say excess deaths in 1977-78 were not remarkable. The high value is that disputed figure.

Serious injuries: not known (low / central / high). No count compiled.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Descendants of this strain circulated until 2009, so the full health cost over 32 years is larger than any 1977-78 figure and has not been estimated.
