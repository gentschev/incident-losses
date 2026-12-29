# Easter Sunday bombings, Sri Lanka

`sri-lanka-easter-bombings-2019` · terrorism_cbrn · started 2019-04-21 · confidence medium

Suicide bombers struck churches and hotels despite prior warnings from foreign intelligence.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $357M | $598M | $1.17B |
| Loss to society | $181M | $306M | $599M |
| Loss to those harmed, lives and injuries priced | $911M | $2.15B | $5.87B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Lost tourism: output_loss | 351.3 | 585.6 | 1,133.3 | 0.5 | adjusted |
| 2 | Hotels and churches: property_damage | 4.4 | 11.1 | 27.7 | 1 | calculated |
| 3 | Hospital care: health_care | 0.7 | 1.8 | 4.6 | 1 | calculated |

### 1. Lost tourism

Tourism earnings fell by $776M from 2018 to 2019 (Central Bank of Sri Lanka); times 60 percent value added. Low is the standard range for estimates (0.6 times). High takes the loss of $1.5B that the government expected during 2019. Half to society: many tourists went to other countries.

| | Formula | Gives | Stored, USD of 2019 |
|---|---|---|---|
| low | `(earnings_2019 / (1 - fall) - earnings_2019) * tourism_value_added * range_estimate_low` | 279,268,578 | 279,000,000 |
| central | `(earnings_2019 / (1 - fall) - earnings_2019) * tourism_value_added` | 465,447,631 | 465,000,000 |
| high | `forecast_2019 * tourism_value_added` | 900,000,000 | 900,000,000 |

To 2025 US dollars: multiply by 1.2593 (US consumer prices).

### 2. Hotels and churches

Three hotels and three churches. Insurers expected less than $5.8M of losses, mostly at the hotels (Best's Review). Plus an allowance of $3M for the churches. Low and high are the standard range for our own assumptions (0.4 and 2.5 times).

| | Formula | Gives | Stored, USD of 2019 |
|---|---|---|---|
| low | `(hotels_insured + churches) * range_allowance_low` | 3,520,000 | 3,520,000 |
| central | `hotels_insured + churches` | 8,800,000 | 8,800,000 |
| high | `(hotels_insured + churches) * range_allowance_high` | 22,000,000 | 22,000,000 |

To 2025 US dollars: multiply by 1.2593 (US consumer prices).

### 3. Hospital care

About 485 people admitted to hospital at $3,000 each. The unit cost is assumed. Low and high are the standard range for our own assumptions (0.4 and 2.5 times).

| | Formula | Gives | Stored, USD of 2019 |
|---|---|---|---|
| low | `(admitted * cost_admitted) * range_allowance_low` | 582,000 | 582,000 |
| central | `admitted * cost_admitted` | 1,455,000 | 1,460,000 |
| high | `(admitted * cost_admitted) * range_allowance_high` | 3,637,500 | 3,640,000 |

To 2025 US dollars: multiply by 1.2593 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `earnings_2019` | 3,607,000,000 | USD | [Central Bank of Sri Lanka, annual report 2019](https://www.cbsl.gov.lk/sites/default/files/cbslweb_documents/publications/annual_report/2019/en/13_Box_09.pdf) “led earnings from tourism to decline by 17.7 per cent to US dollars 3,607 million in 2019” |
| `fall` | 0.177 | share of 2018 earnings | [Central Bank of Sri Lanka, annual report 2019](https://www.cbsl.gov.lk/sites/default/files/cbslweb_documents/publications/annual_report/2019/en/13_Box_09.pdf) |
| `spending_model` | 817,000,000 | USD | [D. Mendis, tourism shocks study](https://research.dulajmendis.com/tourism/shocks/2019-easter-attacks/) “Earnings lost USD 817 million” May to December 2019 against normal months. |
| `forecast_2019` | 1,500,000,000 | USD | [Government of Sri Lanka, via AFP and Arab News](https://www.arabnews.com/business/sri-lanka-economy-slowly-recovering-from-easter-attacks-1577901) “Sri Lanka estimates their loss at around $1.5 bn in tourism” Made during 2019. |
| `hotels_insured` | 5,800,000 | USD | [Hospitality Lawyer, citing Best's Review](https://hospitalitylawyer.com/recent-trends-in-hotel-violence-insurance-and-legal-liabilities?noamp=mobile) “anticipated to be less than 1 billion Sri Lankan rupees (US $5.8 million)” All insured losses, mostly three hotels. |
| `churches` | 3,000,000 | USD of 2019 | **Our judgement.** Allowance. Three churches at about a million dollars each for repair. |
| `admitted` | 485 | people | **Our judgement.** People taken to hospital, as in the injury count of the record. |
| `cost_admitted` | 3,000 | USD of 2019 a person | **Our judgement.** Assumed: surgery and one or two weeks in a public hospital, at the cost level of Sri Lanka. |

Standard values from `data/cost_model.toml`: `range_allowance_high` = 2.5, `range_allowance_low` = 0.4, `range_estimate_low` = 0.6, `tourism_value_added` = 0.6.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Lost tourism | The fall from 2018 to 2019 is the loss. Growth that would have happened is not counted. | The size of the growth that would have happened is not known. | Against normal months of the season. | +$31.7M |
| Lost tourism | Half is a loss to society. | Many tourists went to other countries. |  |  |
| Lost tourism | Trade lost under the curfew is not counted. | No amount was found. | Add an amount, if one is found. | not worked out |

## Lives and injuries

Deaths: 250 / 269 / 279 (low / central / high). More than 250 (central bank); 269 in later news reports.

Serious injuries: 201 / 479 / 500 (low / central / high). 485 people admitted to six hospitals, less 6 who died there (Ministry of Health, 26 April 2019). Low: live admissions at the main hospital alone.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The government's early figure was about twice the realised loss.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Government estimate, via AFP and Arab News](https://www.arabnews.com/business/sri-lanka-economy-slowly-recovering-from-easter-attacks-1577901) | business_interruption | USD 1,500,000,000 (2019) | Loss of tourism income expected during 2019. Realised loss was about half. |
| [Central Bank of Sri Lanka](https://www.cbsl.gov.lk/sites/default/files/cbslweb_documents/publications/annual_report/2019/en/13_Box_09.pdf) | business_interruption | USD 776,000,000 (2019) | Dollar amount worked out by us from the source. Our arithmetic: a 17.7% fall to $3,607M is $776M less than 2018. Gross revenue. Growth that would have happened is not counted. |
