# 2009 H1N1 influenza pandemic

`h1n1-influenza-2009` · biological · started 2009-04 · confidence low

A swine-origin H1N1 virus spread worldwide; it was less lethal than feared but killed several hundred thousand people, mostly under 65.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $25.1B | $59.7B | $135B |
| Loss to society | $24.4B | $58.4B | $133B |
| Loss to those harmed, lives and injuries priced | $341B | $1.49T | $8.29T |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Fewer visitors to Mexico: output_loss | 1,515.6 | 2,521.1 | 4,201.8 | 0.5 | calculated |
| 2 | Work lost through illness worldwide: output_loss | 17,346.7 | 43,120.2 | 106,938.2 | 1 | calculated |
| 3 | Vaccine and public response: response_cleanup | 6,257.7 | 14,046.0 | 23,860.2 | 1 | calculated |
| 4 | Treatment of the sick: health_care | not measured | not measured | not measured | 1 |  |

### 1. Fewer visitors to Mexico

Tourism in Mexico: $2.8B of lost visitor spending (Rassy and Smith, 2013) at 60 percent value added. High takes the spending in full. Low is the standard range. Share 0.5: visitors went elsewhere.

| | Formula | Gives | Stored, USD of 2009 |
|---|---|---|---|
| low | `tourism_spending * tourism_value_added * range_estimate_low` | 1,008,000,000 | 1,010,000,000 |
| central | `tourism_spending * tourism_value_added` | 1,680,000,000 | 1,680,000,000 |
| high | `tourism_spending` | 2,800,000,000 | 2,800,000,000 |

To 2025 US dollars: multiply by 1.5006 (US consumer prices).

### 2. Work lost through illness worldwide

All influenza pandemics here use one method: world output of the year (Maddison, in 1990 international dollars) times the share of a year of output that was lost. The share is the middle of the published range. For 2009 two studies give lost work as a share of a year of output: 0.014 percent for the United States, from sick leave measured in Chile (Duarte and co-authors), and 0.085 percent for Korea, from insurance claims. They differ by more than three times, so central is the geometric mean, 0.034 percent. World output is $51.0T in 2008, the last year of the series. The often quoted $45B to $55B is not used, because no source with a method was found. This is a shortfall against a path without the epidemic. It is not a loss traced to victims.

| | Formula | Gives | Stored, USD of 1990 |
|---|---|---|---|
| low | `world_output_2008 * drop_2009_low` | 7,040,995,183 | 7,040,000,000 |
| central | `world_output_2008 * geomean(drop_2009_low, drop_2009_high)` | 17,477,936,126 | 17,500,000,000 |
| high | `world_output_2008 * drop_2009_high` | 43,385,664,000 | 43,400,000,000 |

To 2025 US dollars: multiply by 2.4640 (US consumer prices).

### 3. Vaccine and public response

Spending of six countries on vaccine and public response. United States $4.2B by December 2010 (Government Accountability Office), Canada over C$2bn, United Kingdom GBP 587M without its earlier stockpile (Hine review), France 660M euros (Court of Auditors), Japan 112.6bn yen for imported vaccine, Germany 34 million doses at 8.36 euros. Vaccine that was not used is a response cost. Low is the United States alone. High is the standard range and allows for the countries that were not counted.

| | Formula | Gives | Stored, USD of 2009 |
|---|---|---|---|
| low | `us_spending` | 4,170,000,000 | 4,170,000,000 |
| central | `us_spending + other_countries` | 9,356,856,829 | 9,360,000,000 |
| high | `(us_spending + other_countries) * range_estimate_high` | 15,906,656,609 | 15,900,000,000 |

To 2025 US dollars: multiply by 1.5006 (US consumer prices).

### 4. Treatment of the sick

