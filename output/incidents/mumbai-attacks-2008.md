# Mumbai attacks

`mumbai-attacks-2008` · terrorism_cbrn · started 2008-11-26 · confidence low

Ten gunmen attacked hotels, a railway station and other sites over 60 hours.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $284M | $541M | $1.72B |
| Loss to society | $189M | $329M | $947M |
| Loss to those harmed, lives and injuries priced | $645M | $1.42B | $4.61B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Restoring the two hotels: property_damage | 93.5 | 118.2 | 171.9 | 1 | calculated |
| 2 | Hotels' lost margin while closed: business_interruption | 45.4 | 103.1 | 175.3 | 0.5 | calculated |
| 3 | Fewer foreign visitors: output_loss | 145.4 | 319.3 | 1,374.8 | 0.5 | calculated |

### 1. Restoring the two hotels

Restoring the Taj cost Rs 175 crore (Daily Jagran) and the Oberoi Rs 158 crore to 180 crore (Indian Express), of which central takes the middle. Low uses the Rs 114 crore of property loss that the Taj reported in 2010. High is the first estimate of the insurers for all the hotels, Rs 500 crore, which includes lost business; they later cut it to Rs 400 crore. Heritage rooms were restored, so nothing was taken off for age.

| | Formula | Gives | Stored, INR of 2008 |
|---|---|---|---|
| low | `taj_damage + oberoi_low` | 2,720,000,000 | 2,720,000,000 |
| central | `taj_restoration + mean(oberoi_low, oberoi_high)` | 3,440,000,000 | 3,440,000,000 |
| high | `insurers_first` | 5,000,000,000 | 5,000,000,000 |

To 2025 US dollars: divide by 43.51 INR for a dollar, then multiply by 1.4953 (US consumer prices).

### 2. Hotels' lost margin while closed

The Oberoi lost Rs 220 crore of sales while closed; the Taj similar or more, taken as Rs 280 crore. Margin 60 percent, the default for hotels: Rs 300 crore, or 3 billion rupees. Low is the Oberoi alone. High is the standard range for an estimate. Other hotels took part of the guests, so the share is 0.5.

| | Formula | Gives | Stored, INR of 2008 |
|---|---|---|---|
| low | `oberoi_lost_sales * margin_hotel` | 1,320,000,000 | 1,320,000,000 |
| central | `(oberoi_lost_sales + taj_lost_sales) * margin_hotel` | 3,000,000,000 | 3,000,000,000 |
| high | `(oberoi_lost_sales + taj_lost_sales) * margin_hotel * range_estimate_high` | 5,100,000,000 | 5,100,000,000 |

To 2025 US dollars: divide by 43.51 INR for a dollar, then multiply by 1.4953 (US consumer prices).

### 3. Fewer foreign visitors

Fewer foreign visitors. Arrivals in India were 12.5 percent lower in December 2008 than a year before, and 9.3 percent lower in January to June 2009, about 328,000 people together. Each visitor spent about Rs 94,000 (tourism ministry), of which 60 percent is value added. Half of the fall is put down to the attacks, because the financial crisis was cutting travel in the same months. Low counts all of the fall in December only. High is the Assocham figure for all trade in the city. Visitors went elsewhere, so the share is 0.5.

| | Formula | Gives | Stored, INR of 2008 |
|---|---|---|---|
| low | `fewer_december * visitor_value` | 4,226,744,246 | 4,230,000,000 |
| central | `fewer_visitors * visitor_value * attack_share` | 9,291,057,968 | 9,290,000,000 |
| high | `assocham_loss` | 40,000,000,000 | 40,000,000,000 |

