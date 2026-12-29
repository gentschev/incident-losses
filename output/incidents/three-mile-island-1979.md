# Three Mile Island partial meltdown

`three-mile-island-1979` · energy_nuclear · started 1979-03-28 · confidence low

Stuck valve and operator misreading led to a partial core melt at Unit 2; negligible offsite radiation.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $7.89B | $9.12B | $16.5B |
| Loss to society | $7.89B | $9.12B | $16.5B |
| Loss to those harmed, lives and injuries priced | $7.89B | $9.12B | $16.5B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Reactor unit 2 lost: property_damage | 3,662.0 | 3,662.0 | 3,662.0 | 1 | adopted |
| 2 | Clean-up of unit 2: response_cleanup | 2,993.0 | 2,993.0 | 3,741.2 | 1 | adopted |
| 3 | Other power in place of unit 2: business_interruption | 1,230.6 | 2,461.2 | 9,063.5 | 1 | calculated |
| 4 | Other power while unit 1 was kept shut: induced_response (beside the loss, not added) | 2,097.9 | 3,492.6 | 5,938.2 | 1 | calculated |
| 5 | Changes at other US plants: induced_response (beside the loss, not added) | 2,535.5 | 4,237.0 | 16,681.0 | 1 | adjusted |

### 1. Reactor unit 2 lost

Investment in Unit 2 when it entered service on 30 December 1978 (US General Accounting Office, EMD-80-89, 1980). The unit was three months old, so nothing is deducted.

| | Formula | Gives | Stored, USD of 1978 |
|---|---|---|---|
| low | `unit_2_investment` | 742,000,000 | 742,000,000 |
| central | `unit_2_investment` | 742,000,000 | 742,000,000 |
| high | `unit_2_investment` | 742,000,000 | 742,000,000 |

To 2025 US dollars: multiply by 4.9353 (US consumer prices).

### 2. Clean-up of unit 2

Clean-up of unit 2 from 1979 to 1993, over $1B in the money of the time (US General Accounting Office). Taken at 1985 prices, the middle of the spending. Low is equal to central because the work is finished and the figure is a minimum. High is the standard range for reported spending.

| | Formula | Gives | Stored, USD of 1985 |
|---|---|---|---|
| low | `cleanup` | 1,000,000,000 | 1,000,000,000 |
| central | `cleanup` | 1,000,000,000 | 1,000,000,000 |
| high | `cleanup * range_reported_high` | 1,250,000,000 | 1,250,000,000 |

To 2025 US dollars: multiply by 2.9930 (US consumer prices).

### 3. Other power in place of unit 2

Extra cost of other power for unit 2. For the two idle units together it was about $295M in the first twelve months, April 1979 to March 1980 (US General Accounting Office, 1980). Unit 2 had 53 percent of the capacity, so $157M a year. Central counts four years, about the time in which other capacity could be arranged, because the lost unit is already counted at full cost. Low counts two years. High runs to the end of the clean-up in 1993. Share 1: this is extra fuel and purchased power.

| | Formula | Gives | Stored, USD of 1980 |
|---|---|---|---|
| low | `extra_power_cost * unit_2_share * years_low` | 314,805,654 | 315,000,000 |
| central | `extra_power_cost * unit_2_share * years_central` | 629,611,307 | 630,000,000 |
| high | `extra_power_cost * unit_2_share * years_high` | 2,321,691,696 | 2,320,000,000 |

To 2025 US dollars: multiply by 3.9067 (US consumer prices).

### 4. Other power while unit 1 was kept shut

Unit 1 was undamaged but was kept shut by order until October 1985. Its share of the extra cost of power is 47 percent of $295M a year, $138M, for 6.5 years. Low and high are the standard range, because the cost is known for one year only.

| | Formula | Gives | Stored, USD of 1980 |
|---|---|---|---|
| low | `extra_power_cost * (1 - unit_2_share) * years_unit_1 * range_estimate_low` | 536,628,975 | 537,000,000 |
| central | `extra_power_cost * (1 - unit_2_share) * years_unit_1` | 894,381,625 | 894,000,000 |
| high | `extra_power_cost * (1 - unit_2_share) * years_unit_1 * range_estimate_high` | 1,520,448,763 | 1,520,000,000 |

To 2025 US dollars: multiply by 3.9067 (US consumer prices).

### 5. Changes at other US plants

Changes at other US plants because of this accident: $14.9M per plant at 35 plants that reported to 1982, applied to 85 plants (US General Accounting Office, 1985). High is $5B, all changes since 1973 whatever their cause. Low is the standard range.

| | Formula | Gives | Stored, USD of 1982 |
|---|---|---|---|
| low | `backfit_per_plant * plants * range_estimate_low` | 759,900,000 | 760,000,000 |
| central | `backfit_per_plant * plants` | 1,266,500,000 | 1,270,000,000 |
| high | `backfit_all` | 5,000,000,000 | 5,000,000,000 |

