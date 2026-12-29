# Grenfell Tower fire

`grenfell-2017` · power_infrastructure · started 2017-06-14 · confidence medium

Flammable cladding spread a flat fire up the tower.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $792M | $998M | $1.24B |
| Loss to society | $792M | $998M | $1.24B |
| Loss to those harmed, lives and injuries priced | $942M | $1.36B | $2.26B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Borough and government response spending: response_cleanup | 403.2 | 498.4 | 689.5 | 1 | calculated |
| 2 | Public inquiry, police and lawyers: legal_admin | 369.0 | 465.6 | 496.4 | 1 | calculated |
| 3 | Tower destroyed: property_damage | 20.3 | 33.8 | 57.5 | 1 | adopted |
| 4 | Contents of the flats: property_damage | not measured | not measured | not measured | 1 |  |
| 5 | Civil settlement (beside loss): death_injury_compensation (beside the loss, not added) | 197.0 | 197.0 | 246.9 | 0 | adopted |

### 1. Borough and government response spending

Borough spending of £469 million less £235 million used to buy 307 homes, which the borough still owns, = £234 million. Central government set aside £291 million for the site and a memorial together. The split is not published; half is counted, because a memorial is not a loss. Low counts a quarter. High counts all of it.

| | Formula | Gives | Stored, GBP of 2023 |
|---|---|---|---|
| low | `borough - homes + government * site_quarter` | 306,750,000 | 307,000,000 |
| central | `borough - homes + government * half` | 379,500,000 | 379,500,000 |
| high | `borough - homes + government` | 525,000,000 | 525,000,000 |

To 2025 US dollars: divide by 0.8045 GBP for a dollar, then multiply by 1.0566 (US consumer prices).

### 2. Public inquiry, police and lawyers

Public inquiry £178 million, police investigation £127 million, lawyers of the cladding maker £35 million and of the fire brigade £14.5 million. Low is the £231 million for inquiry and police known in 2023 plus the lawyers. High uses £150 million for the police.

| | Formula | Gives | Stored, GBP of 2023 |
|---|---|---|---|
| low | `known_2023 + arconic_lawyers + brigade_lawyers` | 280,500,000 | 281,000,000 |
| central | `inquiry + police + arconic_lawyers + brigade_lawyers` | 354,500,000 | 354,500,000 |
| high | `inquiry + police_high + arconic_lawyers + brigade_lawyers` | 377,500,000 | 378,000,000 |

To 2025 US dollars: divide by 0.8045 GBP for a dollar, then multiply by 1.0566 (US consumer prices).

### 3. Tower destroyed

The tower was insured for £20 million. It was built in 1974 and renewed in 2016, and its market value is not known. Low and high are the standard range for an estimate (0.6 and 1.7 times).

| | Formula | Gives | Stored, GBP of 2017 |
|---|---|---|---|
| low | `(insured) * range_estimate_low` | 12,000,000 | 12,000,000 |
| central | `insured` | 20,000,000 | 20,000,000 |
| high | `(insured) * range_estimate_high` | 34,000,000 | 34,000,000 |

To 2025 US dollars: divide by 0.777 GBP for a dollar, then multiply by 1.3134 (US consumer prices).

### 4. Contents of the flats

Contents of about 129 flats. No figure was read.

### 5. Civil settlement (beside loss)

Civil settlement for about 900 survivors and relatives. Sums set aside by two contractors are part of it. High adds a quarter, the standard for reported amounts, for claims settled apart.

| | Formula | Gives | Stored, GBP of 2023 |
|---|---|---|---|
| low | `settlement` | 150,000,000 | 150,000,000 |
| central | `settlement` | 150,000,000 | 150,000,000 |
| high | `settlement * range_reported_high` | 187,500,000 | 188,000,000 |

