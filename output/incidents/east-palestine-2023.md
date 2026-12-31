# East Palestine derailment

`east-palestine-2023` · transport · started 2023-02-03 · confidence high

Derailment and controlled burn of vinyl chloride.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $1.33B | $1.56B | $2.24B |
| Loss to society | $1.32B | $1.55B | $2.22B |
| Loss to those harmed, lives and injuries priced | $1.33B | $1.56B | $2.24B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Environmental clean-up: response_cleanup | 1,026.0 | 1,026.0 | 1,282.5 | 1 | adopted |
| 2 | Aid to evacuated families: relocation | 22.6 | 22.6 | 28.3 | 1 | adopted |
| 3 | Lost use and value of homes: property_damage | 53.0 | 132.0 | 265.0 | 1 | assumed |
| 4 | Lost business in the town: business_interruption | 25.0 | 25.0 | 31.2 | 0.5 | adopted |
| 5 | Community health programme: health_care | 25.7 | 25.7 | 32.0 | 1 | adopted |
| 6 | Lawyers and administration: legal_admin | 180.0 | 330.0 | 600.0 | 1 | calculated |
| 7 | Payments for injury and distress: death_injury_compensation (beside the loss, not added) | 120.0 | 262.0 | 394.0 | 0 | adjusted |

### 1. Environmental clean-up

Norfolk Southern's charges for environmental work to the end of 2025. Low is this sum. High is the standard range for booked costs (1.25 times), since the work goes on.

| | Formula | Gives | Stored, USD of 2025 |
|---|---|---|---|
| low | `environmental_charges` | 1,026,000,000 | 1,026,000,000 |
| central | `environmental_charges` | 1,026,000,000 | 1,026,000,000 |
| high | `environmental_charges * range_reported_high` | 1,282,500,000 | 1,282,500,000 |

To 2025 US dollars: multiply by 1.0000 (US consumer prices).

### 2. Aid to evacuated families

Direct aid to evacuated families paid by the railway (consent decree). Low is this sum. High is the standard range for booked costs (1.25 times); the text says more than $21.4M.

| | Formula | Gives | Stored, USD of 2023 |
|---|---|---|---|
| low | `direct_aid` | 21,400,000 | 21,400,000 |
| central | `direct_aid` | 21,400,000 | 21,400,000 |
| high | `direct_aid * range_reported_high` | 26,750,000 | 26,800,000 |

To 2025 US dollars: multiply by 1.0566 (US consumer prices).

### 3. Lost use and value of homes

Lost use and value of homes: half of the $265M for households in the $600M class settlement. The plan gives equal shares by distance and does not separate property from distress, so the half is ours. Low is the standard range for our own assumptions (0.4 times). High is the whole $265M.

| | Formula | Gives | Stored, USD of 2025 |
|---|---|---|---|
| low | `households * property_share * range_allowance_low` | 53,000,000 | 53,000,000 |
| central | `households * property_share` | 132,500,000 | 132,000,000 |
| high | `households` | 265,000,000 | 265,000,000 |

To 2025 US dollars: multiply by 1.0000 (US consumer prices).

### 4. Lost business in the town

Net business losses paid from the class settlement (plan of distribution). Low is this sum. High is the standard range for booked costs (1.25 times).

| | Formula | Gives | Stored, USD of 2025 |
|---|---|---|---|
| low | `business_payments` | 25,000,000 | 25,000,000 |
| central | `business_payments` | 25,000,000 | 25,000,000 |
| high | `business_payments * range_reported_high` | 31,250,000 | 31,200,000 |

To 2025 US dollars: multiply by 1.0000 (US consumer prices).

### 5. Community health programme

Twenty-year community health programme in the federal settlement of May 2024. Low is this sum. High is the standard range for booked costs (1.25 times).

| | Formula | Gives | Stored, USD of 2024 |
|---|---|---|---|
| low | `health_programme` | 25,000,000 | 25,000,000 |
| central | `health_programme` | 25,000,000 | 25,000,000 |
| high | `health_programme * range_reported_high` | 31,250,000 | 31,200,000 |

To 2025 US dollars: multiply by 1.0263 (US consumer prices).

### 6. Lawyers and administration

Residents' lawyers and administration $180M (plan of distribution), plus the railway's own lawyers at a quarter of the $600M paid. The railway does not itemise them; about $420M of its charges are unexplained, which sets the high value.

| | Formula | Gives | Stored, USD of 2025 |
|---|---|---|---|
| low | `class_fees + class_expenses` | 180,000,000 | 180,000,000 |
| central | `class_fees + class_expenses + class_settlement * legal_injury_central` | 330,000,000 | 330,000,000 |
| high | `class_fees + class_expenses + other_charges - class_settlement - penalty - community_support - health_programme` | 599,000,000 | 600,000,000 |

To 2025 US dollars: multiply by 1.0000 (US consumer prices).

### 7. Payments for injury and distress

$129M for injury or exposure plus the other half of the household payments, from the class settlement. Low is the $120M for injury in the first plan. High adds all household payments.

| | Formula | Gives | Stored, USD of 2025 |
|---|---|---|---|
| low | `injury_plan` | 120,000,000 | 120,000,000 |
| central | `injury_payments + households * (1 - property_share)` | 261,500,000 | 262,000,000 |
| high | `injury_payments + households` | 394,000,000 | 394,000,000 |

