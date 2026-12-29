# 1968-69 influenza pandemic (H3N2)

`influenza-1968` · biological · started 1968 · confidence low

H3N2 influenza spread worldwide; mortality was lower than 1957 and no output effect has been detected.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $0 | $36.7B | $310B |
| Loss to society | $0 | $36.7B | $310B |
| Loss to those harmed, lives and injuries priced | $372B | $1.84T | $10.4T |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | World output below the path without influenza: output_loss | 0.0 | 36,713.8 | 310,465.6 | 1 | calculated |
| 2 | Treatment of the sick: health_care | not measured | not measured | not measured | 1 |  |

### 1. World output below the path without influenza

All influenza pandemics here use one method: world output of the year (Maddison, in 1990 international dollars) times the share of a year of output that was lost. The share is the middle of the published range. For 1968 the range includes no effect at all: in Canada not even absence from work rose (James and Sargent, 2007). The upper end is 1 percent, a model of the US Congressional Budget Office for a pandemic of this type. A geometric mean with zero is zero, so the lower end is replaced by the smallest share published for any influenza pandemic here, 0.014 percent (2009). Central is then 0.12 percent. Low is zero. World output in 1968 was about $12.6T, read between 1950 and 1973. This is a shortfall against a path without the epidemic. It is not a loss traced to victims.

| | Formula | Gives | Stored, USD of 1990 |
|---|---|---|---|
| low | `gap_low` | 0 | 0 |
| central | `world_output_1968 * geomean(smallest_share, drop_high)` | 14,854,617,740 | 14,900,000,000 |
| high | `world_output_1968 * drop_high` | 126,386,816,168 | 126,000,000,000 |

To 2025 US dollars: multiply by 2.4640 (US consumer prices).

### 2. Treatment of the sick

Treatment of the sick worldwide. No figure for the whole epidemic was found.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `gap_low` | 0 | 1990 international dollars | **Our judgement.** No effect on output or even on absence from work was found in Canada (James and Sargent, 2007). |
| `world_output_1950` | 5,336,101,000,000 | 1990 international dollars | [Maddison, The World Economy, table B-18](https://www.theworldeconomy.org/MaddisonTables/MaddisontableB-18.pdf) “World \| 2 704 782 \| 5 336 101 \| 16 059 180 \| 33 725 635” Columns 1913, 1950, 1973 and 1998 of the row for the world, in millions. |
| `world_output_1973` | 16,059,180,000,000 | 1990 international dollars | [Maddison, The World Economy, table B-18](https://www.theworldeconomy.org/MaddisonTables/MaddisontableB-18.pdf) “World \| 2 704 782 \| 5 336 101 \| 16 059 180 \| 33 725 635” Columns 1913, 1950, 1973 and 1998 of the row for the world, in millions. |
| `world_output_1968` | 12,638,681,616,818 | 1990 international dollars | `world_output_1950 * (world_output_1973 / world_output_1950) ** (18 / 23)` Between the two years of the table, at constant growth. |
| `drop_high` | 0.01 | share | [US Congressional Budget Office, December 2005, revised July 2006](https://www.cbo.gov/sites/default/files/109th-congress-2005-2006/reports/12-08-birdflu.pdf) “the pandemic reduces real GDP by a modest amount, about 1 percent relative to what would have happened without a pandemic” A model for a pandemic like 1957 or 1968, for the United States. |
| `us_work_lost_2009` | 2,000,000,000 | USD | [Duarte and co-authors, RAND working paper WR-1176, 2016](https://www.rand.org/content/dam/rand/pubs/working_papers/WR1100/WR1176/RAND_WR1176.pdf) “we calculate that the pandemic would have led to a labor productivity loss of approximately $2 billion” United States, from sick leave measured in Chile in 2009. |
| `us_output_2009` | 14,478,067,000,000 | USD | [World Bank, GDP of the United States in current dollars](https://api.worldbank.org/v2/country/US/indicator/NY.GDP.MKTP.CD?format=json) 2009. |
| `smallest_share` | 0.00013814 | share | `us_work_lost_2009 / us_output_2009` 0.014 percent, the smallest share published for any influenza pandemic in this data set (2009). It stands for an effect that is too small to see. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| World output below the path without influenza | A small share is used although no effect was detected. | Data of that time could not show an effect below about a tenth of a percent. Zero is the low value. | Zero. *Disputed:* A reviewer would enter zero, or leave the row without an amount. | −$36.7B |
| Treatment of the sick | Not measured. | No figure for the whole epidemic was found. |  |  |

## Lives and injuries

Deaths: 500000 / 1000000 / 2000000 (low / central / high). James and Sargent give global mortality of around 0.3 per 1,000 (about 1 million on 3.5 billion people). CBO gives 34,000 US deaths.

Serious injuries: not known (low / central / high). No count compiled.

Priced at 12 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

No effect on output was ever measured. The central value stands for one too small to see, and zero is the low value. The record is kept so the count of pandemics is complete.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Congressional Budget Office (forward estimate for a 1957/1968-type pandemic)](https://www.cbo.gov/sites/default/files/cbofiles/ftpdocs/69xx/doc6946/12-08-birdflu.pdf) | gdp_output | USD 120,000,000,000 (2004) | Model assumption for the US, about 1% of GDP. |
