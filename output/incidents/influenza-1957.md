# 1957-58 influenza pandemic (H2N2)

`influenza-1957` · biological · started 1957 · confidence low

H2N2 influenza spread worldwide in two waves; attack rates were high and mortality moderate.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $14.7B | $52B | $184B |
| Loss to society | $14.7B | $52B | $184B |
| Loss to those harmed, lives and injuries priced | $536B | $2.03T | $10.3T |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | World output below the path without influenza: output_loss | 14,710.2 | 51,990.7 | 183,815.4 | 1 | calculated |
| 2 | Treatment of the sick: health_care | not measured | not measured | not measured | 1 |  |

### 1. World output below the path without influenza

All influenza pandemics here use one method: world output of the year (Maddison, in 1990 international dollars) times the share of a year of output that was lost. The share is the middle of the published range. For 1957 the published shares run from 0.08 percent, measured from monthly production in Canada (James and Sargent, 2007), to 1 percent, a model of the US Congressional Budget Office for a pandemic of this type. They differ by more than three times, so central is the geometric mean, 0.28 percent. World output in 1957 was about $7.5T, read between 1950 and 1973. This is a shortfall against a path without the epidemic. It is not a loss traced to victims.

| | Formula | Gives | Stored, USD of 1990 |
|---|---|---|---|
| low | `world_output_1957 * drop_canada` | 5,969,586,608 | 5,970,000,000 |
| central | `world_output_1957 * geomean(drop_canada, drop_high)` | 21,105,675,858 | 21,100,000,000 |
| high | `world_output_1957 * drop_high` | 74,619,832,605 | 74,600,000,000 |

To 2025 US dollars: multiply by 2.4640 (US consumer prices).

### 2. Treatment of the sick

Treatment of the sick worldwide. No figure for the whole epidemic was found.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `world_output_1950` | 5,336,101,000,000 | 1990 international dollars | [Maddison, The World Economy, table B-18](https://www.theworldeconomy.org/MaddisonTables/MaddisontableB-18.pdf) “World \| 2 704 782 \| 5 336 101 \| 16 059 180 \| 33 725 635” Columns 1913, 1950, 1973 and 1998 of the row for the world, in millions. |
| `world_output_1973` | 16,059,180,000,000 | 1990 international dollars | [Maddison, The World Economy, table B-18](https://www.theworldeconomy.org/MaddisonTables/MaddisontableB-18.pdf) “World \| 2 704 782 \| 5 336 101 \| 16 059 180 \| 33 725 635” Columns 1913, 1950, 1973 and 1998 of the row for the world, in millions. |
| `world_output_1957` | 7,461,983,260,462 | 1990 international dollars | `world_output_1950 * (world_output_1973 / world_output_1950) ** (7 / 23)` Between the two years of the table, at constant growth. |
| `drop_high` | 0.01 | share | [US Congressional Budget Office, December 2005, revised July 2006](https://www.cbo.gov/sites/default/files/109th-congress-2005-2006/reports/12-08-birdflu.pdf) “the pandemic reduces real GDP by a modest amount, about 1 percent relative to what would have happened without a pandemic” A model for a pandemic like 1957 or 1968, for the United States. |
| `drop_canada` | 0.0008 | share | [James and Sargent, Department of Finance Canada, working paper 2007-04](https://www.publicsafety.gc.ca/lbrr/archives/cn000034577651-eng.pdf) “yielding an annual GDP impact of –0.08 per cent” Canada, from monthly industrial production in 1957. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| World output below the path without influenza | The middle of a measured share and a model is used. | The measured share comes from one country and one series. The model has no data from 1957 behind it. | Use the measured share alone. *Disputed:* A reviewer would prefer the measured share. It would lower this row by more than two thirds. | −$37.3B |
| World output below the path without influenza | World output is read between two years of a table at constant growth. | The table has no figure for 1957. |  |  |
| Treatment of the sick | Not measured. | No figure for the whole epidemic was found. |  |  |

## Lives and injuries

Deaths: 700000 / 1100000 / 2000000 (low / central / high). CBO 2005 cites 2 million worldwide and about 70,000 US deaths. James and Sargent give global mortality of about 0.7 per 1,000, which on 2.8-2.9 billion people is about 2 million. Central is Viboud and co-authors (Journal of Infectious Diseases, 2016): 1.1 million excess deaths, 95% interval 0.7-1.5 million.

Serious injuries: not known (low / central / high). No count compiled.

Priced at 12 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The gap between the modelled 1% and the measured 0.08% is the useful lesson: ex ante pandemic models have overstated output loss for mild pandemics.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Department of Finance Canada, James and Sargent WP 2007-04](https://publications.gc.ca/collections/collection_2008/fin/F21-8-2007-4E.pdf) | gdp_output | USD 4,300,000,000 (1990) | Dollar amount worked out by us from the source. The paper gives a share of Canadian GDP measured from monthly industrial production, -0.08% for the year. The dollar figure is our scaling of 0.08% to 1950 world GDP of $5,336B (1990 international dollars, Maddison). |
| [Congressional Budget Office (forward estimate for a 1957/1968-type pandemic)](https://www.cbo.gov/sites/default/files/109th-congress-2005-2006/reports/05-22-avian%20flu.pdf) | gdp_output | USD 120,000,000,000 (2004) | A model assumption for the US economy, not a measurement: about 1% of GDP, half supply and half assumed demand loss ($60B each half in 2004). Roughly ten times what the measured series show. |