To 2025 US dollars: divide by 43.51 INR for a dollar, then multiply by 1.4953 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `oberoi_lost_sales` | 2,200,000,000 | INR | [Indian Express, on the reopening of the Oberoi](https://indianexpress.com/article/news-archive/web/putting-2611-behind-the-new-oberoi-is-read/) “lost business worth Rs 220 crore during the period it was closed” |
| `taj_lost_sales` | 2,800,000,000 | INR | **Our judgement.** The Taj lost as much as the Oberoi or more, taken as Rs 280 crore. |
| `assocham_loss` | 40,000,000,000 | INR | [Assocham (industry body), via Business Today](https://www.businesstoday.in/magazine/cover-story/story/the-cost-of-terror-127822-2008-12-11) “has resulted in a loss of roughly Rs 4,000 crore to Mumbai” |
| `taj_restoration` | 1,750,000,000 | INR | [The Daily Jagran](https://www.thedailyjagran.com/india/news/how-mumbais-taj-hotel-survived-2611-terrorist-attack-and-reopened-in-21-months-all-about-its-legacy-10337762) “the Taj Mahal Hotel underwent Rs 175 crore architectural restoration” |
| `taj_damage` | 1,140,000,000 | INR | [Business Standard, January 2010, quoting a manager of the hotel](https://www.business-standard.com/article/finance/mumbai-attacks-may-cost-insurers-rs-500-cr-110010700207_1.html) “suffered losses of more than Rs 114 crore because of destruction of property” |
| `oberoi_low` | 1,580,000,000 | INR | [Indian Express, on the reopening of the Oberoi](https://indianexpress.com/article/news-archive/web/putting-2611-behind-the-new-oberoi-is-read/) “cost the group between Rs 158 crore and Rs 180 crore” |
| `oberoi_high` | 1,800,000,000 | INR | [Indian Express, on the reopening of the Oberoi](https://indianexpress.com/article/news-archive/web/putting-2611-behind-the-new-oberoi-is-read/) “cost the group between Rs 158 crore and Rs 180 crore” |
| `insurers_first` | 5,000,000,000 | INR | [Indian insurance terror pool, via BusinessLine](https://www.thehindubusinessline.com/money-and-banking/loss-from-2611-taj-attack-put-at-rs-400-cr/article20380750.ece1) “reduced from Rs 500 crore to Rs 400 crore” First estimate for all the hotels, lost business included. |
| `arrivals_dec` | 521,990 | visitors | [GKToday, on figures of the tourism ministry](https://www.gktoday.in/tourism-in-india_22) “In December 2008, about 521,990 tourists came to India – a 12.5 percent decline” |
| `fall_dec` | 0.125 | share | [GKToday, on figures of the tourism ministry](https://www.gktoday.in/tourism-in-india_22) “a 12.5 percent decline compared to December 2007” |
| `arrivals_h1` | 2,470,000 | visitors | [Economic Times, on figures of the tourism ministry](https://economictimes.indiatimes.com/industry/services/travel/tourist-inflow-hit-by-strong-rupee-mumbai-terror-attack/articleshow/4895512.cms) “2.47 million in January-June period, down 9.3%” January to June 2009. |
| `fall_h1` | 0.093 | share | [Economic Times, on figures of the tourism ministry](https://economictimes.indiatimes.com/industry/services/travel/tourist-inflow-hit-by-strong-rupee-mumbai-terror-attack/articleshow/4895512.cms) “2.47 million in January-June period, down 9.3%” |
| `receipts_2008` | 507,300,000,000 | INR | [Press Information Bureau, Government of India](https://www.pib.gov.in/newsite/erelcontent.aspx?lang=2&reg=48&relid=53176) Foreign exchange earnings from tourism in 2008, Rs 50,730 crore. |
| `arrivals_2008` | 5,370,000 | visitors | [Press Information Bureau, Government of India](https://www.pib.gov.in/newsite/erelcontent.aspx?lang=2&reg=48&relid=53176) “A total of 5.37 million tourists visited India in 2008” |
| `attack_share` | 0.5 | share | **Our judgement.** Half of the fall is put down to the attacks and half to the financial crisis. World travel fell in the same months, and no source separates the two. |
| `fewer_visitors` | 327,834 | visitors | `arrivals_dec * fall_dec / (1 - fall_dec) + arrivals_h1 * fall_h1 / (1 - fall_h1)` Visitors missing against the same months a year before, December 2008 to June 2009. |
| `fewer_december` | 74,570 | visitors | `arrivals_dec * fall_dec / (1 - fall_dec)` The same for December 2008 alone. |
| `visitor_value` | 56,682 | INR a visitor | `receipts_2008 / arrivals_2008 * tourism_value_added` Spending of one visitor times the value added in it. |

Standard values from `data/cost_model.toml`: `margin_hotel` = 0.6, `range_estimate_high` = 1.7.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Fewer foreign visitors | Half of the fall in foreign visitors is counted. The Assocham figure is only the high case. | The financial crisis was cutting travel in the same season, and Assocham gave no method. | Count the whole fall. | +$319M |

## Lives and injuries

Deaths: 164 / 166 / 172 (low / central / high). 164 excluding attackers (Home Minister, December 2008), later 166; 172 in the Swiss Re table.

Serious injuries: not known / 117 / 304 (low / central / high). 304 injured; 38.5 percent of those who reached hospital needed major surgery (study in PubMed 22106250), which gives 117. High is all injured.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

More than half of the total is an assumed loss of tourism.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Assocham (industry body), via Business Today](https://www.businesstoday.in/magazine/cover-story/story/the-cost-of-terror-127822-2008-12-11) | business_interruption | INR 40,000,000,000 (2008) | Rs 4,000 crore. Issued within two weeks 'after talking to companies'; no method. Lost trade that was largely made up later. |
| [Indian insurance terror pool, via BusinessLine](https://www.thehindubusinessline.com/money-and-banking/loss-from-2611-taj-attack-put-at-rs-400-cr/article20380750.ece1) | insured | INR 4,000,000,000 (2009) | Rs 400 crore, property and business interruption of the hotels; cut from Rs 500 crore. |
