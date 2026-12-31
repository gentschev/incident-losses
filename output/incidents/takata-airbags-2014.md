# Takata airbag inflator recalls

`takata-airbags-2014` · transport · started 2014 · confidence medium

Inflators could burst; about 100 million recalled.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $16.6B | $22B | $35.3B |
| Loss to society | $16.6B | $22B | $35.3B |
| Loss to those harmed, lives and injuries priced | $16.7B | $22.3B | $36.2B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Recalls of Japanese car makers: response_cleanup | 13,231.7 | 16,393.3 | 19,906.2 | 1 | adjusted |
| 2 | Recalls of other car makers: response_cleanup | 3,308.9 | 5,523.1 | 15,176.0 | 1 | calculated |
| 3 | Lawyers: legal_admin | 19.2 | 57.7 | 192.3 | 1 | calculated |

### 1. Recalls of Japanese car makers

Recall cost booked by Japanese car makers: 1.4 trillion yen in total (Nikkei, August 2017). Low counts only the two largest, Toyota with 570 billion and Honda with 556 billion. High is the 1.7 trillion of liabilities that Tokyo Shoko Research gave for Takata, which are mostly the same recall costs.

| | Formula | Gives | Stored, JPY of 2017 |
|---|---|---|---|
| low | `toyota + honda` | 1,126,000,000,000 | 1,130,000,000,000 |
| central | `japan_booked` | 1,400,000,000,000 | 1,400,000,000,000 |
| high | `takata_liabilities` | 1,700,000,000,000 | 1,700,000,000,000 |

To 2025 US dollars: divide by 112.2 JPY for a dollar, then multiply by 1.3134 (US consumer prices).

### 2. Recalls of other car makers

Recall cost booked by other car makers: General Motors $1.1B, Ford $610M, Daimler 563 million euros, Audi 232 million euros, BMW about 200 million, Stellantis 1,719 million euros in 2024 to 2026. The euro amounts are changed to dollars at the rate of their own year and then to prices of 2020. Low leaves out BMW and Stellantis. High brings the total for all makers to the $24B that Takata itself expected. Takata's own debts to car makers repay the same costs and are not added.

| | Formula | Gives | Stored, USD of 2020 |
|---|---|---|---|
| low | `gm + ford + (daimler + audi) / fx("EUR", 2016) * cpi(2016, 2020)` | 2,658,933,022 | 2,660,000,000 |
| central | `gm + ford + (daimler + audi + bmw) / fx("EUR", 2016) * cpi(2016, 2020) + stellantis_2024 / fx("EUR", 2024) * cpi(2024, 2020) + stellantis_2025 / fx("EUR", 2025) * cpi(2025, 2020) + stellantis_2026 / fx("EUR", 2026) * cpi(2026, 2020)` | 4,437,405,107 | 4,440,000,000 |
| high | `(takata_estimate - japan_booked / fx("JPY", 2017)) * cpi(2017, 2020)` | 12,161,873,380 | 12,200,000,000 |

To 2025 US dollars: multiply by 1.2439 (US consumer prices).

### 3. Lawyers

3 percent (1 to 10) of about $1.5B of US settlements for lost value and expenses of car owners. The settlements themselves are money moved from makers to owners.

| | Formula | Gives | Stored, USD of 2018 |
|---|---|---|---|
| low | `legal_other_low * owner_settlements` | 14,991,000 | 15,000,000 |
| central | `legal_other_central * owner_settlements` | 44,973,000 | 45,000,000 |
| high | `legal_other_high * owner_settlements` | 149,910,000 | 150,000,000 |

