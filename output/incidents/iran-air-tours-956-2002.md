# Iran Air Tours Flight 956

`iran-air-tours-956-2002` · transport · started 2002-02-12 · confidence low

A Tupolev Tu-154M hit a mountain while approaching in bad weather.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $10.8M | $17.8M | $33.7M |
| Loss to society | $10.8M | $17.8M | $33.7M |
| Loss to those harmed, lives and injuries priced | $259M | $618M | $1.72B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Aircraft at market value: property_damage | 4.5 | 7.2 | 12.5 | 1 | adjusted |
| 2 | Rescue, investigation and site clearance: response_cleanup | 6.3 | 10.5 | 20.4 | 1 | calculated |
| 3 | Payments to families, shown beside: death_injury_compensation (beside the loss, not added) | 4.9 | 6.2 | 7.7 | 0 | calculated |
| 4 | Lawyers and administration: legal_admin | 0.0 | 0.2 | 0.8 | 1 | calculated |

### 1. Aircraft at market value

Insured property loss of $4M (Swiss Re). It agrees with market prices of $3M to $7M for used aircraft of this type. Low is the $2.5M insurers paid for a similar Russian aircraft in 2007. The central figure is market value, which the insured loss confirms.

| | Formula | Gives | Stored, USD of 2002 |
|---|---|---|---|
| low | `similar_insurance` | 2,500,000 | 2,500,000 |
| central | `insured_loss` | 4,000,000 | 4,000,000 |
| high | `market_high` | 7,000,000 | 7,000,000 |

To 2025 US dollars: multiply by 1.7898 (US consumer prices).

### 2. Rescue, investigation and site clearance

Judgement: 8bn rial, $1.2M, was paid to rescuers (Tehran Times). Added: accident investigation at the FAA average for a major accident ($3.3M in 2002 prices, from $5,616,743 in 2023 dollars) and site clearance of a narrow-body, $0.97M to $1.79M, of which central takes the middle (Cavka and Cokorilo 2012). High uses the older FAA figure, $8.5M, and the top of the clearance range. Low is the standard range for an estimate; local costs were probably lower than these averages.

| | Formula | Gives | Stored, USD of 2002 |
|---|---|---|---|
| low | `response_sum * range_estimate_low` | 3,512,389 | 3,510,000 |
| central | `response_sum` | 5,853,982 | 5,850,000 |
| high | `rescuers_rial / rial_per_usd + faa_older + clearance_high` | 11,448,245 | 11,400,000 |

To 2025 US dollars: multiply by 1.7898 (US consumer prices).

### 3. Payments to families, shown beside

200M rial, about $29,000, for each of 119 people, as announced by the state insurer. Low and high are the standard range for booked costs.

| | Formula | Gives | Stored, USD of 2002 |
|---|---|---|---|
| low | `payments_sum * range_reported_low` | 2,756,624 | 2,760,000 |
| central | `payments_sum` | 3,445,780 | 3,450,000 |
| high | `payments_sum * range_reported_high` | 4,307,225 | 4,310,000 |

To 2025 US dollars: multiply by 1.7898 (US consumer prices).

### 4. Lawyers and administration

Lawyers and administration: 3 percent (1 to 10) of the payments to victims, the rate for settlements outside US injury suits.

| | Formula | Gives | Stored, USD of 2002 |
|---|---|---|---|
| low | `legal_other_low * payments_sum * range_reported_low` | 27,566 | 27,600 |
| central | `legal_other_central * payments_sum` | 103,373 | 103,500 |
| high | `legal_other_high * payments_sum * range_reported_high` | 430,722 | 431,000 |

