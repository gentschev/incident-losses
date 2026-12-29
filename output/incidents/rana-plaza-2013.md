# Rana Plaza collapse

`rana-plaza-2013` · power_infrastructure · started 2013-04-24 · confidence low

An illegally extended factory building collapsed after visible cracks were ignored.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $11M | $26.1M | $53.8M |
| Loss to society | $8.4M | $20.8M | $43.4M |
| Loss to those harmed, lives and injuries priced | $2.46B | $6.09B | $20B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Building, machines and stock: property_damage | 5.5 | 13.8 | 25.6 | 1 | calculated |
| 2 | Lost margin of the factories: business_interruption | 3.5 | 7.0 | 13.8 | 0.25 | calculated |
| 3 | Search, clearing and inquiries: response_cleanup | 1.5 | 3.9 | 9.7 | 1 | calculated |
| 4 | Payments to victims (beside loss): death_injury_compensation (beside the loss, not added) | 40.7 | 47.5 | 80.8 | 0 | adjusted |
| 5 | Legal and administration costs: legal_admin | 0.5 | 1.4 | 4.8 | 1 | calculated |

### 1. Building, machines and stock

About 200,000 sq ft of floor at 1,819 taka per sq ft (published cost calculation for a reinforced concrete factory) = 364M taka = $4.7M, plus machines and stock for 3,122 workers at about $1,700 each = $5.3M. The floor area and the machines are our assumption, so low is the standard 0.4 times. High is the reported rent of $1.85M a year valued at 10 times. Nothing was deducted for age: the upper floors were new and the machines are taken at used prices.

| | Formula | Gives | Stored, USD of 2013 |
|---|---|---|---|
| low | `(floor_area * build_cost / fx("BDT", 2013) + workers * kit_per_worker) * range_allowance_low` | 3,986,135 | 3,990,000 |
| central | `floor_area * build_cost / fx("BDT", 2013) + workers * kit_per_worker` | 9,965,338 | 9,970,000 |
| high | `rent * rent_multiple` | 18,500,000 | 18,500,000 |

To 2025 US dollars: multiply by 1.3820 (US consumer prices).

### 2. Lost margin of the factories

3,122 workers at average exports of $5,400 each a year ($21.5 billion over 4.0 million workers) = $17 million of sales. Margin 30 percent, the default for manufacturing, for one year. Low is six months, high two years. Other factories could take the orders at once, so the share is 0.25.

| | Formula | Gives | Stored, USD of 2013 |
|---|---|---|---|
| low | `workers * exports / workforce * margin_manufacturing * half_year` | 2,517,112 | 2,500,000 |
| central | `workers * exports / workforce * margin_manufacturing` | 5,034,225 | 5,100,000 |
| high | `workers * exports / workforce * margin_manufacturing * two_years` | 10,068,450 | 10,000,000 |

To 2025 US dollars: multiply by 1.3820 (US consumer prices).

### 3. Search, clearing and inquiries

Nearly three weeks of search and clearing by army, fire service and volunteers: about 2,000 people for 20 days at $20 a day = $0.8M. Heavy equipment, debris removal and inquiries are our allowance, $2M. No published total was found. Low and high are the standard range for an amount that rests on our own assumption (0.4 and 2.5 times).

| | Formula | Gives | Stored, USD of 2013 |
|---|---|---|---|
| low | `(searchers * search_days * day_wage + equipment_inquiries) * range_allowance_low` | 1,120,000 | 1,120,000 |
| central | `searchers * search_days * day_wage + equipment_inquiries` | 2,800,000 | 2,800,000 |
| high | `(searchers * search_days * day_wage + equipment_inquiries) * range_allowance_high` | 7,000,000 | 7,000,000 |

To 2025 US dollars: multiply by 1.3820 (US consumer prices).

### 4. Payments to victims (beside loss)

Rana Plaza Arrangement ($30M), which is also the low value, and $5M as our allowance for payments outside it. High is the standard for an estimate, 1.7 times.

| | Formula | Gives | Stored, USD of 2015 |
|---|---|---|---|
| low | `arrangement` | 30,000,000 | 30,000,000 |
| central | `arrangement + other_payments` | 35,000,000 | 35,000,000 |
| high | `(arrangement + other_payments) * range_estimate_high` | 59,500,000 | 59,500,000 |

To 2025 US dollars: multiply by 1.3583 (US consumer prices).

