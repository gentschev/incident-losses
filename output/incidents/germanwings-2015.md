# Germanwings 9525

`germanwings-2015` · transport · started 2015-03-24 · confidence medium

Co-pilot deliberately flew into terrain.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $53.3M | $74.9M | $129M |
| Loss to society | $53.3M | $74.9M | $129M |
| Loss to those harmed, lives and injuries priced | $366M | $831M | $2.26B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Aircraft destroyed: property_damage | 4.1 | 6.8 | 9.0 | 1 | calculated |
| 2 | Wreck removal and investigation: response_cleanup | 48.2 | 57.3 | 82.9 | 1 | adjusted |
| 3 | Payments to families: death_injury_compensation (beside the loss, not added) | 102.5 | 360.2 | 369.2 | 0 | calculated |
| 4 | Lawyers and administration: legal_admin | 1.0 | 10.8 | 36.9 | 1 | calculated |

### 1. Aircraft destroyed

Aircraft at market value: this type was worth $20.7 million at 10 years and $9.5 million at 20 (Aircraft Value Analysis Company, November 2014); this one was 24, and the straight line gives $5.0 million, EUR 4.5M. Low is the standard for an estimate, 0.6 times. High is the insured value of EUR 6M (Lufthansa annual report).

| | Formula | Gives | Stored, EUR of 2015 |
|---|---|---|---|
| low | `(value_10_years - (value_10_years - value_20_years) * (age - 10) / 10) * fx("EUR", 2015) * range_estimate_low` | 2,714,705 | 2,710,000 |
| central | `(value_10_years - (value_10_years - value_20_years) * (age - 10) / 10) * fx("EUR", 2015)` | 4,524,508 | 4,520,000 |
| high | `insured_hull` | 6,000,000 | 6,000,000 |

To 2025 US dollars: divide by 0.9013 EUR for a dollar, then multiply by 1.3583 (US consumer prices).

### 2. Wreck removal and investigation

EUR 32M of insured costs for removing the wreck and related work (Lufthansa annual report); this alone is the low value. EUR 6M is our allowance for the French state, whose share was put at several million euros (La Provence), and for the investigations. High adds a quarter to the first, the standard for booked costs, and takes 2.5 times the second.

| | Formula | Gives | Stored, EUR of 2015 |
|---|---|---|---|
| low | `wreck_costs` | 32,000,000 | 32,000,000 |
| central | `wreck_costs + french_state` | 38,000,000 | 38,000,000 |
| high | `wreck_costs * range_reported_high + french_state * range_allowance_high` | 55,000,000 | 55,000,000 |

To 2025 US dollars: divide by 0.9013 EUR for a dollar, then multiply by 1.3583 (US consumer prices).

### 3. Payments to families

Insurers' reserve of EUR 277M less the aircraft (EUR 6M) and recovery (EUR 32M). Low is what had been paid by the end of 2017: EUR 106M of the reserve used, less the same two items. High leaves the aircraft in, in case it was paid outside the reserve.

| | Formula | Gives | Stored, EUR of 2015 |
|---|---|---|---|
| low | `reserve_used_2017 - insured_hull - wreck_costs` | 68,000,000 | 68,000,000 |
| central | `reserve - insured_hull - wreck_costs` | 239,000,000 | 239,000,000 |
| high | `reserve - wreck_costs` | 245,000,000 | 245,000,000 |

To 2025 US dollars: divide by 0.9013 EUR for a dollar, then multiply by 1.3583 (US consumer prices).

### 4. Lawyers and administration

Lawyers and administration: 3 percent (1 to 10) of the payments to victims, the rate for settlements outside US injury suits.

| | Formula | Gives | Stored, EUR of 2015 |
|---|---|---|---|
| low | `payments_low * legal_other_low` | 680,000 | 680,000 |
| central | `payments_central * legal_other_central` | 7,170,000 | 7,170,000 |
| high | `payments_high * legal_other_high` | 24,500,000 | 24,500,000 |

