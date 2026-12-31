# London bombings

`london-bombings-2005` · terrorism_cbrn · started 2005-07-07 · confidence medium

Four suicide bombs on underground trains and a bus killed 52 people.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $513M | $859M | $2.12B |
| Loss to society | $388M | $650M | $1.45B |
| Loss to those harmed, lives and injuries priced | $624M | $1.14B | $2.94B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Lost tourism: output_loss | 249.4 | 416.6 | 1,348.8 | 0.5 | adjusted |
| 2 | Trains, bus and tunnels: property_damage | 85.4 | 164.9 | 280.2 | 1 | adopted |
| 3 | Medical care: health_care | 10.2 | 25.4 | 63.5 | 1 | calculated |
| 4 | Police operation: response_cleanup | 167.8 | 251.8 | 428.6 | 1 | calculated |

### 1. Lost tourism

Tourism: £231M of lost spending by foreign visitors in the second half of 2005 (GLA Economics) times 60 percent value added. Visitors from Britain are left out because they went elsewhere in the country. Low is the standard range for estimates (0.6 times). High takes the forecast for the whole country, £750M. Half to society.

| | Formula | Gives | Stored, GBP of 2005 |
|---|---|---|---|
| low | `spending_foreign * tourism_value_added * range_estimate_low` | 83,160,000 | 83,200,000 |
| central | `spending_foreign * tourism_value_added` | 138,600,000 | 139,000,000 |
| high | `spending_national * tourism_value_added` | 450,000,000 | 450,000,000 |

To 2025 US dollars: divide by 0.55 GBP for a dollar, then multiply by 1.6485 (US consumer prices).

### 2. Trains, bus and tunnels

Trains, bus and tunnels. The damage to the underground was put at $100M (Radio Free Europe, August 2005), about £55M. Low is the insured property loss, $72M in dollars of 2021 (Swiss Re). High is the standard range for estimates (1.7 times).

| | Formula | Gives | Stored, GBP of 2005 |
|---|---|---|---|
| low | `insured_damage * cpi(2021, 2005) * fx("GBP", 2005)` | 28,540,207 | 28,500,000 |
| central | `underground_damage * fx("GBP", 2005)` | 54,999,833 | 55,000,000 |
| high | `underground_damage * fx("GBP", 2005) * range_estimate_high` | 93,499,717 | 93,500,000 |

To 2025 US dollars: divide by 0.55 GBP for a dollar, then multiply by 1.6485 (US consumer prices).

### 3. Medical care

About 100 people admitted to hospital at £50,000 and 250 others treated there at £500, both assumed, plus psychological care at the cost found for Madrid in 2004, about £3.4M. Low and high are the standard range for our own assumptions (0.4 and 2.5 times).

| | Formula | Gives | Stored, GBP of 2005 |
|---|---|---|---|
| low | `(admitted * cost_admitted + (treated_hospital - admitted) * cost_visit + psychological_madrid / fx("EUR", 2004) * fx("GBP", 2004)) * range_allowance_low` | 3,392,484 | 3,390,000 |
| central | `admitted * cost_admitted + (treated_hospital - admitted) * cost_visit + psychological_madrid / fx("EUR", 2004) * fx("GBP", 2004)` | 8,481,209 | 8,480,000 |
| high | `(admitted * cost_admitted + (treated_hospital - admitted) * cost_visit + psychological_madrid / fx("EUR", 2004) * fx("GBP", 2004)) * range_allowance_high` | 21,203,023 | 21,200,000 |

To 2025 US dollars: divide by 0.55 GBP for a dollar, then multiply by 1.6485 (US consumer prices).

### 4. Police operation

Extra policing: about £2M a day (Financial Times, August 2005) for the six weeks that the operation lasted. Low takes four weeks. High is the standard range for estimates (1.7 times). Later security spending is not in it.

| | Formula | Gives | Stored, GBP of 2005 |
|---|---|---|---|
| low | `police_day * police_days_low` | 56,000,000 | 56,000,000 |
| central | `police_day * police_days` | 84,000,000 | 84,000,000 |
| high | `police_day * police_days * range_estimate_high` | 142,800,000 | 143,000,000 |