To 2025 US dollars: multiply by 1.7898 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `insured_loss` | 4,000,000 | USD | [Swiss Re sigma 2/2003](http://reliefweb.int/sites/reliefweb.int/files/resources/365140A8A2E57BCCC1256CF3002EA021-swissre-annual-2002.pdf) “USD 4m insured damage” |
| `similar_insurance` | 2,500,000 | USD | What insurers paid for a similar Russian aircraft in 2007, as in the basis (no link kept) No link recorded. |
| `market_high` | 7,000,000 | USD | [Pulkovo airline deputy director, Tu-154M prices](https://lenpravda.ru/reporter/237650.html) “Рыночная стоимость ТУ-154М колеблется от 3 до 7 млн. долларов” |
| `rescuers_rial` | 8,000,000,000 | IRR | [Iran Insurance Company, in Tehran Times](https://www.tehrantimes.com/news/78296/Family-of-Air-Crash-Victims-to-Be-Paid-Rls-200m) “will also receive Rls.8 billion” |
| `rial_per_usd` | 6,907 | IRR a USD | [World Bank, average official rate 2002](https://data.worldbank.org/indicator/PA.NUS.FCRF) From the record note. |
| `faa_major_2023` | 5,616,743 | USD 2023 | [FAA, economic values for benefit-cost analysis, section 8, accident investigation costs](https://www.faa.gov/regulations_policies/policy_guidance/benefit_cost/econ-value-section-8-accident-investigation-costs.pdf) “Major $23,8021 $1,339,801 $4,019,404 $233,735 $5,616,743” |
| `clearance_low` | 970,000 | USD | [Cavka and Cokorilo, 2012](http://ijtte.com/study/88/download/COST___BENEFIT_ASSESSMENT_OF_AIRCRAFT_SAFETY.html) “Narrow body: 0.97 - 1.79 M$” |
| `payment_rial` | 200,000,000 | IRR a person | [Iran Insurance Company, in Tehran Times](https://www.tehrantimes.com/news/78296/Family-of-Air-Crash-Victims-to-Be-Paid-Rls-200m) “will be paid Rls.200 million in compensation” |
| `victims` | 119 | people | [Basis of the row, on the Tehran Times payment list](https://www.tehrantimes.com/news/78296/Family-of-Air-Crash-Victims-to-Be-Paid-Rls-200m) |
| `clearance_high` | 1,790,000 | USD | [Cavka and Cokorilo, 2012](http://ijtte.com/study/88/download/COST___BENEFIT_ASSESSMENT_OF_AIRCRAFT_SAFETY.html) “Narrow body: 0.97 - 1.79 M$” |
| `faa_older` | 8,500,000 | USD | FAA, older figure for a major accident, as in the record (no link kept) No link recorded. |
| `response_sum` | 5,853,982 | USD | `rescuers_rial / rial_per_usd + faa_major_2023 * cpi(2023, 2002) + mean(clearance_low, clearance_high)`  |
| `payments_sum` | 3,445,780 | USD | `payment_rial * victims / rial_per_usd`  |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01, `range_estimate_low` = 0.6, `range_reported_high` = 1.25, `range_reported_low` = 0.8.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Rescue, investigation and site clearance | US averages stand for the investigation, and a published range for the site clearance. | No Iranian figure was found. Local costs were probably lower. |  |  |

## Lives and injuries

Deaths: 119 / 119 / 119 (low / central / high). All aboard: 107 passengers and 12 crew. EM-DAT and first reports say 117.

Serious injuries: 0 / 0 / 0 (low / central / high). No survivors.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Drawn at position 8 of 46 passenger airliner crashes with 100 or more deaths since 2000 in EM-DAT. Rial amounts are converted at the 2002 average official rate of 6,907 to the dollar (World Bank).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Swiss Re sigma 2/2003](http://reliefweb.int/sites/reliefweb.int/files/resources/365140A8A2E57BCCC1256CF3002EA021-swissre-annual-2002.pdf) | insured | USD 4,000,000 (2002) | Property only; liability is excluded by definition. |
| [Iran Insurance Company, Tehran Times: families](https://www.tehrantimes.com/news/78296/Family-of-Air-Crash-Victims-to-Be-Paid-Rls-200m) | settlement_compensation | USD 3,450,000 (2002) | Our conversion: 200M rial, about $29,000, for each of 119 people. |
| [Iran Insurance Company, Tehran Times: rescuers](https://www.tehrantimes.com/news/78296/Family-of-Air-Crash-Victims-to-Be-Paid-Rls-200m) | response_cleanup | USD 1,160,000 (2002) | Our conversion of 8bn rial paid to those who took part in the rescue. |
| [Pulkovo airline deputy director, Tu-154M prices](https://lenpravda.ru/reporter/237650.html) | direct_damage | USD 3,000,000 to 7,000,000 (2002) | Market price range for this type, not this aircraft. |
