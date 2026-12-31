# Flint water crisis

`flint-water-crisis-2014` · environmental · started 2014-04 · confidence low

A switch of water source to save money corroded lead pipes and exposed about 8,000 children to lead. An outbreak of Legionnaires' disease killed at least 12 people.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $820M | $1.36B | $2.51B |
| Loss to society | $820M | $1.36B | $2.51B |
| Loss to those harmed, lives and injuries priced | $845M | $1.42B | $4.14B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | State spending on the emergency: response_cleanup | 411.6 | 574.4 | 718.0 | 1 | adopted |
| 2 | Lower lifetime earnings of exposed children: output_loss | 317.9 | 529.8 | 900.7 | 1 | adopted |
| 3 | Damaged pipes, appliances and business losses: property_damage | 14.6 | 18.2 | 641.6 | 1 | adjusted |
| 4 | Lawyers and court: legal_admin | 76.0 | 241.2 | 251.9 | 1 | adopted |
| 5 | Settlement with residents: death_injury_compensation (beside the loss, not added) | 743.8 | 743.8 | 761.6 | 0 | adjusted |

### 1. State spending on the emergency

State of Michigan spending on the emergency: $448M to date (state budget office), with new lead pipes, water, testing, food and care. Low is the audited total to March 2021. High is all money voted by 2018, including health insurance for residents. New pipes replaced very old ones; nothing was deducted for that.

| | Formula | Gives | Stored, USD of 2018 |
|---|---|---|---|
| low | `spent_audited` | 321,174,696 | 321,000,000 |
| central | `spent_to_date` | 448,241,284 | 448,000,000 |
| high | `voted_2018` | 559,800,000 | 560,000,000 |

To 2025 US dollars: multiply by 1.2821 (US consumer prices).

### 2. Lower lifetime earnings of exposed children

Lead in the blood of about 8,000 exposed children, $395M in all or about $50,000 each (Muennig 2016), mostly lower lifetime earnings, with some welfare and crime costs. A letter in a journal and not a full study. Low and high are 0.6 and 1.7 times that.

| | Formula | Gives | Stored, USD of 2016 |
|---|---|---|---|
| low | `lead_cost * range_estimate_low` | 237,000,000 | 237,000,000 |
| central | `lead_cost` | 395,000,000 | 395,000,000 |
| high | `lead_cost * range_estimate_high` | 671,500,000 | 671,500,000 |

To 2025 US dollars: multiply by 1.3414 (US consumer prices).

### 3. Damaged pipes, appliances and business losses

Damaged pipes, appliances and business losses: 3.5 percent of the $438M left of the settlement after lawyers is set aside for them. High is the fall in house values, $520M to $559M (Christensen 2023), which partly repeats the other costs.

| | Formula | Gives | Stored, USD of 2021 |
|---|---|---|---|
| low | `property_claims * range_reported_low` | 12,277,720 | 12,300,000 |
| central | `property_claims` | 15,347,150 | 15,300,000 |
| high | `mean(house_fall_low, house_fall_high)` | 539,500,000 | 540,000,000 |

To 2025 US dollars: multiply by 1.1881 (US consumer prices).

### 4. Lawyers and court

Fees and expenses asked from the $641M settlement, $202.8M (auditor general). The final award was not read. Low and high are 10 and 33 percent.

| | Formula | Gives | Stored, USD of 2021 |
|---|---|---|---|
| low | `legal_injury_low * settlement` | 64,125,000 | 64,000,000 |
| central | `fees_asked` | 202,760,000 | 203,000,000 |
| high | `legal_injury_high * settlement` | 211,612,500 | 212,000,000 |

To 2025 US dollars: multiply by 1.1881 (US consumer prices).

### 5. Settlement with residents

Settlement of $641.25M by the state, city, a hospital and an engineer, less $15M for property. High takes nothing off.

| | Formula | Gives | Stored, USD of 2021 |
|---|---|---|---|
| low | `settlement - property_claims` | 625,902,850 | 626,000,000 |
| central | `settlement - property_claims` | 625,902,850 | 626,000,000 |
| high | `settlement` | 641,250,000 | 641,000,000 |

