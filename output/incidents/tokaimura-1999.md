# Tokaimura criticality accident

`tokaimura-1999` · energy_nuclear · started 1999-09-30 · confidence medium

Workers bypassed procedure and caused a criticality at a fuel plant; two died and several hundred were exposed.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $191M | $195M | $256M |
| Loss to society | $96.6M | $100M | $137M |
| Loss to those harmed, lives and injuries priced | $195M | $205M | $284M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Lost sales of farms, fish and hotels: business_interruption | 189.4 | 189.4 | 236.7 | 0.5 | adopted |
| 2 | Lawyers and claims handling: legal_admin | 1.9 | 5.7 | 19.0 | 1 | calculated |
| 3 | Evacuation, health checks and clean-up: response_cleanup | not measured | not measured | not measured | 1 |  |

### 1. Lost sales of farms, fish and hotels

Compensation paid to April 2001, mostly for lost sales of farm goods, fish and hotels. It stands in for the lost margin. Part of the trade went to other regions. High is 1.25 times the amount paid, for claims settled later.

| | Formula | Gives | Stored, JPY of 2001 |
|---|---|---|---|
| low | `compensation` | 12,660,000,000 | 12,660,000,000 |
| central | `compensation` | 12,660,000,000 | 12,660,000,000 |
| high | `compensation * range_reported_high` | 15,825,000,000 | 15,820,000,000 |

To 2025 US dollars: divide by 121.5 JPY for a dollar, then multiply by 1.8182 (US consumer prices).

### 2. Lawyers and claims handling

3 percent (1 to 10) of 12.66B yen.

| | Formula | Gives | Stored, JPY of 2001 |
|---|---|---|---|
| low | `legal_other_low * compensation` | 126,600,000 | 127,000,000 |
| central | `legal_other_central * compensation` | 379,800,000 | 380,000,000 |
| high | `legal_other_high * compensation` | 1,266,000,000 | 1,270,000,000 |

To 2025 US dollars: divide by 121.5 JPY for a dollar, then multiply by 1.8182 (US consumer prices).

### 3. Evacuation, health checks and clean-up

Evacuation, health checks of residents and work to stop and clean up the reaction. No total found.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `compensation` | 12,660,000,000 | JPY | [National Science Teaching Association, case study](https://static.nsta.org/case_study_docs/case_studies/tokaimura.pdf) “12.66 billion yen” Paid to April 2001. |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01, `range_reported_high` = 1.25.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Lost sales of farms, fish and hotels | Compensation stands in for lost margin, and half of it is a loss to society. | Part of the trade went to other regions. | Count all of it for society. The loss to those harmed stays the same. | not worked out |
| Evacuation, health checks and clean-up | Left without an amount. | No total was found. |  |  |

## Lives and injuries

Deaths: 2 / 2 / 2 (low / central / high). two workers

Serious injuries: not known (low / central / high). not sourced

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [National Science Teaching Association case study](https://static.nsta.org/case_study_docs/case_studies/tokaimura.pdf) | settlement_compensation | JPY 12,660,000,000 (2001) | Compensation paid to April 2001, mostly local business losses |
| [Sovacool/Wheatley/Sornette nuclear events data set (GitHub mirror)](https://raw.githubusercontent.com/Vatshayan/Nuclear-Power-Plant-Accident-/master/C_id_35_NuclearPowerAccidents2016%20(1).csv) | total_economic | USD 62,100,000 (2013) | CSV cost column in millions of 2013 USD; fatalities column 2. The authors add US$6M per fatality (inference checked on Chernobyl: 259,336 minus 4,056 x 6 = 235,000, the Belarus figure) |
