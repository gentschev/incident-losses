# African swine fever, China and South-East Asia

`african-swine-fever-china-2018` · biological · started 2018-08 · confidence low

African swine fever killed or forced the culling of a quarter to a half of China's pigs and roughly doubled pork prices.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $85.8B | $172B | $350B |
| Loss to society | $42.1B | $78B | $161B |
| Loss to those harmed, lives and injuries priced | $85.8B | $172B | $350B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Pigs that died or were culled: property_damage | 26,193.0 | 46,593.3 | 58,304.5 | 1 | adjusted |
| 2 | Pigs not raised while herds recovered: output_loss | 15,489.1 | 28,333.7 | 97,216.2 | 1 | calculated |
| 3 | Culling, disposal and farm hygiene: response_cleanup | 458.4 | 3,034.9 | 5,163.0 | 1 | calculated |
| 4 | Extra money paid for pork: victim_financial_loss | 43,696.9 | 94,068.0 | 188,891.6 | 0 | adjusted |
| 5 | Fences and washing stations: response_cleanup | not measured | not measured | not measured | 1 |  |

### 1. Pigs that died or were culled

Value of the pigs that died or were culled in China and four neighbours. The Asian Development Bank (Weaver and Habib, 2020) gives $27.8B if 30 percent of the pigs were infected and $46.3B if it was 50 percent. Central is the middle and high is the second figure. Low takes a quarter off the first, because some sick pigs were sold for meat before they died and the study counts them as worth nothing.

| | Formula | Gives | Stored, USD of 2019 |
|---|---|---|---|
| low | `stock_30_percent * (1 - sold_early)` | 20,835,000,000 | 20,800,000,000 |
| central | `mean(stock_30_percent, stock_50_percent)` | 37,040,500,000 | 37,000,000,000 |
| high | `stock_50_percent` | 46,301,000,000 | 46,300,000,000 |

To 2025 US dollars: multiply by 1.2593 (US consumer prices).

### 2. Pigs not raised while herds recovered

Profit on pigs that were never born while herds were rebuilt. The number of pigs comes from what China's statistics office reported: 340 million fewer pigs went to slaughter in 2019 to 2021 than at the rate of 2018. The 138 million young pigs that died are taken off, because their value is in the first row. That leaves about 200 million. Each is priced at the profit used by the Asian Development Bank (Weaver and Habib, 2020), $69 at the prices before the disease and $142 at those of August 2019, on average $106. Four neighbours add 6 percent. The study itself gives $22.7B to $77.2B for the same loss. That is profit and not revenue, and it does not overlap with its value of dead stock, but it implies 309 to 516 million unborn pigs in China, more than all the pigs that went missing. High is its upper figure. Low takes the higher number of dead pigs and the lower profit. Share 1: a national shortfall.

| | Formula | Gives | Stored, USD of 2019 |
|---|---|---|---|
| low | `(missing_pigs - dead_young_pigs_50_percent) * profit_per_pig_low * five_countries` | 12,296,470,396 | 12,300,000,000 |
| central | `(missing_pigs - mean(dead_young_pigs_30_percent, dead_young_pigs_50_percent)) * mean(profit_per_pig_low, profit_per_pig_high) * five_countries` | 22,529,019,634 | 22,500,000,000 |
| high | `forgone_50_percent` | 77,223,000,000 | 77,200,000,000 |

To 2025 US dollars: multiply by 1.2593 (US consumer prices).

### 3. Culling, disposal and farm hygiene

Losses of the state in China, $0.36B (You and co-authors, Nature Food, 2021), plus safe disposal of about 177 million dead pigs at the 80 yuan a pig that China pays its farms for it. The number of pigs is the middle of the two cases of the Asian Development Bank. Low is the state's loss alone. High is the standard range for a calculation from sourced numbers. New fences, washing stations and other hygiene on farms are not included, because no figure was found.

| | Formula | Gives | Stored, USD of 2019 |
|---|---|---|---|
| low | `government_loss` | 364,000,000 | 364,000,000 |
| central | `government_loss + mean(dead_pigs_30_percent, dead_pigs_30_percent * 5 / 3) * disposal_per_pig_yuan / fx("CNY", 2019)` | 2,414,455,108 | 2,410,000,000 |
| high | `(government_loss + mean(dead_pigs_30_percent, dead_pigs_30_percent * 5 / 3) * disposal_per_pig_yuan / fx("CNY", 2019)) * range_estimate_high` | 4,104,573,684 | 4,100,000,000 |