To 2025 US dollars: multiply by 1.0000 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `environmental_charges` | 1,026,000,000 | USD | [WFMJ, on the company results for 2025](https://www.wfmj.com/news/local-news/norfolk-southern-bill-for-east-palestine-derailment-reaches-2-2b/article_75171f42-98bd-5d03-92e9-507457eca572.html) “Norfolk Southern bill for East Palestine derailment reaches $2.2B” $1.026B for environmental work to the end of 2025. |
| `other_charges` | 1,166,000,000 | USD | [WFMJ, on the company results for 2025](https://www.wfmj.com/news/local-news/norfolk-southern-bill-for-east-palestine-derailment-reaches-2-2b/article_75171f42-98bd-5d03-92e9-507457eca572.html) $1.166B for legal and community matters to the end of 2025. |
| `direct_aid` | 21,400,000 | USD | [United States v. Norfolk Southern, consent decree](https://storage.courtlistener.com/recap/gov.uscourts.ohnd.295702/gov.uscourts.ohnd.295702.138.1.pdf) “more than $21.4 million in direct financial assistance to affected families” |
| `households` | 265,000,000 | USD | [Class settlement, plan of distribution](https://www.eastpalestinetrainsettlement.com/Content/Documents/East%20Palestine%20--%20%20Plan%20of%20Distribution.pdf) “$265mm \| $25mm \| $120mm \| $10mm \| $162mm \| $18mm \| $600mm” Direct payments to households. |
| `property_share` | 0.5 | share of household payments | **Our judgement.** The plan gives equal shares by distance and does not separate property from distress. The half is ours. |
| `business_payments` | 25,000,000 | USD | [Class settlement, plan of distribution](https://www.eastpalestinetrainsettlement.com/Content/Documents/East%20Palestine%20--%20%20Plan%20of%20Distribution.pdf) “$265mm \| $25mm \| $120mm \| $10mm \| $162mm \| $18mm \| $600mm” |
| `health_programme` | 25,000,000 | USD | [US EPA, news release of May 2024](https://www.epa.gov/newsreleases/united-states-reaches-over-310-million-settlement-norfolk-southern-address-harms) “Pay $25 million for a 20-year community health program” |
| `class_fees` | 162,000,000 | USD | [Class settlement, plan of distribution](https://www.eastpalestinetrainsettlement.com/Content/Documents/East%20Palestine%20--%20%20Plan%20of%20Distribution.pdf) “$265mm \| $25mm \| $120mm \| $10mm \| $162mm \| $18mm \| $600mm” Fees of the residents' lawyers. |
| `class_expenses` | 18,000,000 | USD | [Class settlement, plan of distribution](https://www.eastpalestinetrainsettlement.com/Content/Documents/East%20Palestine%20--%20%20Plan%20of%20Distribution.pdf) “$265mm \| $25mm \| $120mm \| $10mm \| $162mm \| $18mm \| $600mm” Expenses and administration. |
| `class_settlement` | 600,000,000 | USD | [Norfolk Southern, Form 10-K 2025](https://www.sec.gov/Archives/edgar/data/702165/000162828026006268/R28.htm) “to resolve the Ohio Class Action for $600 million” |
| `penalty` | 15,000,000 | USD | [US EPA, news release of May 2024](https://www.epa.gov/newsreleases/united-states-reaches-over-310-million-settlement-norfolk-southern-address-harms) “Pay a $15 million civil penalty” |
| `community_support` | 107,000,000 | USD | [United States v. Norfolk Southern, consent decree](https://storage.courtlistener.com/recap/gov.uscourts.ohnd.295702/gov.uscourts.ohnd.295702.138.1.pdf) “they have committed more than $107 million in community support to date” |
| `injury_plan` | 120,000,000 | USD | [Class settlement, plan of distribution](https://www.eastpalestinetrainsettlement.com/Content/Documents/East%20Palestine%20--%20%20Plan%20of%20Distribution.pdf) “$265mm \| $25mm \| $120mm \| $10mm \| $162mm \| $18mm \| $600mm” Injury and exposure. |
| `injury_payments` | 129,000,000 | USD | [Class settlement, distribution of the net fund (court file)](https://storage.courtlistener.com/recap/gov.uscourts.ohnd.294603/gov.uscourts.ohnd.294603.1025.6.pdf) “Estimated Personal Injury payments $129,000,000.00” |

Standard values from `data/cost_model.toml`: `legal_injury_central` = 0.25, `range_allowance_low` = 0.4, `range_reported_high` = 1.25.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Lost use and value of homes | Half of the household payments is for homes, half for distress. | The plan gives equal shares by distance and does not separate the two. | All of it for homes. *Disputed:* A reviewer would separate clean-up, homes, lawyers and injury. The rows now do that. | +$132M |
| Lawyers and administration | The railway's own lawyers are put at a quarter of the $600M it paid. | The railway does not itemise them. | The charges of the railway that no document explains, about $419M. | +$269M |
| Aid to evacuated families | Of $107M of community support only the $21.4M paid to families counts. | No reason on record. | All of it. | +$90.4M |
| the whole record | What insurers paid to the railway, about $1.1B, does not reduce the loss. | The loss moves to the insurers. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). no immediate deaths

Serious injuries: not known (low / central / high). not sourced

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [WFMJ (company results)](https://www.wfmj.com/news/local-news/norfolk-southern-bill-for-east-palestine-derailment-reaches-2-2b/article_75171f42-98bd-5d03-92e9-507457eca572.html) | total_economic | USD 2,200,000,000 (2025) | Cumulative charges: $1.026B environmental, $1.166B legal and community. |
| [Norfolk Southern 10-K 2025](https://www.sec.gov/Archives/edgar/data/702165/000162828026006268/R28.htm) | settlement_compensation | USD 600,000,000 (2025) | Class settlement; about $1.1B recovered from insurers. |
| [Class settlement, plan of distribution](https://www.eastpalestinetrainsettlement.com/Content/Documents/East%20Palestine%20--%20%20Plan%20of%20Distribution.pdf) | settlement_compensation | USD 265,000,000 (2024) | Household payments within the $600M; others: business $25M, injury or exposure $120M, fees and expenses $180M. |
