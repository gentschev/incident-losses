# Ebola epidemic, West Africa

`ebola-west-africa-2014` · biological · started 2013-12 · confidence medium

The largest Ebola epidemic: about 28,600 cases and 11,310 deaths, plus further deaths from collapsed routine health care.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $5.84B | $7.73B | $9.92B |
| Loss to society | $5.84B | $7.73B | $9.92B |
| Loss to those harmed, lives and injuries priced | $31.1B | $115B | $433B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Output below the earlier forecast: output_loss | 1,928.8 | 2,838.9 | 3,803.3 | 1 | calculated |
| 2 | Health response: response_cleanup | 3,911.9 | 4,889.9 | 6,112.4 | 1 | adopted |

### 1. Output below the earlier forecast

Output of the three countries below the path forecast before the epidemic, 2014 to 2016. For Guinea ($0.6B) and Liberia ($0.3B) it is the final figure of the World Bank (May 2016). For Sierra Leone the Bank gives $1.9B, but it says that the closing of both iron ore mines had other causes. So we count only the economy without iron ore: $4.1B in 2013, expected to grow by 6.0 and 6.3 percent, in fact 0.8 and 1.4 percent, and 4.3 percent in 2016 (International Monetary Fund and African Development Bank). That gives $1.2B. Low stops at the end of 2015 and uses the Bank's figures of April 2015. High is the Bank's full $2.8B, with the mines. This is a shortfall against a path without the epidemic. It is not a loss traced to victims.

| | Formula | Gives | Stored, USD of 2015 |
|---|---|---|---|
| low | `gap_liberia + gap_guinea + sierra_leone_to_2015` | 1,421,098,832 | 1,420,000,000 |
| central | `final_liberia + final_guinea + sierra_leone_to_2015 + sierra_leone_2016` | 2,089,247,464 | 2,090,000,000 |
| high | `final_liberia + final_guinea + final_sierra_leone` | 2,800,000,000 | 2,800,000,000 |

To 2025 US dollars: multiply by 1.3583 (US consumer prices).

### 2. Health response

US Centers for Disease Control and Prevention: more than $3.6B spent on the response by the end of 2015. Part of it built capacity that lasted. Low and high are the standard range for reported spending.

| | Formula | Gives | Stored, USD of 2015 |
|---|---|---|---|
| low | `response_spent * range_reported_low` | 2,880,000,000 | 2,880,000,000 |
| central | `response_spent` | 3,600,000,000 | 3,600,000,000 |
| high | `response_spent * range_reported_high` | 4,500,000,000 | 4,500,000,000 |

