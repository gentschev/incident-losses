# Madrid train bombings

`madrid-train-bombings-2004` · terrorism_cbrn · started 2004-03-11 · confidence medium

Ten bombs on commuter trains killed 191 people three days before a national election.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $108M | $205M | $363M |
| Loss to society | $108M | $205M | $363M |
| Loss to those harmed, lives and injuries priced | $536M | $1.28B | $3.74B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Hospital and psychological care: health_care | 12.8 | 21.4 | 36.5 | 1 | adopted |
| 2 | Trains, track and homes: property_damage | 11.2 | 43.0 | 73.1 | 1 | adjusted |
| 3 | Rescue of victims: response_cleanup | 4.6 | 5.0 | 8.6 | 1 | adopted |
| 4 | Lost wages and the stoppage of 12 March: output_loss | 76.1 | 126.8 | 216.3 | 1 | adopted |
| 5 | Lawyers and administration: legal_admin | 2.8 | 8.5 | 28.4 | 1 | calculated |
| 6 | State payments to victims: death_injury_compensation (beside the loss, not added) | 284.1 | 284.1 | 284.1 | 0 | adopted |

### 1. Hospital and psychological care

Hospital care 5.2M euros and psychological care 4.9M euros (Buesa). Low and high are the standard range for estimates (0.6 and 1.7 times).

| | Formula | Gives | Stored, EUR of 2004 |
|---|---|---|---|
| low | `(hospital + psychological) * range_estimate_low` | 6,060,000 | 6,060,000 |
| central | `hospital + psychological` | 10,100,000 | 10,100,000 |
| high | `(hospital + psychological) * range_estimate_high` | 17,170,000 | 17,200,000 |

To 2025 US dollars: divide by 0.8039 EUR for a dollar, then multiply by 1.7045 (US consumer prices).

### 2. Trains, track and homes

Infrastructure and housing 5.3M euros (Buesa), which is the low value. The paper's table does not appear to include the four trains, which we put at about 15M euros. High is the standard range for estimates (1.7 times).

| | Formula | Gives | Stored, EUR of 2004 |
|---|---|---|---|
| low | `infrastructure` | 5,270,000 | 5,270,000 |
| central | `infrastructure + trains` | 20,270,000 | 20,300,000 |
| high | `(infrastructure + trains) * range_estimate_high` | 34,459,000 | 34,500,000 |

To 2025 US dollars: divide by 0.8039 EUR for a dollar, then multiply by 1.7045 (US consumer prices).

### 3. Rescue of victims

Rescue 2.2M euros and use of the exhibition centre 0.2M euros (Buesa). Low is the rescue alone. High is the standard range for estimates (1.7 times).

| | Formula | Gives | Stored, EUR of 2004 |
|---|---|---|---|
| low | `rescue` | 2,180,000 | 2,180,000 |
| central | `rescue + exhibition_centre` | 2,380,000 | 2,380,000 |
| high | `(rescue + exhibition_centre) * range_estimate_high` | 4,046,000 | 4,050,000 |

To 2025 US dollars: divide by 0.8039 EUR for a dollar, then multiply by 1.7045 (US consumer prices).

### 4. Lost wages and the stoppage of 12 March

Lost wages 2.4M euros and the 12 March stoppage 57.4M euros (Buesa). Lost tourism is not in it. Low and high are the standard range for estimates (0.6 and 1.7 times).

| | Formula | Gives | Stored, EUR of 2004 |
|---|---|---|---|
| low | `(wages + stoppage) * range_estimate_low` | 35,868,000 | 35,900,000 |
| central | `wages + stoppage` | 59,780,000 | 59,800,000 |
| high | `(wages + stoppage) * range_estimate_high` | 101,626,000 | 102,000,000 |

To 2025 US dollars: divide by 0.8039 EUR for a dollar, then multiply by 1.7045 (US consumer prices).

### 5. Lawyers and administration

3 percent (1 to 10) of 134M euros of compensation.