Treatment of the sick worldwide. No figure for the whole epidemic was found.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `tourism_spending` | 2,800,000,000 | USD | [Rassy and Smith, Health Economics 2013](https://pubmed.ncbi.nlm.nih.gov/23744805/) “losing almost a million overseas visitors translated into losses of around $US2.8bn, which extended over a five-month period” |
| `world_output_2008` | 50,970,000,000,000 | 1990 international dollars | [Maddison, Historical Statistics of the World Economy 1-2008, via Australian National University working paper](https://cbe.anu.edu.au/researchpapers/CEH/WP201311.pdf) Last year of the series. Output of 2009 was about the same. |
| `us_work_lost_2009` | 2,000,000,000 | USD | [Duarte and co-authors, RAND working paper WR-1176, 2016](https://www.rand.org/content/dam/rand/pubs/working_papers/WR1100/WR1176/RAND_WR1176.pdf) “we calculate that the pandemic would have led to a labor productivity loss of approximately $2 billion” United States, from sick leave measured in Chile in 2009. |
| `us_output_2009` | 14,478,067,000,000 | USD | [World Bank, GDP of the United States in current dollars](https://api.worldbank.org/v2/country/US/indicator/NY.GDP.MKTP.CD?format=json) 2009. |
| `drop_2009_low` | 0.00013814 | share | `us_work_lost_2009 / us_output_2009` 0.014 percent, the smallest share published for any pandemic here. |
| `korea_cost_share` | 0.0014 | share of output | [Study of the cost of the 2009 influenza in Korea, 2013](https://pubmed.ncbi.nlm.nih.gov/23240778) “The annual socioeconomic costs of the 2009 pandemic H1N1 influenza were US$1.09 billion (0.14% of the national GDP)” Health insurance claims of 3.1 million patients. |
| `korea_work_part` | 0.608 | share | [Study of the cost of the 2009 influenza in Korea, 2013](https://pubmed.ncbi.nlm.nih.gov/23240778) “The indirect costs totaled US$662.5 million (60.8% of total cost)” Lost work. The abstract does not say whether lost earnings of the dead are inside; with few deaths they are small. |
| `drop_2009_high` | 0.0008512 | share | `korea_cost_share * korea_work_part` 0.085 percent. |
| `us_spending` | 4,170,000,000 | USD | [US Government Accountability Office, GAO-11-632, 2011](https://www.gao.gov/assets/a320181.html) “From June 2009 through December 2010, HHS spent about $4.17 billion” US health department. |
| `canada_spending` | 2,000,000,000 | CAD | [The Canadian Encyclopedia, H1N1 flu of 2009 in Canada](https://thecanadianencyclopedia.ca/en/article/h1n1-flu-of-2009-in-canada) “The country spent more than $2 billion on its response” All levels of government. A press estimate of 2010 gives C$1bn. |
| `uk_spending` | 587,000,000 | GBP | [The Independent, July 2010, on the review by Deirdre Hine](https://www.independent.co.uk/life-style/health-and-families/health-news/swine-flu-outbreak-cost-uk-pound-1-2bn-2015429.html) “Britain spent £654 million preparing for a possible flu pandemic, and £587 million responding to last year's H1N1 outbreak” The £654M for earlier stockpiles is left out. |
| `france_spending` | 660,000,000 | EUR | [Space Group, October 2026, citing the French Court of Auditors](https://www.spacegroup.no/autumn-2009-state-opens-vaccine-centers-spends-e660m-to-vaccinate-fewer-than-10-of-residents) “The Cour des comptes estimated the total cost at 660 million euros” Vaccine and vaccination. |
| `japan_vaccine` | 112,600,000,000 | JPY | [Reuters, 6 October 2009](https://www.investing.com/news/equities-news/update-1-japan-to-buy-h1n1-flu-vaccine-from-glaxo,-novartis-92746) “a contract totalling 112.6 billion yen ($1.26 billion)” Imported vaccine only. Later cuts to the order were not checked. |
| `germany_doses` | 34,000,000 | doses | [Süddeutsche Zeitung, 2010](https://www.sueddeutsche.de/wissen/schweinegrippe-millionen-impfdosen-uebrig-1.987098) “In Deutschland wurden 34 Millionen Impfstoffdosen bestellt” |
| `hesse_cost` | 20,900,000 | EUR | [Süddeutsche Zeitung, 2010](https://www.sueddeutsche.de/wissen/schweinegrippe-millionen-impfdosen-uebrig-1.987098) “Hessen 2,5 Millionen Impfstoffdosen für insgesamt 20,9 Millionen Euro” One German state. |
| `hesse_doses` | 2,500,000 | doses | [Süddeutsche Zeitung, 2010](https://www.sueddeutsche.de/wissen/schweinegrippe-millionen-impfdosen-uebrig-1.987098) “Hessen 2,5 Millionen Impfstoffdosen für insgesamt 20,9 Millionen Euro” |
| `other_countries` | 5,186,856,829 | USD | `canada_spending / fx("CAD", 2009) + uk_spending / fx("GBP", 2009) + france_spending / fx("EUR", 2009) + japan_vaccine / fx("JPY", 2009) + germany_doses * hesse_cost / hesse_doses / fx("EUR", 2009)` Canada $1.75B, United Kingdom $0.91B, France $0.92B, Japan $1.20B, Germany $0.40B. |

Standard values from `data/cost_model.toml`: `range_estimate_high` = 1.7, `range_estimate_low` = 0.6, `tourism_value_added` = 0.6.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Work lost through illness worldwide | Two national studies stand for the world. | No study of world output in 2009 was found. | Use the lower share alone. *Disputed:* A reviewer would add that much lost work is made up later, so lost output is smaller than lost working time. | −$25.7B |
| Work lost through illness worldwide | The often quoted $45B to $55B is not used. | No source with a method was found. |  |  |
| Fewer visitors to Mexico | Half is a loss to society. | Visitors went elsewhere. |  |  |
| Vaccine and public response | Vaccine that was not used is counted. | It was bought because of the outbreak and is a cost of the response. | Count the United States alone. *Disputed:* A reviewer would treat it like the swine flu programme of 1976, where vaccination counts as prevention. | −$7.78B |
| Treatment of the sick | Not measured. | No figure for the whole epidemic was found. |  |  |

## Lives and injuries

Deaths: 151700 / 284500 / 575400 (low / central / high). Dawood and co-authors, Lancet Infectious Diseases 2012: 201,200 respiratory plus 83,300 cardiovascular deaths; range from CDC summary.

Serious injuries: not known (low / central / high). No count compiled.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Often quoted at $45-55B; We found no source with a method behind that number. Treated here as low confidence. Forecast at the time: US advisers described a plausible 30,000 to 90,000 US deaths. CDC later estimated about 12,500. The US spent over $4 billion, and most vaccine arrived after the peak.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Rassy and Smith, Health Economics (Mexico)](https://pubmed.ncbi.nlm.nih.gov/23744805/) | business_interruption | USD 2,800,000,000 (2009) | Mexico's lost overseas tourism over five months. The pork effect was a $27M trade deficit. |
| [US Government Accountability Office, GAO-11-632](https://www.gao.gov/products/gao-11-632) | response_cleanup | USD 4,100,000,000 (2010) | US health department only. The $4.1B is two thirds of $6.15B available by December 2010; the rest was kept for longer-term preparedness. Mostly vaccine purchase and grants to states. |
| [US Government Accountability Office (GAO-11-632)](https://www.gao.gov/assets/a320181.html) | mitigation_post | USD 4,170,000,000 (2010) | Health department spending to December 2010 out of $6.15B available: $1.72B vaccine production, $1.49B state and local response, about $1B other. Part of the state money is response, not prevention. |
