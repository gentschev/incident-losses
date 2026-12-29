# 1918-20 influenza pandemic

`influenza-1918` · biological · started 1918 · confidence low

H1N1 influenza killed about 2% of the world's population in three waves while the First World War was ending.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $32.8B | $122B | $453B |
| Loss to society | $32.8B | $122B | $453B |
| Loss to those harmed, lives and injuries priced | $36.3T | $202T | $709T |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | World output below the path without influenza: output_loss | 32,771.4 | 121,968.6 | 453,378.4 | 1 | calculated |

### 1. World output below the path without influenza

All influenza pandemics here use one method: world output of the year (Maddison, in 1990 international dollars) times the share of a year of output that was lost. The share is the middle of the published range. For 1918 the published shares run from 0.45 percent, read from monthly production in the United States (James and Sargent, 2007), to 6.2 percent, a regression over many countries that separates influenza from war (Barro, Ursúa and Weng, 2020). They differ by more than three times, so central is the geometric mean, 1.7 percent. World output in 1918 was about $2.97T, read between 1913 and 1950. The low share comes from a country where fewer people died than in most of the world, so central may be too low. This is a shortfall against a path without the epidemic. It is not a loss traced to victims.

| | Formula | Gives | Stored, USD of 1990 |
|---|---|---|---|
| low | `world_output_1918 * output_drop_low` | 13,342,034,154 | 13,300,000,000 |
| central | `world_output_1918 * geomean(output_drop_low, output_drop)` | 49,523,534,861 | 49,500,000,000 |
| high | `world_output_1918 * output_drop` | 183,823,581,680 | 184,000,000,000 |

To 2025 US dollars: multiply by 2.4640 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `world_output_1913` | 2,704,782,000,000 | 1990 international dollars | [Maddison, The World Economy, table B-18](https://www.theworldeconomy.org/MaddisonTables/MaddisontableB-18.pdf) “World \| 2 704 782 \| 5 336 101 \| 16 059 180 \| 33 725 635” Columns 1913, 1950, 1973 and 1998 of the row for the world, in millions. |
| `output_drop` | 0.062 | share | [Barro, Ursúa and Weng, NBER working paper 26866, 2020](https://www.nber.org/system/files/working_papers/w26866/w26866.pdf) “the Great Influenza Pandemic is estimated to have reduced real per capita GDP by 6.2 percent in the typical country” Barro's estimate for the typical country, 1918 to 1920. The path is what output would have been without deaths from influenza and war. |
| `world_output_1950` | 5,336,101,000,000 | 1990 international dollars | [Maddison, The World Economy, table B-18](https://www.theworldeconomy.org/MaddisonTables/MaddisontableB-18.pdf) “World \| 2 704 782 \| 5 336 101 \| 16 059 180 \| 33 725 635” Columns 1913, 1950, 1973 and 1998 of the row for the world, in millions. |
| `world_output_1918` | 2,964,896,478,706 | 1990 international dollars | `world_output_1913 * (world_output_1950 / world_output_1913) ** (5 / 37)` Between the two years of the table, at constant growth. |
| `output_drop_low` | 0.0045 | share | [James and Sargent, Department of Finance Canada, working paper 2007-04](https://www.publicsafety.gc.ca/lbrr/archives/cn000034577651-eng.pdf) “This translates into a –1.7 per cent annual impact and a –0.45 per cent GNP impact” United States, from monthly industrial production in the autumn of 1918. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| World output below the path without influenza | The middle of two published shares is used and not the larger one alone. | The regression is sensitive to a few countries. Monthly data for the United States show a short fall that was soon made up; Velde (2020) finds the same. | Use the regression of Barro and co-authors alone. *Disputed:* A reviewer would give more weight to the regression, because it covers many countries and the United States had a low death rate. | +$331B |
| World output below the path without influenza | World output of 1918 is read between 1913 and 1950 at constant growth. | The table of Maddison has no year in between. The war and the 1930s make the true path uneven. |  |  |
| World output below the path without influenza | The effect counts once, for one year. | The paper gives one drop for the period 1918 to 1920, and the monthly data show that it was short. | The effect lasts for the three years 1918 to 1920. | +$1.24T |
| the whole record | International dollars of 1990 are raised with US consumer prices. | It is the rule for every record. It understates the size today: a share of world output would be far larger. |  |  |

## Lives and injuries

Deaths: 17400000 / 40000000 / 50000000 (low / central / high). Central from Barro, Ursua and Weng: 40.1 million over 1918-20, extrapolated from 48 countries. Low is Spreeuwenberg and co-authors (American Journal of Epidemiology, 2018): 17.4 million, who say more than 25 million is not realistic. High is the lower end of the 50-100 million of Johnson and Mueller (2002) as cited there.

Serious injuries: not known (low / central / high). No count compiled.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The price year is 1990 international (purchasing-power) dollars, so ordinary CPI adjustment understates today's equivalent; scaling by share of world GDP is the better comparison. The regression separates flu from war using country variation and is sensitive to a few countries. A dissenting source without a dollar figure: Velde (Chicago Fed working paper 2020-11, https://www.chicagofed.org/publications/working-papers/2020/2020-11) finds that US industrial output 'fell sharply but rebounded within months' and attributes most of the brief recession to the Armistice.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Barro, Ursua and Weng, NBER WP 26866](https://www.nber.org/system/files/working_papers/w26866/w26866.pdf) | gdp_output | USD 168,000,000,000 (1990) | Dollar amount worked out by us from the source. The paper gives a percentage, not dollars: a 6.2% fall in real GDP per person in the typical country, from a regression of growth on flu and war death rates. The dollar figure is our conversion: 6.2% x Maddison's 1913 world GDP of $2,704.8B (1990 international dollars). No value for deaths. |