To 2025 US dollars: divide by 0.8045 GBP for a dollar, then multiply by 1.0566 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `borough` | 469,000,000 | GBP | [Fire Protection Association, on the Guardian count](https://www.thefpa.co.uk/news/financial-cost-of-grenfell-tower-fire-grows-to-over-one-billion) “It includes £469 million that has either been spent or budgeted by the Royal Borough of Kensington and Chelsea (RBKC) as part of its” Spent or budgeted by the borough. |
| `homes` | 235,000,000 | GBP | [Independent, October 2018](https://www.independent.co.uk/news/uk/home-news/grenfell-tower-victims-hotels-housing-fire-kensington-chelsea-council-rbkc-a8571106.html) “the council spent £235m on buying 307 properties intended for Grenfell residents” |
| `government` | 291,000,000 | GBP | [Fire Protection Association, on the Guardian count](https://www.thefpa.co.uk/news/financial-cost-of-grenfell-tower-fire-grows-to-over-one-billion) “£291 million that the government has allocated for ownership and responsibility of the Grenfell Tower site” Site and memorial together. |
| `half` | 0.5 | share | **Our judgement.** The split between site and memorial is not published; half is counted, because a memorial is not a loss. |
| `known_2023` | 231,000,000 | GBP | [Wikipedia, Grenfell Tower fire, on the Guardian count](https://en.wikipedia.org/wiki/Grenfell_Tower_fire) “£231 million for the public inquiry and the police investigation” Known in 2023. |
| `inquiry` | 178,000,000 | GBP | [Wikipedia, Grenfell Tower Inquiry](https://en.wikipedia.org/wiki/Grenfell_Tower_Inquiry) “The final cost of the inquiry, incurred between 1 August 2017 and 31 January 2025, was £178 million.” |
| `police` | 127,000,000 | GBP | [BBC News](http://news.bbc.co.uk/news/articles/c1l7y10d3reo) “costing £127m to date” |
| `police_high` | 150,000,000 | GBP | [GB News, May 2026](https://www.gbnews.com/news/grenfell-tower-fire-criminal-charges-met-police) “The investigation has cost around £150 million” |
| `arconic_lawyers` | 35,000,000 | GBP | [Wikipedia, Grenfell Tower fire](https://en.wikipedia.org/wiki/Grenfell_Tower_fire) “£35 million paid to Arconic's lawyers and advisers” |
| `brigade_lawyers` | 14,500,000 | GBP | [Wikipedia, Grenfell Tower fire](https://en.wikipedia.org/wiki/Grenfell_Tower_fire) “£14.5 million spent on legal fees by the London” London Fire Brigade. |
| `insured` | 20,000,000 | GBP | [Wikipedia, Grenfell Tower fire](https://en.wikipedia.org/wiki/Grenfell_Tower_fire) “insured by Protector Forsikring ASA for £20 million” |
| `settlement` | 150,000,000 | GBP | [Wikipedia, Grenfell Tower fire](https://en.wikipedia.org/wiki/Grenfell_Tower_fire) “£150 million obtained in compensation through civil court proceedings by survivors and family members” |
| `site_quarter` | 0.25 | share | **Our judgement.** Low case for the part of the government money that is not the memorial. |

Standard values from `data/cost_model.toml`: `range_estimate_high` = 1.7, `range_estimate_low` = 0.6, `range_reported_high` = 1.25.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Borough and government response spending | Homes bought for survivors are taken out. | The borough still owns them. | Count them. | +$309M |
| Borough and government response spending | Half of the government money for the site and memorial counts. | The split is not published and a memorial is not a loss. | Count all of it. *Disputed:* A reviewer would say the total depends on whether the memorial and the public inquiry count as costs of the fire, and on the missing contents of the flats. | +$191M |

## Lives and injuries

Deaths: 72 / 72 / 72 (low / central / high). Guardian

Serious injuries: not known (low / central / high). Not known. The number of people admitted to hospital was not found in the sources read.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

National cladding remediation (much larger) is mitigation and not included. The total is just under $1 billion without the contents of the flats, and it depends on whether the memorial and the public inquiry count as cost of the fire.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Guardian](https://www.theguardian.com/uk-news/2023/jul/30/grenfell-tower-disaster-cost-soars) | response_cleanup | GBP 1,200,000,000 (2023) | Public spend or allocation: rehousing, site, inquiry, legal. |
| [Fire Protection Association, on the Guardian count](https://www.thefpa.co.uk/news/financial-cost-of-grenfell-tower-fire-grows-to-over-one-billion) | response_cleanup | GBP 469,000,000 (2023) | Spent or budgeted by the borough. Includes homes bought, which remain an asset. |
| [Independent, October 2018](https://www.independent.co.uk/news/uk/home-news/grenfell-tower-victims-hotels-housing-fire-kensington-chelsea-council-rbkc-a8571106.html) | other | GBP 235,000,000 (2018) | Homes bought for survivors. Deducted, because the council still owns them. |