To 2025 US dollars: divide by 0.9013 EUR for a dollar, then multiply by 1.3583 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `insured_hull` | 6,000,000 | EUR | [Lufthansa annual report 2015, aircraft, 2016](https://investor-relations.lufthansagroup.com/fileadmin/downloads/en/financial-reports/annual-reports/LH-AR-2015-e.pdf) “less the insurance value of the aircraft involved of EUR 6m” Insurance value of the 24-year-old aircraft. |
| `value_20_years` | 9,500,000 | USD | [Aircraft Value Analysis Company, via Aviation Strategy, November 2014](https://aviationstrategy.aero/newsletter/Nov-2014/5/Jet-values-and-lease-rates) “A320-200 (IGW) \| 26.4 \| 20.7 \| 9.5” Twenty-year-old aircraft of the type. |
| `wreck_costs` | 32,000,000 | EUR | [Lufthansa annual report 2015, recovery, 2016](https://investor-relations.lufthansagroup.com/fileadmin/downloads/en/financial-reports/annual-reports/LH-AR-2015-e.pdf) “EUR 32m have been incurred to date for removing the wreckage and other related activities” Insured costs to the end of 2015. |
| `french_state` | 6,000,000 | EUR | **Our judgement.** Allowance. The French state's share was put at several million euros, and three countries investigated. |
| `reserve_used_2017` | 106,000,000 | EUR | Lufthansa, reserve used by end of 2017, as given in our basis (no link kept) No link found for the 2017 figure. |
| `reserve` | 277,000,000 | EUR | [Lufthansa annual report 2015, all insurance, 2016](https://investor-relations.lufthansagroup.com/fileadmin/downloads/en/financial-reports/annual-reports/LH-AR-2015-e.pdf) “claims originally totalling EUR 277m (USD 300m) against insurers” Reserve for aircraft, salvage, counselling, transport and damages together. |
| `value_10_years` | 20,700,000 | USD | [Aircraft Value Analysis Company, via Aviation Strategy, November 2014](https://aviationstrategy.aero/newsletter/Nov-2014/5/Jet-values-and-lease-rates) “A320-200 (IGW) \| 26.4 \| 20.7 \| 9.5” Ten-year-old aircraft of the type. |
| `age` | 24 | years | **Our judgement.** Delivered in 1991. |
| `payments_low` | 68,000,000 | EUR | `reserve_used_2017 - insured_hull - wreck_costs` Payments, low case. |
| `payments_central` | 239,000,000 | EUR | `reserve - insured_hull - wreck_costs` Payments, central case. |
| `payments_high` | 245,000,000 | EUR | `reserve - wreck_costs` Payments, high case. |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01, `range_allowance_high` = 2.5, `range_estimate_low` = 0.6, `range_reported_high` = 1.25.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Payments to families | The whole reserve less aircraft and recovery is treated as payments. | The reserve also covers counselling and transport; no split is published. |  |  |
| Aircraft destroyed | Market value is used, not the insured value. | One method for the crash records. | Use the insured value. | +$2.23M |

## Lives and injuries

Deaths: 150 / 150 / 150 (low / central / high). RFI

Serious injuries: 0 / 0 / 0 (low / central / high). No survivors.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Lufthansa says the crash had no material effect on bookings, so no lost business is counted.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Wall Street Journal](https://www.wsj.com/articles/lufthansa-expects-insurance-claim-of-300-million-after-french-alps-crash-1427805428) | insured | USD 300,000,000 (2015) | Liability plus hull reserve, set within a week. |
| [Lufthansa annual report 2015, aircraft](https://investor-relations.lufthansagroup.com/fileadmin/downloads/en/financial-reports/annual-reports/LH-AR-2015-e.pdf) | insured | EUR 6,000,000 (2015) | Insurance value of the 24-year-old aircraft. |
| [Lufthansa annual report 2015, recovery](https://investor-relations.lufthansagroup.com/fileadmin/downloads/en/financial-reports/annual-reports/LH-AR-2015-e.pdf) | response_cleanup | EUR 32,000,000 (2015) | Insured costs to the end of 2015. |
| [Lufthansa annual report 2015, all insurance](https://investor-relations.lufthansagroup.com/fileadmin/downloads/en/financial-reports/annual-reports/LH-AR-2015-e.pdf) | insured | EUR 277,000,000 (2015) | Reserve for aircraft, salvage, counselling, transport and damages together. |
