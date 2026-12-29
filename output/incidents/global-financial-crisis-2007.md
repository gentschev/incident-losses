# Global financial crisis 2007-09

`global-financial-crisis-2007` · financial_market · started 2007 · confidence low

Losses on US mortgages and securities built on them led to runs on banks and money funds, the failure of Lehman Brothers, and the deepest rich-country recession since the 1930s.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $6.74T | $13.5T | $28.3T |
| Loss to society | $6.74T | $13.5T | $28.3T |
| Loss to those harmed, lives and injuries priced | $6.74T | $13.5T | $28.3T |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | United States, output below trend: output_loss | 3,371,152.0 | 6,742,304.0 | 18,166,763.6 | 1 | adjusted |
| 2 | Sixteen European countries, output below trend: output_loss | 3,364,429.4 | 6,728,858.9 | 10,108,241.3 | 1 | adjusted |

### 1. United States, output below trend

United States. Central is Laeven and Valencia (30% of one year's trend GDP). Low is half of it. High is the $13 trillion that the US audit office (GAO) gave in 2013 for a permanent loss, turned from prices of 2012 into prices of 2007.

| | Formula | Gives | Stored, USD of 2007 |
|---|---|---|---|
| low | `loss_pct_us / 100 * gdp_us * low_factor` | 2,171,134,200,000 | 2,171,134,000,000 |
| central | `loss_pct_us / 100 * gdp_us` | 4,342,268,400,000 | 4,342,268,000,000 |
| high | `gao_permanent_loss * cpi(2012, 2007)` | 11,740,054,182,601 | 11,700,000,000,000 |

To 2025 US dollars: multiply by 1.5527 (US consumer prices).

### 2. Sixteen European countries, output below trend

Sixteen European crisis countries in Laeven and Valencia with a positive loss (UK, Italy, France, Spain, Germany, Netherlands, Greece, Sweden, Denmark, Portugal, Austria, Belgium, Hungary, Latvia, Luxembourg, Slovenia). Iceland and Ireland have their own records. Low is half the central figure (allows for an inflated pre-crisis trend and for causes other than the crisis); high is 1.5 times it (allows for losses lasting beyond three years). Both factors are our judgement.

| | Formula | Gives | Stored, USD of 2008 |
|---|---|---|---|
| low | `(loss_pct_uk / 100 * gdp_uk * cpi(2007, 2008) + loss_pct_italy / 100 * gdp_italy + loss_pct_france / 100 * gdp_france + loss_pct_spain / 100 * gdp_spain + loss_pct_germany / 100 * gdp_germany + loss_pct_netherlands / 100 * gdp_netherlands + loss_pct_greece / 100 * gdp_greece + loss_pct_sweden / 100 * gdp_sweden + loss_pct_denmark / 100 * gdp_denmark + loss_pct_portugal / 100 * gdp_portugal + loss_pct_austria / 100 * gdp_austria + loss_pct_belgium / 100 * gdp_belgium + loss_pct_hungary / 100 * gdp_hungary + loss_pct_latvia / 100 * gdp_latvia + loss_pct_luxembourg / 100 * gdp_luxembourg + loss_pct_slovenia / 100 * gdp_slovenia) * low_factor` | 2,251,945,998,157 | 2,250,000,000,000 |
| central | `loss_pct_uk / 100 * gdp_uk * cpi(2007, 2008) + loss_pct_italy / 100 * gdp_italy + loss_pct_france / 100 * gdp_france + loss_pct_spain / 100 * gdp_spain + loss_pct_germany / 100 * gdp_germany + loss_pct_netherlands / 100 * gdp_netherlands + loss_pct_greece / 100 * gdp_greece + loss_pct_sweden / 100 * gdp_sweden + loss_pct_denmark / 100 * gdp_denmark + loss_pct_portugal / 100 * gdp_portugal + loss_pct_austria / 100 * gdp_austria + loss_pct_belgium / 100 * gdp_belgium + loss_pct_hungary / 100 * gdp_hungary + loss_pct_latvia / 100 * gdp_latvia + loss_pct_luxembourg / 100 * gdp_luxembourg + loss_pct_slovenia / 100 * gdp_slovenia` | 4,503,891,996,314 | 4,500,000,000,000 |
| high | `(loss_pct_uk / 100 * gdp_uk * cpi(2007, 2008) + loss_pct_italy / 100 * gdp_italy + loss_pct_france / 100 * gdp_france + loss_pct_spain / 100 * gdp_spain + loss_pct_germany / 100 * gdp_germany + loss_pct_netherlands / 100 * gdp_netherlands + loss_pct_greece / 100 * gdp_greece + loss_pct_sweden / 100 * gdp_sweden + loss_pct_denmark / 100 * gdp_denmark + loss_pct_portugal / 100 * gdp_portugal + loss_pct_austria / 100 * gdp_austria + loss_pct_belgium / 100 * gdp_belgium + loss_pct_hungary / 100 * gdp_hungary + loss_pct_latvia / 100 * gdp_latvia + loss_pct_luxembourg / 100 * gdp_luxembourg + loss_pct_slovenia / 100 * gdp_slovenia) * high_factor` | 6,755,837,994,472 | 6,760,000,000,000 |

To 2025 US dollars: multiply by 1.4953 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `loss_pct_us` | 30 | percent of one year's trend GDP | [Laeven and Valencia 2026, Systemic Banking Crises Database 1970 to 2025, IMF Working Paper 26/94, table A1](https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf) “United States 2007 2011 30.0” Gap between actual and trend real GDP, added up over 2007 to 2010. The trend is a smoothed line through the 20 years before. |
| `gdp_us` | 14,474,228,000,000 | USD, 2007 | [World Bank, GDP in current US dollars (NY.GDP.MKTP.CD), data of 16 December 2026](https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD?format=json&per_page=20000&date=1970:2025) United States, 2007, at market exchange rates. |
| `gao_permanent_loss` | 13,000,000,000,000 | USD | [US Government Accountability Office 2013, GAO-13-180](https://www.gao.gov/assets/gao-13-180.pdf) “the present value of cumulative output losses could exceed $13 trillion” Reached if output stays below the old path for good, as after earlier crises that others studied. A present value written in January 2013, taken as prices of 2012. |
| `loss_pct_uk` | 25.3 | percent of one year's trend GDP | [Laeven and Valencia 2026, Systemic Banking Crises Database 1970 to 2025, IMF Working Paper 26/94, table A1](https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf) “United Kingdom 2007 2011 25.3” Gap between actual and trend real GDP, added up over 2007 to 2010. The trend is a smoothed line through the 20 years before. |
| `gdp_uk` | 3,094,023,609,444 | USD, 2007 | [World Bank, GDP in current US dollars (NY.GDP.MKTP.CD), data of 16 December 2026](https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD?format=json&per_page=20000&date=1970:2025) United Kingdom, 2007, at market exchange rates. |
| `loss_pct_italy` | 32.2 | percent of one year's trend GDP | [Laeven and Valencia 2026, Systemic Banking Crises Database 1970 to 2025, IMF Working Paper 26/94, table A1](https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf) “Italy 2008 2009 32.2” Gap between actual and trend real GDP, added up over 2008 to 2011. The trend is a smoothed line through the 20 years before. |
| `gdp_italy` | 2,417,508,414,187 | USD, 2008 | [World Bank, GDP in current US dollars (NY.GDP.MKTP.CD), data of 16 December 2026](https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD?format=json&per_page=20000&date=1970:2025) Italy, 2008, at market exchange rates. |
| `loss_pct_france` | 23.3 | percent of one year's trend GDP | [Laeven and Valencia 2026, Systemic Banking Crises Database 1970 to 2025, IMF Working Paper 26/94, table A1](https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf) “France 2008 2009 23.3” Gap between actual and trend real GDP, added up over 2008 to 2011. The trend is a smoothed line through the 20 years before. |
| `gdp_france` | 2,926,802,941,586 | USD, 2008 | [World Bank, GDP in current US dollars (NY.GDP.MKTP.CD), data of 16 December 2026](https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD?format=json&per_page=20000&date=1970:2025) France, 2008, at market exchange rates. |
| `loss_pct_spain` | 38.8 | percent of one year's trend GDP | [Laeven and Valencia 2026, Systemic Banking Crises Database 1970 to 2025, IMF Working Paper 26/94, table A1](https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf) “Spain 2008 2012 38.8” Gap between actual and trend real GDP, added up over 2008 to 2011. The trend is a smoothed line through the 20 years before. |
| `gdp_spain` | 1,636,115,447,612 | USD, 2008 | [World Bank, GDP in current US dollars (NY.GDP.MKTP.CD), data of 16 December 2026](https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD?format=json&per_page=20000&date=1970:2025) Spain, 2008, at market exchange rates. |
| `loss_pct_germany` | 12.3 | percent of one year's trend GDP | [Laeven and Valencia 2026, Systemic Banking Crises Database 1970 to 2025, IMF Working Paper 26/94, table A1](https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf) “Germany 2008 2009 12.3” Gap between actual and trend real GDP, added up over 2008 to 2011. The trend is a smoothed line through the 20 years before. |
| `gdp_germany` | 3,808,197,720,125 | USD, 2008 | [World Bank, GDP in current US dollars (NY.GDP.MKTP.CD), data of 16 December 2026](https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD?format=json&per_page=20000&date=1970:2025) Germany, 2008, at market exchange rates. |
| `loss_pct_netherlands` | 26.1 | percent of one year's trend GDP | [Laeven and Valencia 2026, Systemic Banking Crises Database 1970 to 2025, IMF Working Paper 26/94, table A1](https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf) “Netherlands 2008 2009 26.1” Gap between actual and trend real GDP, added up over 2008 to 2011. The trend is a smoothed line through the 20 years before. |
| `gdp_netherlands` | 957,901,566,041 | USD, 2008 | [World Bank, GDP in current US dollars (NY.GDP.MKTP.CD), data of 16 December 2026](https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD?format=json&per_page=20000&date=1970:2025) Netherlands, 2008, at market exchange rates. |
| `loss_pct_greece` | 64.9 | percent of one year's trend GDP | [Laeven and Valencia 2026, Systemic Banking Crises Database 1970 to 2025, IMF Working Paper 26/94, table A1](https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf) “Greece 2008 2012 64.9” Gap between actual and trend real GDP, added up over 2008 to 2011. The trend is a smoothed line through the 20 years before. |
| `gdp_greece` | 351,121,399,546 | USD, 2008 | [World Bank, GDP in current US dollars (NY.GDP.MKTP.CD), data of 16 December 2026](https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD?format=json&per_page=20000&date=1970:2025) Greece, 2008, at market exchange rates. |
| `loss_pct_sweden` | 25.5 | percent of one year's trend GDP | [Laeven and Valencia 2026, Systemic Banking Crises Database 1970 to 2025, IMF Working Paper 26/94, table A1](https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf) “Sweden 2008 2009 25.5” Gap between actual and trend real GDP, added up over 2008 to 2011. The trend is a smoothed line through the 20 years before. |
| `gdp_sweden` | 514,614,100,833 | USD, 2008 | [World Bank, GDP in current US dollars (NY.GDP.MKTP.CD), data of 16 December 2026](https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD?format=json&per_page=20000&date=1970:2025) Sweden, 2008, at market exchange rates. |
| `loss_pct_denmark` | 35 | percent of one year's trend GDP | [Laeven and Valencia 2026, Systemic Banking Crises Database 1970 to 2025, IMF Working Paper 26/94, table A1](https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf) “Denmark 2008 2009 35.0” Gap between actual and trend real GDP, added up over 2008 to 2011. The trend is a smoothed line through the 20 years before. |
| `gdp_denmark` | 354,979,471,960 | USD, 2008 | [World Bank, GDP in current US dollars (NY.GDP.MKTP.CD), data of 16 December 2026](https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD?format=json&per_page=20000&date=1970:2025) Denmark, 2008, at market exchange rates. |
| `loss_pct_portugal` | 35 | percent of one year's trend GDP | [Laeven and Valencia 2026, Systemic Banking Crises Database 1970 to 2025, IMF Working Paper 26/94, table A1](https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf) “Portugal 2008 2012 35.0” Gap between actual and trend real GDP, added up over 2008 to 2011. The trend is a smoothed line through the 20 years before. |
| `gdp_portugal` | 263,416,394,624 | USD, 2008 | [World Bank, GDP in current US dollars (NY.GDP.MKTP.CD), data of 16 December 2026](https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD?format=json&per_page=20000&date=1970:2025) Portugal, 2008, at market exchange rates. |
| `loss_pct_austria` | 19.2 | percent of one year's trend GDP | [Laeven and Valencia 2026, Systemic Banking Crises Database 1970 to 2025, IMF Working Paper 26/94, table A1](https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf) “Austria 2008 2012 19.2” Gap between actual and trend real GDP, added up over 2008 to 2011. The trend is a smoothed line through the 20 years before. |
| `gdp_austria` | 429,234,399,096 | USD, 2008 | [World Bank, GDP in current US dollars (NY.GDP.MKTP.CD), data of 16 December 2026](https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD?format=json&per_page=20000&date=1970:2025) Austria, 2008, at market exchange rates. |
| `loss_pct_belgium` | 15.7 | percent of one year's trend GDP | [Laeven and Valencia 2026, Systemic Banking Crises Database 1970 to 2025, IMF Working Paper 26/94, table A1](https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf) “Belgium 2008 2012 15.7” Gap between actual and trend real GDP, added up over 2008 to 2011. The trend is a smoothed line through the 20 years before. |
| `gdp_belgium` | 517,328,087,920 | USD, 2008 | [World Bank, GDP in current US dollars (NY.GDP.MKTP.CD), data of 16 December 2026](https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD?format=json&per_page=20000&date=1970:2025) Belgium, 2008, at market exchange rates. |
| `loss_pct_hungary` | 37.3 | percent of one year's trend GDP | [Laeven and Valencia 2026, Systemic Banking Crises Database 1970 to 2025, IMF Working Paper 26/94, table A1](https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf) “Hungary 2008 2012 37.3” Gap between actual and trend real GDP, added up over 2008 to 2011. The trend is a smoothed line through the 20 years before. |
| `gdp_hungary` | 158,228,265,916 | USD, 2008 | [World Bank, GDP in current US dollars (NY.GDP.MKTP.CD), data of 16 December 2026](https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD?format=json&per_page=20000&date=1970:2025) Hungary, 2008, at market exchange rates. |
| `loss_pct_latvia` | 93.9 | percent of one year's trend GDP | [Laeven and Valencia 2026, Systemic Banking Crises Database 1970 to 2025, IMF Working Paper 26/94, table A1](https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf) “Latvia 2008 2012 93.9” Gap between actual and trend real GDP, added up over 2008 to 2011. The trend is a smoothed line through the 20 years before. |
| `gdp_latvia` | 34,135,200,994 | USD, 2008 | [World Bank, GDP in current US dollars (NY.GDP.MKTP.CD), data of 16 December 2026](https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD?format=json&per_page=20000&date=1970:2025) Latvia, 2008, at market exchange rates. |
| `loss_pct_luxembourg` | 43.3 | percent of one year's trend GDP | [Laeven and Valencia 2026, Systemic Banking Crises Database 1970 to 2025, IMF Working Paper 26/94, table A1](https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf) “Luxembourg 2008 2012 43.3” Gap between actual and trend real GDP, added up over 2008 to 2011. The trend is a smoothed line through the 20 years before. |
| `gdp_luxembourg` | 58,844,277,702 | USD, 2008 | [World Bank, GDP in current US dollars (NY.GDP.MKTP.CD), data of 16 December 2026](https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD?format=json&per_page=20000&date=1970:2025) Luxembourg, 2008, at market exchange rates. |
| `loss_pct_slovenia` | 39.1 | percent of one year's trend GDP | [Laeven and Valencia 2026, Systemic Banking Crises Database 1970 to 2025, IMF Working Paper 26/94, table A1](https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf) “Slovenia 2008 2012 39.1” Gap between actual and trend real GDP, added up over 2008 to 2011. The trend is a smoothed line through the 20 years before. |
| `gdp_slovenia` | 55,509,332,322 | USD, 2008 | [World Bank, GDP in current US dollars (NY.GDP.MKTP.CD), data of 16 December 2026](https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD?format=json&per_page=20000&date=1970:2025) Slovenia, 2008, at market exchange rates. |
| `low_factor` | 0.5 | share of the central amount | **Our judgement.** Allows for a trend that was too high because the years before were a boom, and for causes other than the crisis. No calculation behind the half. |
| `high_factor` | 1.5 | times the central amount | **Our judgement.** Allows for losses that go on after the third year. No calculation behind the factor. |
| `dallas_low` | 6,000,000,000,000 | USD, 2012 | [Federal Reserve Bank of Dallas 2013, Staff Paper 20](https://www.dallasfed.org/~/media/documents/research/staff/staff1301.pdf) “We conservatively estimate that 40 to 90 percent of one year's output ($6 trillion to $14 trillion” Used only for the alternative. |
| `dallas_high` | 14,000,000,000,000 | USD, 2012 | [Federal Reserve Bank of Dallas 2013, Staff Paper 20](https://www.dallasfed.org/~/media/documents/research/staff/staff1301.pdf) Used only for the alternative. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| United States, output below trend | The four-year gap of the IMF database is the central case, not a permanent loss. | It uses one method for all countries. Published figures for this crisis range 30 to 1, almost wholly because of one assumption: whether output would have gone back to its old path. | Use the middle of the range of the Dallas Fed, which lets output return to the old path in 2023. | +$7.28T |
| United States, output below trend | Low is half of the central amount. | The same rule as for the other banking crises. |  |  |
| Sixteen European countries, output below trend | Only countries that the database counts as a banking crisis and that have a positive loss are included. | For the others, such as Japan and most emerging markets, the database gives no loss from this crisis. Ireland and Iceland have their own records, so they are not repeated here. | Use an estimate for the whole world. One speech at the Bank of England gives $60 trillion to $200 trillion. | not worked out |
| Sixteen European countries, output below trend | The euro-area debt crisis is inside the figure. | The gap runs to 2011 and the database does not separate the two. |  |  |
| Sixteen European countries, output below trend | All countries are entered in prices of 2008. British output of 2007 is raised by one year of inflation. | The British crisis starts in 2007 and the others in 2008. |  |  |
| the whole record | Bank rescues, falls in home and share prices and later mortgage settlements are not added. | They are transfers or changes in value. |  |  |

## Lives and injuries

Deaths: not known (low / central / high). Not assessed: no source read gives a count.

Serious injuries: not known (low / central / high). Not assessed.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The range of 30 to 1 between published figures comes almost wholly from one assumption: whether output would have returned to its old path. The European figure includes the euro-area debt crisis. Countries that did not meet the IMF banking-crisis test (such as Japan and most emerging markets) are left out of our components. Bail-out costs, falls in home and share prices, and later mortgage settlements are transfers or revaluations and are not added. Linked records have a part_of field; add them only where in_parent_components is false.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [US Government Accountability Office (GAO-13-180)](https://www.gao.gov/assets/gao-13-180.pdf) | gdp_output | USD 13,000,000,000,000 (2012) | United States only. GAO reviewed other people's studies; it made no estimate of its own. Its range runs from a few trillion dollars, if output returns to the old trend, to more than $10 trillion, and the $13 trillion figure needs output to stay below the old path for good. Price basis not stated in the passage read. |
| [Federal Reserve Bank of Dallas (Atkinson, Luttrell, Rosenblum), Staff Paper 20](https://www.dallasfed.org/~/media/documents/research/staff/staff1301.pdf) | gdp_output | USD 6,000,000,000,000 to 14,000,000,000,000 (2012) | United States only. Counterfactual: income per person keeps growing about 2% a year from the end of 2007 (or CBO potential output) and actual output returns to that line only in 2023. The paper's larger figures for lost wealth and trauma overlap with this one. |
| [Laeven and Valencia, IMF Working Paper 26/94 (output loss, United States 2007)](https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf) | gdp_output | USD 4,342,268,400,000 (2007) | output loss of 30.0% of GDP, converted to dollars by us. Laeven and Valencia measure the cumulative gap between actual and trend real GDP over the crisis year and the next three years, as a percent of one year's trend GDP; the trend is a smoothed line through the 20 years before the crisis. The dollar figure is our conversion: percent times World Bank GDP in current dollars for the start year. The authors say these are losses around crisis episodes and are not all caused by the banking crisis. If the pre-crisis years were a boom, the trend is too high and the loss is overstated; if output never returns to the old path, stopping after three years understates it. |
| [Federal Reserve Bank of San Francisco, Economic Letter 2018-19 (scaled by us)](https://www.frbsf.org/economic-research/wp-content/uploads/sites/4/el2018-19.pdf) | gdp_output | USD 20,300,000,000,000 (2007) | United States only. The source gives $70,000 a person; we scaled it by nominal US GDP over its own $50,000 GDP per person. Assumes output stays about 7% below the old path for good, discounted at 5%. |
| [Andrew Haldane, Bank of England, 'The $100 billion question'](https://www.bankofengland.co.uk/-/media/boe/files/speech/2010/the-100-billion-question-speech-by-andrew-haldane.pdf) | gdp_output | USD 60,000,000,000,000 to 200,000,000,000,000 (2009) | World. Assumes 25% to 100% of the 2009 shortfall is permanent, a 5% discount rate and 3% trend growth. The same speech puts the loss in 2009 alone at $4 trillion. |
| [Laeven and Valencia, IMF Working Paper 26/94 (gross fiscal cost, United States 2007)](https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026094-source-pdf.pdf) | other | USD 651,340,260,000 (2007) | gross fiscal cost of 4.5% of GDP, converted to dollars by us. Government support to banks, mostly a transfer from taxpayers to depositors and creditors, so it is not added to the output loss. |
| [American Action Forum](https://www.americanactionforum.org/insight/dodd-frank-fails-at-measuring-costs-and-benefits) | mitigation_post | USD 39,200,000,000 (2015) | Agencies' own cost estimates for US Dodd-Frank Act rules to early 2015, added up by a group that opposes regulation. Covers paperwork and compliance, and leaves out benefits. Spending to prevent a repeat, not a loss. |