### 5. Legal and administration costs

3 percent (1 to 10) of the payments to victims.

| | Formula | Gives | Stored, USD of 2015 |
|---|---|---|---|
| low | `legal_other_low * payments` | 350,000 | 350,000 |
| central | `legal_other_central * payments` | 1,050,000 | 1,050,000 |
| high | `legal_other_high * payments` | 3,500,000 | 3,500,000 |

To 2025 US dollars: multiply by 1.3583 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `floor_area` | 200,000 | sq ft | **Our judgement.** About 200,000 sq ft of floor. No source on record. |
| `build_cost` | 1,819 | taka a sq ft | [Published cost calculation for a reinforced concrete factory (IJERT)](https://www.ijert.org/choice-of-prefabricated-steel-over-concrete-for-industrial-construction-a-controversy-in-context-of-bangladesh) Named in the record notes. |
| `workers` | 3,122 | workers | [Bangladesh Garment Manufacturers and Exporters Association, via Collective Studio](https://collectivestudioltd.com/research/bangladesh-garment-industry/rana-plaza) “five factories employed 3,122 workers between them” |
| `kit_per_worker` | 1,700 | USD | **Our judgement.** Machines and stock at used prices. No source on record. |
| `exports` | 21,500,000,000 | USD a year | [Garment exports of Bangladesh, fiscal 2012-13](https://iiste.org/Journals/index.php/EJBM/article/download/11772/12128) “Garment exports accounted for 80 Percent or $21.5 Billion” |
| `workforce` | 4,000,000 | workers | Bangladesh garment workforce (no link kept) About 4.0 million. No page kept. |
| `half_year` | 0.5 | years | **Our judgement.** Low is six months. |
| `two_years` | 2 | years | **Our judgement.** High is two years. |
| `arrangement` | 30,000,000 | USD | [Rana Plaza Arrangement (Clean Clothes Campaign)](https://cleanclothes.org/campaigns/past/rana-plaza) The $30 million fund. |
| `payments` | 35,000,000 | USD | `arrangement + other_payments` Payments to victims, central case. |
| `rent` | 1,850,000 | USD a year | Reported rent of the building, as given in the basis (no link kept) No page kept. |
| `rent_multiple` | 10 | years | **Our judgement.** A building let at a normal yield of about 10 percent is worth ten years of rent. |
| `searchers` | 2,000 | people | **Our judgement.** About 2,000 soldiers, firemen and volunteers, from the basis. |
| `search_days` | 20 | days | **Our judgement.** Nearly three weeks. |
| `day_wage` | 20 | USD a day | **Our judgement.** Pay and food of soldiers and firemen in Bangladesh. |
| `equipment_inquiries` | 2,000,000 | USD | **Our judgement.** Allowance. Cranes and other heavy equipment for three weeks, taking away the rubble of a eight-storey building, and several inquiries. |
| `other_payments` | 5,000,000 | USD | **Our judgement.** Allowance. Payments outside the fund: wages, burial money and help from the state, the trade body and a clothing chain. No total was published. |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01, `margin_manufacturing` = 0.3, `range_allowance_high` = 2.5, `range_allowance_low` = 0.4, `range_estimate_high` = 1.7.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Building, machines and stock | Nothing is taken off for age. | The upper floors were new and the machines are taken at used prices. |  |  |
| Lost margin of the factories | A quarter is a loss to society. | Other factories could take the orders at once. |  |  |

## Lives and injuries

Deaths: 1134 / 1134 / 1134 (low / central / high). Clean Clothes Campaign

Serious injuries: 500 / 875 / 2600 (low / central / high). Over 2,500 people were injured. In a survey of 1,500 survivors 35 percent reported a disability (UK government, 2014); 35 percent of 2,500 is 875. High is all injured.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Shows why compensation totals cannot measure loss in low-income settings. Unit prices used in the build-up: https://www.ijert.org/choice-of-prefabricated-steel-over-concrete-for-industrial-construction-a-controversy-in-context-of-bangladesh, https://www.engr.psu.edu/ae/thesis/failures/MKP/failures/failures.wikispaces.com/Rana_Plaza_Building_Collapse.html.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Rana Plaza Arrangement (Clean Clothes Campaign)](https://cleanclothes.org/campaigns/past/rana-plaza) | settlement_compensation | USD 30,000,000 (2015) | Arrangement $18.5M; a further $2.5M and $12.4M from other sources. |