To 2025 US dollars: multiply by 3.3362 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `unit_2_investment` | 742,000,000 | USD | [US General Accounting Office, EMD-80-89, 1980](https://gao.justia.com/department-of-energy/1980/7/three-mile-island-emd-80-89/EMD-80-89-full-report.pdf) “The $742 million investment in TMI-2 was completed, and the unit was placed into commercial service on December 30, 1978” |
| `cleanup` | 1,000,000,000 | USD | [US General Accounting Office](https://www.gao.gov/products/118263) “costs have escalated to over $1 billion dollars” The Idaho National Laboratory says the same afterwards: 14 years and about $1 billion. |
| `extra_power_cost` | 295,000,000 | USD a year | [US General Accounting Office, EMD-80-89, 1980](https://gao.justia.com/department-of-energy/1980/7/three-mile-island-emd-80-89/EMD-80-89-full-report.pdf) “The incremental costs of replacement power for the two TMI units were about $295 million during the period April 1979-March 1980” Both units. The extra cost, not everything that was paid for power. |
| `years_low` | 2 | years | **Our judgement.** April 1979 to early 1981. |
| `years_central` | 4 | years | **Our judgement.** About the time in which other capacity could be arranged. The lost unit is already counted at full cost. |
| `years_high` | 14.75 | years | **Our judgement.** April 1979 to the end of 1993, when the clean-up ended. |
| `mw_unit_1` | 792 | MW | [World Nuclear Association, reactor database](https://world-nuclear.org/nuclear-reactor-database/details/Three-Mile-Island-1) “1977 \| 792” Net capacity before the accident. |
| `mw_unit_2` | 906 | MW | [Idaho National Laboratory](https://inl.gov/content/uploads/2023/07/Just-the-Facts_TMIv2.pdf) “Unit 2 (906-megawatt capacity) began operations Dec. 30, 1978” |
| `unit_2_share` | 0.533569 | share | `mw_unit_2 / (mw_unit_1 + mw_unit_2)` 53 percent. |
| `years_unit_1` | 6.5 | years | **Our judgement.** April 1979 to October 1985, when the unit was allowed to start again. |
| `backfit_per_plant` | 14,900,000 | USD a plant | [US General Accounting Office, RCED-86-27, 1985](https://www.gao.gov/assets/rced-86-27.pdf) “Total \| $520.2; Average cost per reactor \| $14.9” Average of 35 plants, to 1982, in dollars of the year of spending. |
| `plants` | 85 | plants | [US General Accounting Office, RCED-86-27, 1985](https://www.gao.gov/assets/rced-86-27.pdf) “make up the 85 nuclear plants in commercial operation when we completed our review” |
| `backfit_all` | 5,000,000,000 | USD | [US General Accounting Office, RCED-89-67, 1989](https://www.gao.gov/assets/rced-89-67.pdf) “$5 billion” All backfits since 1973, whatever the cause. |

Standard values from `data/cost_model.toml`: `range_estimate_high` = 1.7, `range_estimate_low` = 0.6, `range_reported_high` = 1.25.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Other power in place of unit 2 | Four years are counted and not the whole life of the unit. | The unit is already counted at full cost, so its power would be counted twice. Four years is about the time in which other capacity could be arranged. | Count to 1993. | +$6.61B |
| Other power while unit 1 was kept shut | Shown beside the loss. | The unit was not damaged. It was kept shut by order. |  |  |
| Changes at other US plants | Shown beside the loss, and only the changes made because of this accident. | It is a policy cost for the whole industry. The $10B to $60B of the Nuclear Energy Agency is not used. |  |  |
| Reactor unit 2 lost | Nothing is taken off for age. | The unit was three months old. |  |  |
| Clean-up of unit 2 | Priced as if it was all spent in 1985. | It is the middle of the spending, which ran from 1979 to 1993. |  |  |
| the whole record | Published totals of $10B to $20B are not used. | They do not show how they were built. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). no acute deaths

Serious injuries: 0 / 0 / 0 (low / central / high). 0: the release of radiation was too small to injure anyone, and no worker was hurt. In line with the count of deaths.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The loss is built from the cost of the three-month-old unit, the clean-up and four years of other power. Published totals of $10B to $20B do not show how they were built. The Nuclear Energy Agency also gives $10B to $60B for backfits in the whole industry; that is a later policy cost. The order that kept the undamaged Unit 1 shut until 1985 is shown beside the loss.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [US GAO](https://www.gao.gov/products/118263) | response_cleanup | USD 1,000,000,000 (1982) | Projected cleanup cost |
| [Jack DeVine, OECD Nuclear Energy Agency workshop](https://www.oecd-nea.org/ndd/workshops/aecna/presentations/documents/JackDeVine-TheTMI-2AccidentConsequencesandCosts.pdf) | total_economic | USD 10,000,000,000 to 20,000,000,000 (2013) | Direct costs to the owner, rough |
| [US GAO RCED-89-67](https://www.gao.gov/assets/rced-89-67.pdf) | policy_induced | USD 5,000,000,000 (1982) | Backfits at all US plants; a later industry-wide cost, not accident loss |
| [Sovacool/Wheatley/Sornette nuclear events data set (GitHub mirror)](https://raw.githubusercontent.com/Vatshayan/Nuclear-Power-Plant-Accident-/master/C_id_35_NuclearPowerAccidents2016%20(1).csv) | total_economic | USD 10,910,000,000 (2013) | CSV cost column in millions of 2013 USD; fatalities column 0. The authors add US$6M per fatality (inference checked on Chernobyl: 259,336 minus 4,056 x 6 = 235,000, the Belarus figure) |
| [US General Accounting Office EMD-80-89](https://gao.justia.com/department-of-energy/1980/7/three-mile-island-emd-80-89/EMD-80-89-full-report.pdf) | direct_damage | USD 742,000,000 (1978) | Investment in Unit 2, in service for three months when it was lost. |
| [US General Accounting Office EMD-80-89 (replacement power)](https://gao.justia.com/department-of-energy/1980/7/three-mile-island-emd-80-89/EMD-80-89-full-report.pdf) | business_interruption | USD 325,000,000 (1980) | One year, both units. Unit 1 was undamaged and kept shut by order. |