To 2025 US dollars: multiply by 1.3583 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `gap_liberia` | 240,000,000 | USD | [World Bank, update of 15 April 2015](https://documents1.worldbank.org/curated/en/480751468266708176/pdf/958040WP0OUO900e0April150Box385458B.pdf) “US$240 million for Liberia, US$535 million for Guinea and US$1.4 billion for Sierra Leone” Path before Ebola: growth of nearly 6 percent in 2014 and 6.8 percent in 2015. Actual or expected: 1.0 and 3.0 percent. |
| `gap_guinea` | 535,000,000 | USD | [World Bank, update of 15 April 2015](https://documents1.worldbank.org/curated/en/480751468266708176/pdf/958040WP0OUO900e0April150Box385458B.pdf) “US$240 million for Liberia, US$535 million for Guinea and US$1.4 billion for Sierra Leone” Path before Ebola: growth of 4.3 percent in 2015. Actual or expected: 0.3 percent in 2014 and minus 0.2 percent in 2015. |
| `response_spent` | 3,600,000,000 | USD | [US Centers for Disease Control and Prevention, Cost of the Ebola Epidemic](https://stacks.cdc.gov/view/cdc/40043/cdc_40043_DS1.pdf) “Overall, more than $3.6 billion was spent to fight the epidemic by the end of 2015” |
| `final_guinea` | 600,000,000 | USD | [World Bank, final update of 10 May 2016](https://cdcmuseum.org/files/original/3/396/World-Bank-Ebola-Economic-Impact-and-Lessons-Paper-short-version.pdf) “$2.8 billion ($600 million for Guinea, $300 million for Liberia, and $1.9 billion for Sierra Leone)” 2014 to 2016. |
| `final_liberia` | 300,000,000 | USD | [World Bank, final update of 10 May 2016](https://cdcmuseum.org/files/original/3/396/World-Bank-Ebola-Economic-Impact-and-Lessons-Paper-short-version.pdf) “$2.8 billion ($600 million for Guinea, $300 million for Liberia, and $1.9 billion for Sierra Leone)” 2014 to 2016. |
| `final_sierra_leone` | 1,900,000,000 | USD | [World Bank, final update of 10 May 2016](https://cdcmuseum.org/files/original/3/396/World-Bank-Ebola-Economic-Impact-and-Lessons-Paper-short-version.pdf) “$2.8 billion ($600 million for Guinea, $300 million for Liberia, and $1.9 billion for Sierra Leone)” 2014 to 2016. Contains the collapse of iron ore mining. |
| `economy_without_iron` | 4,124,000,000 | USD | [International Monetary Fund, country report 15/76, 2015](https://www.elibrary.imf.org/view/journals/002/2015/076/article-A001-en.xml) “Excluding iron ore in millions of US$ \| 2,925 \| 3,530 \| 4,124” Sierra Leone in 2013, without iron ore. |
| `path_2014` | 0.06 | a year | [International Monetary Fund, country report 15/76, 2015](https://www.elibrary.imf.org/view/journals/002/2015/076/article-A001-en.xml) “Excluding Iron ore \| 5.3 \| 5.5 \| 6.0” Growth without iron ore that was forecast before Ebola. |
| `path_2015` | 0.063 | a year | [International Monetary Fund, country report 15/76, 2015](https://www.elibrary.imf.org/view/journals/002/2015/076/article-A001-en.xml) The same table: 6.3 percent. |
| `path_2016` | 0.063 | a year | **Our judgement.** No forecast from before Ebola was found for 2016. Growth of 2015 is taken to go on. |
| `actual_2014` | 0.008 | a year | [International Monetary Fund, country report 16/237, 2016](https://www.imf.org/external/pubs/ft/scr/2016/cr16237.pdf) “real growth excluding iron ore dropped severely as well, to 0.8 percent in 2014 and 1.4 percent in 2015 from 5.5 percent in 2013” |
| `actual_2015` | 0.014 | a year | [International Monetary Fund, country report 16/237, 2016](https://www.imf.org/external/pubs/ft/scr/2016/cr16237.pdf) “real growth excluding iron ore dropped severely as well, to 0.8 percent in 2014 and 1.4 percent in 2015 from 5.5 percent in 2013” |
| `actual_2016` | 0.043 | a year | [African Development Bank, country note on Sierra Leone, 2018](https://www.afdb.org/fileadmin/uploads/afdb/Documents/Generic-Documents/country_notes/Sierra_Leone_country_note.pdf) “Excluding iron ore, the economy grew by 4.3% in 2016” |
| `sierra_leone_to_2015` | 646,098,832 | USD | `economy_without_iron * ((1 + path_2014) - (1 + actual_2014) + (1 + path_2014) * (1 + path_2015) - (1 + actual_2014) * (1 + actual_2015))` Path less actual output, 2014 and 2015: $214M and $432M. |
| `sierra_leone_2016` | 543,148,632 | USD | `economy_without_iron * ((1 + path_2014) * (1 + path_2015) * (1 + path_2016) - (1 + actual_2014) * (1 + actual_2015) * (1 + actual_2016))` Path less actual output in 2016: $543M. |

Standard values from `data/cost_model.toml`: `range_reported_high` = 1.25, `range_reported_low` = 0.8.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Output below the earlier forecast | Iron ore is taken out for Sierra Leone. | The World Bank says that the mines closed for reasons unrelated to Ebola. | Keep it in, as the World Bank total does. *Disputed:* A reviewer would add that firms serving the mines also lost work, so part of the other shortfall has the same cause. | +$965M |
| Output below the earlier forecast | The shortfall is added up to 2016. | Output had not returned to its path, and the final figure of the World Bank goes that far. | Stop at the end of 2015. | −$908M |
| Output below the earlier forecast | Final figures are used and not the forecast of October 2014 ($32.6B). | The high scenario of 2014 did not happen. |  |  |
| Health response | All of the response money is counted as cost. | It was spent because of the epidemic. | Take out a fifth for lasting capacity. *Disputed:* A reviewer would separate standing capacity from active containment. | −$978M |
| the whole record | The $53B of Huber and co-authors is not used. | More than two thirds of it is a price for lives, partly for more indirect deaths than its own text gives. |  |  |

## Lives and injuries

Deaths: 11310 / 20000 / 28000 (low / central / high). 11,310 direct deaths (Huber). Huber also cites 10,623 extra deaths from HIV, tuberculosis and malaria and 2,000-16,000 later measles deaths. Central adds about 9,000 indirect; high adds the upper values.

Serious injuries: 10000 / 17300 / 17300 (low / central / high). About 28,600 cases less 11,310 deaths leave 17,300 survivors, nearly all treated in isolation units. Low allows for mild cases (our judgement).

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Measured loss is about $6B against a quoted $53B. World Bank's October 2014 high scenario of $32.6B by end-2015 was a forecast that did not happen. Forecast at the time: CDC projected up to 1.4 million cases in Liberia and Sierra Leone by January 2015 without further action. About 28,600 cases and 11,300 deaths occurred in the whole epidemic.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Huber, Finelli and Stevens, Journal of Infectious Diseases](https://academic.oup.com/jid/article/218/Supplement_5/S698/5129071) | total_economic | USD 53,190,000,000 (2014) | Lives lost $36.8B (69% of the total) at $577,000 each, plus $14B economic cost and about $2B of prevention and treatment outside the region. At $577,000, $36.8B implies about 63,800 deaths, against 11,310 Ebola deaths (worth $6.5B). $18.8B is non-Ebola deaths, implying about 32,600, three times the 10,623 the text cites. The $577,000 is itself about 1,000 times Sierra Leone's annual income per person. Non-mortality remainder about $16.4B, which includes an $8.9B UN funding figure. |
| [World Bank, April 2015 update](https://documents1.worldbank.org/curated/en/480751468266708176/pdf/958040WP0OUO900e0April150Box385458B.pdf) | gdp_output | USD 2,200,000,000 (2015) | GDP lost in the three countries through 2015. Sierra Leone's $1.4B is inflated by the iron ore price collapse and mine closures. |
| [US CDC, Cost of the Ebola Epidemic](https://stacks.cdc.gov/view/cdc/40043/cdc_40043_DS1.pdf) | response_cleanup | USD 3,600,000,000 (2015) | International response spending by the end of 2015, of which the US government $2.4B. |