To 2025 US dollars: multiply by 1.1881 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `spent_audited` | 321,174,696 | USD | [Michigan auditor general, July 2021](https://audgen.michigan.gov/wp-content/uploads/2021/07/r000202121-1122.pdf) “Total $371,163,300 $321,174,696” Spent to 31 March 2021. |
| `spent_to_date` | 448,241,284 | USD | [State of Michigan, budget office](https://www.michigan.gov/budget/fiscal-pages/reports/flint) “Spent to Date $448,241,284” The page has no date. |
| `voted_2018` | 559,800,000 | USD | [Michigan Senate Fiscal Agency, State Notes, fall 2018](https://sfa.senate.michigan.gov/Publications/Notes/2018Notes/NotesFal18ej.pdf) “with a cumulative Gross appropriation of $559.8 million” Includes $111.9M of health insurance for residents. |
| `settlement` | 641,250,000 | USD | [Michigan auditor general, July 2021](https://audgen.michigan.gov/wp-content/uploads/2021/07/r000202121-1122.pdf) “The defendants agreed to pay $641,250,000” State $600M, city $20M, hospital $20M, engineer $1.25M. |
| `fees_asked` | 202,760,000 | USD | [Michigan auditor general, July 2021](https://audgen.michigan.gov/wp-content/uploads/2021/07/r000202121-1122.pdf) “a motion was filed for an award of attorney fees and reimbursement of expense for $202,760,000” Asked, not awarded. The final award was not read. |
| `home_share` | 0.03 | share | [Michigan auditor general, July 2021](https://audgen.michigan.gov/wp-content/uploads/2021/07/r000202121-1122.pdf) “Residential Property 3 %” Of what is left after fees. Harm to pipes or property, and lower value. |
| `business_share` | 0.005 | share | [Michigan auditor general, July 2021](https://audgen.michigan.gov/wp-content/uploads/2021/07/r000202121-1122.pdf) “Business Property and Economic Loss 0.5%” Of what is left after fees. |
| `house_fall_low` | 520,000,000 | USD of 2019 | [Christensen, Keiser and Lade 2023](https://www.aeaweb.org/articles?id=10.1257%2Fpol.20190391) “The value of Flint's housing stock has fallen by $520 million to $559 million” |
| `house_fall_high` | 559,000,000 | USD of 2019 | [Christensen, Keiser and Lade 2023](https://www.aeaweb.org/articles?id=10.1257%2Fpol.20190391) |
| `lead_cost` | 395,000,000 | USD of 2016 | [Muennig 2016, Health Affairs, reported by Columbia University](https://www.publichealth.columbia.edu/news/lead-poisoning-flint-could-cost-400-million) “the total related social costs could reach nearly $400 million” His total, about $50,000 for each of 8,000 exposed children. Mostly lower lifetime earnings, with some welfare and crime costs. |
| `property_claims` | 15,347,150 | USD | `(settlement - fees_asked) * (home_share + business_share)`  |

Standard values from `data/cost_model.toml`: `legal_injury_high` = 0.33, `legal_injury_low` = 0.1, `range_estimate_high` = 1.7, `range_estimate_low` = 0.6, `range_reported_low` = 0.8.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Damaged pipes, appliances and business losses | The fall in house values, $520M to $559M, is only in the high case. | It reflects the same pipes and health risk that are counted directly. | Count the fall in house values instead of the damage claims. | +$661M |
| State spending on the emergency | New pipes count in full although they replaced very old ones. | No reason on record. The basis says that nothing was deducted. | Take off part of the pipe cost for age, as in the Merrimack Valley record. | not worked out |
| Lower lifetime earnings of exposed children | A published letter is used as it stands. | No other estimate is on record. The basis notes that it is a letter and not a full study. | Use a lower number of children with raised lead levels. | not worked out |
| State spending on the emergency | Spending to date from the state budget office is the central case. | No reason on record. The audit stops in March 2021. | Use the audited amount. | −$163M |
| Lawyers and court | The fees that the lawyers asked for are used. | The final award was not read. | Use a quarter of the settlement. | −$48.7M |
| the whole record | Medical treatment of the outbreak of Legionnaires' disease has no row. | No reason on record. | Add the hospital cost of the cases. | not worked out |

## Lives and injuries

Deaths: 12 / 12 / 115 (low / central / high). 12 confirmed (Health Affairs). High is a published excess-pneumonia estimate that we did not read, so treat it as a rough ceiling

Serious injuries: not known (low / central / high). not sourced

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

House values fell by $520M to $559M. This is not added, because it reflects the same lead pipes and health risk that are counted directly.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Muennig, Health Affairs](https://www.publichealth.columbia.edu/news/lead-poisoning-flint-could-cost-400-million) | other | USD 395,000,000 (2016) | Lower lifetime earnings, welfare and crime costs for about 8,000 exposed children at $50,000 each. A letter, not a full study |
| [Parmet, Health Affairs](https://www.healthaffairs.org/content/forefront/flint-settlement-exception-proved-rule) | settlement_compensation | USD 600,000,000 (2020) | Proposed state settlement. A transfer |
| [State of Michigan, budget office](https://www.michigan.gov/budget/fiscal-pages/reports/flint) | response_cleanup | USD 448,241,284 (2018) | State spending on the water emergency to date. The page has no date. |
| [Christensen, Keiser and Lade, AEJ: Economic Policy](https://www.aeaweb.org/articles?id=10.1257%2Fpol.20190391) | other | USD 520,000,000 to 559,000,000 (2019) | Fall in the value of the housing stock. Overlaps with other costs. |
| [Michigan auditor general](https://audgen.michigan.gov/wp-content/uploads/2021/07/r000202121-1122.pdf) | settlement_compensation | USD 641,250,000 (2021) | State $600M, city $20M, hospital $20M, engineer $1.25M. Fees and expenses of $202.76M asked. |