To 2025 US dollars: multiply by 1.2593 (US consumer prices).

### 4. Extra money paid for pork

Extra money paid for pork, August 2018 to July 2019. You and co-authors (Nature Food, 2021) give a loss of $84.9B for shoppers. That also contains the value of pork they no longer bought, which is not money. Pork output fell by 21 percent (National Bureau of Statistics, 2019 against 2018). Purchases probably fell a little less, because imports rose. With a straight demand curve and a fall in purchases of 21 percent, extra payments are 88 percent of the shoppers' loss. Low and high are the same share of the study's cases with pork prices 20 percent lower and 40 percent higher. Prices rose further after July 2019, so the full amount was larger. Surviving pig farms gained most of it, so it is a transfer.

| | Formula | Gives | Stored, USD of 2019 |
|---|---|---|---|
| low | `shoppers_loss_low * extra_share` | 34,821,787,709 | 34,700,000,000 |
| central | `shoppers_loss * extra_share` | 74,939,664,804 | 74,700,000,000 |
| high | `shoppers_loss_high * extra_share` | 150,762,011,173 | 150,000,000,000 |

To 2025 US dollars: multiply by 1.2593 (US consumer prices).

### 5. Fences and washing stations

What farms spent on hygiene during the outbreak was not found.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `stock_30_percent` | 27,780,000,000 | USD | [Asian Development Bank (Weaver and Habib), working paper 27, 2020, table 1](https://www.adb.org/sites/default/files/publication/645541/eawp-27-losses-african-swine-fever-prc-neighboring-countries.pdf) “Total \| 27,780 \| 46,301 \| 4,075 \| 6,924 \| 22,734 \| 77,223 \| 54,589 \| 130,448” First column. China and four neighbours, 30 percent of the pigs infected. |
| `stock_50_percent` | 46,301,000,000 | USD | [Asian Development Bank (Weaver and Habib), working paper 27, 2020, table 1](https://www.adb.org/sites/default/files/publication/645541/eawp-27-losses-african-swine-fever-prc-neighboring-countries.pdf) “Total \| 27,780 \| 46,301 \| 4,075 \| 6,924 \| 22,734 \| 77,223 \| 54,589 \| 130,448” Second column. China and four neighbours, 50 percent of the pigs infected. |
| `sold_early` | 0.25 | share | **Our judgement.** The study gives every dead pig a value of zero, although it says that some were sold or eaten. We let a quarter of the value come back. |
| `forgone_30_percent` | 22,734,000,000 | USD | [Asian Development Bank (Weaver and Habib), working paper 27, 2020, table 1](https://www.adb.org/sites/default/files/publication/645541/eawp-27-losses-african-swine-fever-prc-neighboring-countries.pdf) “an additional $23 billion–$77 billion in revenue forgone, calculated on the basis of approximate average profit per finished pig” Fifth column of table 1. The text says that it is a profit per pig, although the column is called revenue. It values pigs that were never born, because sows had died. |
| `forgone_50_percent` | 77,223,000,000 | USD | [Asian Development Bank (Weaver and Habib), working paper 27, 2020, table 1](https://www.adb.org/sites/default/files/publication/645541/eawp-27-losses-african-swine-fever-prc-neighboring-countries.pdf) “Total \| 27,780 \| 46,301 \| 4,075 \| 6,924 \| 22,734 \| 77,223 \| 54,589 \| 130,448” Sixth column of table 1. |
| `government_loss` | 364,000,000 | USD | [You and co-authors, Nature Food 2021](https://www.nature.com/articles/s43016-021-00362-1) Losses of the state in China. Table 2 shows $0.37B. What it contains is explained only in a supplement that was not read, so a part may be payment for culled pigs. |
| `shoppers_loss` | 84,900,000,000 | USD | [You and co-authors, Nature Food 2021](https://www.nature.com/articles/s43016-021-00362-1) “The decrease in consumer surplus caused by the outbreaks of ASF is estimated to be US$84.9 billion” August 2018 to July 2019. |
| `shoppers_loss_low` | 39,450,000,000 | USD | [You and co-authors, Nature Food 2021, table 2](https://www.nature.com/articles/s43016-021-00362-1/tables/2) “The price of pig carcasses and pork is 20% lower than reference \| 9.14 \| 11.6 \| 39.45” Pork prices 20 percent lower than in the main case. |
| `shoppers_loss_high` | 170,800,000,000 | USD | [You and co-authors, Nature Food 2021, table 2](https://www.nature.com/articles/s43016-021-00362-1/tables/2) “The price of pig carcasses and pork is 40% higher than reference \| 15.99 \| 20.3 \| 170.80” Pork prices 40 percent higher than in the main case. |
| `fall_in_purchases` | 0.21 | share | [National Bureau of Statistics of China, via Reuters, January 2020](https://sg.finance.yahoo.com/news/chinas-2019-pork-output-plunges-024957182.html) “produced 42.55 million tonnes of the meat last year, down 21.3% from 2018” This is the fall in output. Purchases stand behind it and probably fell a little less, because imports rose. |
| `extra_share` | 0.882682 | share | `(1 - fall_in_purchases) / (1 - fall_in_purchases / 2)` With a straight demand curve, the part of the shoppers' loss that is money paid on pork still bought. |
| `slaughter_2019` | 544,190,000 | pigs | [National Bureau of Statistics of China, via Reuters, January 2020](https://sg.finance.yahoo.com/news/chinas-2019-pork-output-plunges-024957182.html) Pigs sent to slaughter in 2019. The same report gives a fall of 21.6 percent from 2018. |
| `fall_in_slaughter_2019` | 0.216 | share | [National Bureau of Statistics of China, via Reuters, January 2020](https://sg.finance.yahoo.com/news/chinas-2019-pork-output-plunges-024957182.html) 2019 against 2018. It gives 694 million pigs for 2018. |
| `slaughter_2020` | 527,040,000 | pigs | [National Bureau of Statistics of China, via Mexican Pork](https://mexicanpork.org/china-pork-output-recovers-sharply-in-2020-down-3-3-year-on-year-stats-bureau) |
| `slaughter_2021` | 671,280,000 | pigs | [National Bureau of Statistics of China, via The Poultry Site](https://www.thepoultrysite.com/news/2022/01/china-meat-production-up-eggs-down) |
| `missing_pigs` | 339,849,694 | pigs | `3 * slaughter_2019 / (1 - fall_in_slaughter_2019) - slaughter_2019 - slaughter_2020 - slaughter_2021` Pigs not sent to slaughter in 2019 to 2021, measured against three years at the number of 2018. |
| `dead_young_pigs_30_percent` | 103,500,000 | pigs | [Asian Development Bank (Weaver and Habib, 2020), table A3](https://www.adb.org/sites/default/files/publication/645541/eawp-27-losses-african-swine-fever-prc-neighboring-countries.pdf) Piglets and growing pigs that died in China with 30 percent infected: 32.12 + 22.84 + 28.55 + 19.99 million, small and large farms. |
| `dead_young_pigs_50_percent` | 172,500,000 | pigs | `dead_young_pigs_30_percent * 5 / 3` The study uses the same death rates with 50 percent infected. |
| `dead_sows_30_percent` | 15,470,000 | sows | [Asian Development Bank (Weaver and Habib, 2020), table A3](https://www.adb.org/sites/default/files/publication/645541/eawp-27-losses-african-swine-fever-prc-neighboring-countries.pdf) China: 10.71 + 4.76 million. |
| `pigs_per_sow` | 20 | pigs a year | [Asian Development Bank (Weaver and Habib, 2020)](https://www.adb.org/sites/default/files/publication/645541/eawp-27-losses-african-swine-fever-prc-neighboring-countries.pdf) Pigs sold per sow in a year. The study counts one year of lost litters for each dead sow. |
| `forgone_china_30_percent` | 21,486,000,000 | USD | [Asian Development Bank (Weaver and Habib, 2020), table 1](https://www.adb.org/sites/default/files/publication/645541/eawp-27-losses-african-swine-fever-prc-neighboring-countries.pdf) China alone. |
| `forgone_china_50_percent` | 72,981,000,000 | USD | [Asian Development Bank (Weaver and Habib, 2020), table 1](https://www.adb.org/sites/default/files/publication/645541/eawp-27-losses-african-swine-fever-prc-neighboring-countries.pdf) China alone. |
| `profit_per_pig_low` | 69.4441 | USD a pig | `forgone_china_30_percent / (dead_sows_30_percent * pigs_per_sow)` Profit per unborn pig that the study uses in its first case. Prices before the disease: about $69. |
| `profit_per_pig_high` | 141.527 | USD a pig | `forgone_china_50_percent / (dead_sows_30_percent * 5 / 3 * pigs_per_sow)` The same in its second case, with the higher prices of August 2019: about $142. |
| `five_countries` | 1.05808 | ratio | `forgone_30_percent / forgone_china_30_percent` Adds the four neighbours: 1.06. |
| `dead_pigs_30_percent` | 132,800,000 | pigs | [Asian Development Bank (Weaver and Habib, 2020), table A3](https://www.adb.org/sites/default/files/publication/645541/eawp-27-losses-african-swine-fever-prc-neighboring-countries.pdf) China and four neighbours, all ages, 30 percent infected. |
| `disposal_per_pig_yuan` | 80 | CNY a pig | [WATTAgNet, state subsidy for safe disposal of dead pigs](https://www.wattagnet.com/home/article/15522367/large-scale-chinese-pig-farms-to-benefit-from-subsidy-plan-wattagnet) What the state pays a farm for each dead pig that is disposed of safely. Press reports put the cost for a grown pig at about twice as much. |

Standard values from `data/cost_model.toml`: `range_estimate_high` = 1.7.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Pigs that died or were culled | The middle of the two infection rates of the study is used. | It is the rule for a published range. Nothing in the study makes one rate more likely. | Use the lower rate, which fits the official fall in the number of pigs better. | −$7.46B |
| Pigs not raised while herds recovered | The number of unborn pigs comes from official slaughter figures and not from the study. | The study assumes a full year of lost litters for every dead sow. That gives more unborn pigs than all the pigs that went missing in three years. | Take the middle of the published range as it is. *Disputed:* A reviewer would point out that the official figures are contested and may hide part of the fall. | +$24.4B |
| Pigs not raised while herds recovered | Young pigs that died are taken off the missing pigs. | Their full value is in the row for dead stock. |  |  |
| Extra money paid for pork | Extra payments count as a loss to those harmed and not as a loss to society. | Surviving farms gained the money. | Leave them out of both totals. The loss to those harmed would then be the three other rows alone. *Disputed:* A reviewer would show the loss without this row first, and add payments for dearer pork only when they are measured from the pork that was bought. | not worked out |
| Extra money paid for pork | The fall in pork output stands in for the fall in purchases. | No figure for purchases was on record. | Use purchases by households. They probably fell a little less, so the extra payments would be larger. *Disputed:* A reviewer would use domestic purchases and not output for the 21 percent. | not worked out |
| the whole record | A figure of 1 trillion yuan quoted from a Chinese academic is not used. | It could not be verified. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). Does not infect people.

Serious injuries: 0 / 0 / 0 (low / central / high). None.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Chinese inventory data are contested. More than half of the loss to those harmed is what shoppers paid extra for pork, which surviving farms gained. The loss to society leaves it out. A figure of 1 trillion yuan (about $140B) has been quoted from a Chinese academic; not verified.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [You and co-authors, Nature Food](https://www.nature.com/articles/s43016-021-00362-1) | total_economic | USD 111,200,000,000 (2019) | Dollar amount worked out by us from the source. August 2018 to July 2019. Published as 0.78% of 2019 GDP; $111.2B is our conversion on GDP of about $14.3T, which matches the study's scenario table ($160.2B = 1.12%). In the scenarios about 65-85% is lost consumer surplus from higher prices, most of which is a transfer to surviving pig farmers and does not belong in a loss to society. |
| [Weaver and Habib, Asian Development Bank](https://www.adb.org/sites/default/files/publication/645541/eawp-27-losses-african-swine-fever-prc-neighboring-countries.pdf) | direct_damage | USD 54,600,000,000 to 130,400,000,000 (2019) | China $50-121B and four neighbours $4-9B. Stock losses $28-46B, replacement breeding animals $4-7B, revenue forgone $23-77B. The last is close to double counting: a pig's market value already contains the profit from raising it. |
| [You and co-authors, Nature Food (shoppers)](https://www.nature.com/articles/s43016-021-00362-1) | victim_financial_loss | USD 84,900,000,000 (2019) | Shoppers' loss from dearer pork, August 2018 to July 2019. Part of the $111.2B total. $39.5B to $249.9B in the study's price scenarios. Mostly a transfer to surviving farms. |