To 2025 US dollars: divide by 0.55 GBP for a dollar, then multiply by 1.6485 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `spending_foreign` | 231,000,000 | GBP of 2005 | [GLA Economics, autumn 2005](https://www.london.gov.uk/media/59671/download) “£231 million is due to a reduction in international visitor numbers” A forecast for the second half of 2005. |
| `spending_all` | 536,000,000 | GBP of 2005 | [GLA Economics, autumn 2005](https://www.london.gov.uk/media/59671/download) “a total loss to the London economy of £536 million is reached” Foreign and British visitors. |
| `spending_national` | 750,000,000 | GBP of 2005 | [Oxford Economic Forecasting, cited by GLA Economics](https://www.london.gov.uk/media/59671/download) “forecast a total loss to the UK tourism industry of £750 million” Whole United Kingdom. |
| `underground_damage` | 100,000,000 | USD of 2005 | [Radio Free Europe, August 2005](https://www.rferl.org/a/1060765.html) “The material damage to the London subway system itself is estimated at $100 million” |
| `insured_damage` | 72,000,000 | USD of 2021 | [Swiss Re, as listed by the Insurance Information Institute](https://www-legacy.iii.org/table-archive/21423) “July 7, 2005 \| U.K. \| London” Insured property loss. |
| `admitted` | 100 | people | [Wikipedia, 7 July 2005 London bombings](https://en.wikipedia.org/wiki/7_July_2005_London_bombings) “about 100 were hospitalised for at least one night” |
| `treated_hospital` | 350 | people | [London police, press conference of 8 July 2005, in Wikipedia](https://en.wikipedia.org/wiki/Timeline_of_the_2005_London_bombings) “350 of whom have been treated at hospital” With those admitted. Another 350 were treated on the spot. |
| `cost_admitted` | 50,000 | GBP of 2005 a person | **Our judgement.** Assumed. Many had lost limbs or had burns, with long stays, several operations and later care. |
| `cost_visit` | 500 | GBP of 2005 a person | **Our judgement.** Assumed: one emergency visit. |
| `psychological_madrid` | 4,940,000 | EUR of 2004 | [Buesa and co-authors, on the Madrid bombings](https://eprints.ucm.es/7940/1/54.pdf) Psychological care after a similar attack 16 months earlier. Used for London, where no figure was found. |
| `police_day` | 2,000,000 | GBP of 2005 a day | [Financial Times, August 2005](https://www.ft.com/content/a9c7563c-044e-11da-a775-00000e2511c8) Extra cost of the police operation, about £2 million a day. |
| `police_days` | 42 | days | [Draca, Machin and Witt, Crime Displacement and Police Interventions](https://www.nber.org/system/files/chapters/c11849/c11849.pdf) “The intervention lasted six weeks” Large police presence in five central boroughs. |
| `police_days_low` | 28 | days | **Our judgement.** Low case: the four weeks that had passed when the daily cost was published. |

Standard values from `data/cost_model.toml`: `range_allowance_high` = 2.5, `range_allowance_low` = 0.4, `range_estimate_high` = 1.7, `range_estimate_low` = 0.6, `tourism_value_added` = 0.6.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Lost tourism | Visitors from Britain are left out. | They mostly spent the money elsewhere in the country. | Count them too: £305M more spending, £536M in all. | +$549M |
| Lost tourism | A forecast made in autumn 2005 is used. | It was never updated with actual figures in what was read. | Actual visitor spending. | not worked out |
| Medical care | About 100 people were admitted, not the 700 or more injured. | Most were treated on the spot or sent home the same day. |  |  |
| Police operation | The whole daily cost for six weeks counts. | The daily figure is for extra officers and overtime. | Only the first four weeks. | −$83.9M |

## Lives and injuries

Deaths: 52 / 52 / 52 (low / central / high). Swiss Re table; excludes the four bombers.

Serious injuries: 20 / 55 / not known (low / central / high). 20 critically injured; 55 sent to hospital first by ambulance crews (Aylwin 2006). The number admitted from 775 casualties was not found.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [GLA Economics](https://www.london.gov.uk/media/59671/download) | business_interruption | GBP 536,000,000 (2005) | Forecast of lost visitor spending in the second half of 2005. £305M is British visitors, who would mostly have spent the money elsewhere in the UK. Never updated with actual figures in what we read. |
| [Oxford Economic Forecasting, cited by GLA Economics](https://www.london.gov.uk/media/59671/download) | business_interruption | GBP 750,000,000 (2005) | UK tourism loss, forecast. |
| [Swiss Re, via Insurance Information Institute table](https://www-legacy.iii.org/table-archive/21423) | insured | USD 72,000,000 (2021) | Insured property loss, 2021 dollars. |