To 2025 US dollars: multiply by 1.2821 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `japan_booked` | 1,400,000,000,000 | JPY | [Nikkei, August 2017](https://www.nikkei.com/article/DGXLZO20419780V20C17A8EA6000/) “費用総額1.4兆円” Booked by Japanese car makers up to August 2017. |
| `takata_liabilities` | 1,700,000,000,000 | JPY | [Tokyo Shoko Research, via Industry Week, June 2017](https://www.industryweek.com/leadership/companies-executives/article/22020822/roiled-by-airbag-recall-crisis-takata-files-for-bankruptcy) “would total about 1.7 trillion yen if recall costs were included” Liabilities of Takata, mostly the same recall costs. |
| `gm` | 1,100,000,000 | USD | [General Motors, annual report 2023](https://www.sec.gov/Archives/edgar/data/1467858/000146785824000031/gm-20231231.htm) “warranty accrual of $1.1 billion” |
| `ford` | 610,000,000 | USD | [Detroit News, January 2021](https://www.detroitnews.com/story/business/autos/ford/2021/01/21/air-bag-recall-cost-610-million-ford-motor-co-says/6663555002) “Air bag recall to cost $610 million, Ford Motor Co. says” One recall of three million vehicles. |
| `daimler` | 563,000,000 | EUR | [Business Times (Reuters), June 2017](https://www.businesstimes.com.sg/companies-markets/transport-logistics/honda-carmakers-say-they-may-end-most-takata-costs) “Daimler AG said its costs tied to the recall were 563 million euros last year” Cost of 2016. |
| `audi` | 232,000,000 | EUR | [Business Times (Reuters), June 2017](https://www.businesstimes.com.sg/companies-markets/transport-logistics/honda-carmakers-say-they-may-end-most-takata-costs) “set aside 232 million euros” |
| `bmw` | 200,000,000 | EUR | [Bloomberg, via Gardner Business Media 2017](https://www.gardnerweb.com/news/carmakers-expect-to-pay-most-takata-recall-costs) “Audi, BMW and Daimler have set aside €232 million ($260 million), approximately €200 million ($224 million) and €563 million” |
| `stellantis_2024` | 768,000,000 | EUR | [Stellantis, annual report 2025](https://www.sec.gov/Archives/edgar/data/1605484/000160548426000021/stellantis-20251231.htm) “€768 million for an extension of Takata airbags recall campaign” |
| `stellantis_2025` | 622,000,000 | EUR | [Stellantis, annual report 2025](https://www.sec.gov/Archives/edgar/data/1605484/000160548426000021/stellantis-20251231.htm) Further charge in 2025. |
| `stellantis_2026` | 329,000,000 | EUR | [Ideal Investisseur 2026](https://www.ideal-investisseur.fr/en/stock-news/stellantis-329-million-euros-in-charges-linked-to-takata-airbags-in-2026-ahead-of-the-french-agreement/31691.html) The amount is in the address of the page. |
| `takata_estimate` | 24,000,000,000 | USD | [Takata, via Kiplinger](https://www.kiplinger.com/slideshow/investing/t052-s000-10-biggest-product-recalls-of-all-time/index.html) “Takata estimated total recall costs of $24 billion” |
| `owners_honda` | 605,000,000 | USD | [Investing.com (Reuters)](https://www.investing.com/news/stock-market-news/vw-reaches-42-million-settlement-with-us-owners-over-takata-air-bags-2605689) Honda. |
| `owners_ford` | 299,100,000 | USD | [Investing.com (Reuters)](https://www.investing.com/news/stock-market-news/vw-reaches-42-million-settlement-with-us-owners-over-takata-air-bags-2605689) Ford. |
| `owners_vw` | 42,000,000 | USD | [Investing.com (Reuters)](https://www.investing.com/news/stock-market-news/vw-reaches-42-million-settlement-with-us-owners-over-takata-air-bags-2605689) “VW reaches $42 million settlement” Volkswagen. |
| `owners_four` | 553,000,000 | USD | [Industry Week, June 2017](https://www.industryweek.com/leadership/companies-executives/article/22020822/roiled-by-airbag-recall-crisis-takata-files-for-bankruptcy) “worth $553 million to resolve economic-loss claims” Toyota, Subaru, Mazda and BMW. |
| `honda` | 556,000,000,000 | JPY | [Bloomberg, via Gardner Business Media 2017](https://www.gardnerweb.com/news/carmakers-expect-to-pay-most-takata-recall-costs) “Honda has allocated 556 billion yen ($5 billion)” |
| `owner_settlements` | 1,499,100,000 | USD | `owners_honda + owners_ford + owners_vw + owners_four` $1.5B. |
| `toyota` | 570,000,000,000 | JPY | [Bloomberg, via Gardner Business Media 2017](https://www.gardnerweb.com/news/carmakers-expect-to-pay-most-takata-recall-costs) “Toyota has set aside 570 billion yen ($5.1 billion) for Takata airbag inflator replacements” |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| the whole record | What the car makers booked is the measure of the cost. | They paid for the recalls, because Takata went bankrupt. The cost is then counted once. | Use the estimate of Takata for all makers, $24B. | not worked out |
| the whole record | The debts of Takata to car makers are not added. | They repay the same costs. |  |  |
| Recalls of Japanese car makers | The total of Nikkei is used and not the sum of single makers. | It covers all Japanese makers. |  |  |
| Recalls of other car makers | Later charges of Stellantis, 2024 to 2026, are in the central case. | The recalls continue, and the charges are for the same inflators. | Leave them out with BMW, as the low case does. | −$2.21B |
| the whole record | The $12B in an article of the insolvency association INSOL Europe is not used. | It is taken from press reports. |  |  |
| Lawyers | The settlements with car owners are the measure for lawyers and are not a loss themselves. | They are money moved from makers to owners. |  |  |

## Lives and injuries

Deaths: 51 / 63 / 64 (low / central / high). 28 deaths in the United States (National Highway Traffic Safety Administration), 23 in France including its overseas territories (Franceinfo, November 2026), 5 in Malaysia, and at least 7 in other countries. High adds one in Australia.

Serious injuries: not known (low / central / high). At least 400 people are said to have been injured in the United States. How many were in hospital or left with lasting harm is not known.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The cost of replacing the inflators is counted once, in the accounts of the car makers. Takata's own estimate of $24B covers the same costs and sets the high case. Recalls continue: Stellantis booked further charges in 2025 and 2026.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [INSOL Europe article](https://www.insol-europe.org/download/documents/1012) | response_cleanup | USD 12,000,000,000 (2016) | Replacement and repair, press-derived. |
| [Kiplinger (Takata estimate)](https://www.kiplinger.com/slideshow/investing/t052-s000-10-biggest-product-recalls-of-all-time/index.html) | total_economic | USD 24,000,000,000 (2016) | Takata's own estimate. |
| [Fox Business (Honda)](https://www.foxbusiness.com/markets/takata-bankruptcy-may-put-recall-costs-squarely-on-automakers) | response_cleanup | USD 5,000,000,000 (2017) | Honda alone. |
| [Nikkei, total for Japanese car makers](https://www.nikkei.com/article/DGXLZO20419780V20C17A8EA6000/) | response_cleanup | JPY 1,400,000,000,000 (2017) | Recall cost booked by Japanese car makers up to August 2017. |
| [Ford, via Detroit News](https://www.detroitnews.com/story/business/autos/ford/2021/01/21/air-bag-recall-cost-610-million-ford-motor-co-says/6663555002) | response_cleanup | USD 610,000,000 (2020) | One recall of three million vehicles. |
| [Stellantis annual report 2025](https://www.sec.gov/Archives/edgar/data/1605484/000160548426000021/stellantis-20251231.htm) | response_cleanup | EUR 768,000,000 (2024) | Extension of the recall. A further 622 million euros followed in 2025. |