| | Formula | Gives | Stored, EUR of 2004 |
|---|---|---|---|
| low | `compensation * legal_other_low` | 1,341,200 | 1,340,000 |
| central | `compensation * legal_other_central` | 4,023,600 | 4,020,000 |
| high | `compensation * legal_other_high` | 13,412,000 | 13,400,000 |

To 2025 US dollars: divide by 0.8039 EUR for a dollar, then multiply by 1.7045 (US consumer prices).

### 6. State payments to victims

State compensation for deaths and injuries (Buesa).

| | Formula | Gives | Stored, EUR of 2004 |
|---|---|---|---|
| low | `compensation` | 134,120,000 | 134,000,000 |
| central | `compensation` | 134,120,000 | 134,000,000 |
| high | `compensation` | 134,120,000 | 134,000,000 |

To 2025 US dollars: divide by 0.8039 EUR for a dollar, then multiply by 1.7045 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `hospital` | 5,160,000 | EUR of 2004 | [Buesa and co-authors, Complutense University](https://eprints.ucm.es/7940/1/54.pdf) Health care. |
| `psychological` | 4,940,000 | EUR of 2004 | [Buesa and co-authors, Complutense University](https://eprints.ucm.es/7940/1/54.pdf) Psychological care. |
| `infrastructure` | 5,270,000 | EUR of 2004 | [Buesa and co-authors, Complutense University](https://eprints.ucm.es/7940/1/54.pdf) Infrastructure and housing. |
| `rescue` | 2,180,000 | EUR of 2004 | [Buesa and co-authors, Complutense University](https://eprints.ucm.es/7940/1/54.pdf) Rescue. |
| `exhibition_centre` | 200,000 | EUR of 2004 | [Buesa and co-authors, Complutense University](https://eprints.ucm.es/7940/1/54.pdf) Use of the exhibition centre. |
| `wages` | 2,380,000 | EUR of 2004 | [Buesa and co-authors, Complutense University](https://eprints.ucm.es/7940/1/54.pdf) Lost wages of the injured. |
| `stoppage` | 57,400,000 | EUR of 2004 | [Buesa and co-authors, Complutense University](https://eprints.ucm.es/7940/1/54.pdf) Output lost in the strike and march of 12 March. |
| `compensation` | 134,120,000 | EUR of 2004 | [Buesa and co-authors, Complutense University](https://eprints.ucm.es/7940/1/54.pdf) “The total amount obtained turns out to be more than 211.58 million euros.” 63 percent of the total of 211.58 million euros. |
| `trains` | 15,000,000 | EUR of 2004 | **Our judgement.** Allowance. Four commuter trains, partly destroyed. The table of the paper does not appear to include them. About 4M euros a train. |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01, `range_estimate_high` = 1.7, `range_estimate_low` = 0.6.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Lost wages and the stoppage of 12 March | The protest strike and march count as loss caused by the attack. | The study counts them. | Leave them out as a reaction. | −$122M |
| Trains, track and homes | 15M euros are added for four trains. | The table of the paper does not appear to include them. | The figure of the paper alone. | −$31.8M |

## Lives and injuries

Deaths: 191 / 191 / 193 (low / central / high). Buesa and co-authors.

Serious injuries: 183 / 275 / 430 (low / central / high). 43 critical and 140 serious cases as low. Central: at the largest hospital 89 of 312 wounded were admitted for more than a day; the same share of 966 taken to public hospitals. High: the same share of about 1,430 treated.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Small economic footprint for a large death toll: 0.16% of regional output.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Buesa and co-authors, Complutense University](https://eprints.ucm.es/7940/1/54.pdf) | total_economic | EUR 211,600,000 (2004) | 63% (134M euros) is compensation for deaths and injuries, which stands in for the value of life: about 0.7M euros per death if all of it were for deaths. A further 57M euros is output lost in the protest strike and march on 12 March. Non-compensation remainder 77M euros. |
