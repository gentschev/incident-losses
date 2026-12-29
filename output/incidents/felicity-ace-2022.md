# Felicity Ace car carrier loss

`felicity-ace-2022` · transport · started 2022-02 · confidence medium

Fire and sinking with about 4,000 vehicles.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $462M | $550M | $688M |
| Loss to society | $462M | $550M | $688M |
| Loss to those harmed, lives and injuries priced | $462M | $550M | $688M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Cars and ship lost: property_damage | 462.0 | 550.0 | 687.5 | 1 | adjusted |

### 1. Cars and ship lost

About 4,000 new cars worth $400 million to $500 million (Allianz Commercial), central the middle, plus about $50 million for a 17-year-old ship (assumed). New cars at factory value, so nothing is taken off. Low and high take the two values of the cars and 0.4 and 2.5 times our value of the ship.

| | Formula | Gives | Stored, USD of 2022 |
|---|---|---|---|
| low | `cargo_low + ship_value * range_allowance_low` | 420,000,000 | 420,000,000 |
| central | `mean(cargo_low, cargo_high) + ship_value` | 500,000,000 | 500,000,000 |
| high | `cargo_high + ship_value * range_allowance_high` | 625,000,000 | 625,000,000 |

To 2025 US dollars: multiply by 1.1001 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `cargo_low` | 400,000,000 | USD | [Allianz Commercial, 2022](https://commercial.allianz.com/news-and-insights/expert-risk-articles/shipping-safety-22-losses.html) “Felicity Ace [12] sank in March 2022 with 4,000 vehicles worth an estimated $400-$500mn on board while being towed by” Vehicle cargo value. |
| `cargo_high` | 500,000,000 | USD | [Allianz Commercial, 2022](https://commercial.allianz.com/news-and-insights/expert-risk-articles/shipping-safety-22-losses.html) “Felicity Ace [12] sank in March 2022 with 4,000 vehicles worth an estimated $400-$500mn on board while being towed by” Vehicle cargo value. |
| `ship_value` | 50,000,000 | USD | **Our judgement.** Allowance. Value of a 17-year-old car carrier, about half the price of a new one. |

Standard values from `data/cost_model.toml`: `range_allowance_high` = 2.5, `range_allowance_low` = 0.4.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Cars and ship lost | New cars are valued at factory value with nothing taken off. | They were new. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). crew evacuated

Serious injuries: 0 / 0 / 0 (low / central / high). Set to 0: the crew were taken off and no source read reports anyone in hospital.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Allianz Commercial](https://commercial.allianz.com/news-and-insights/expert-risk-articles/shipping-safety-22-losses.html) | direct_damage | USD 450,000,000 (2022) | Vehicle cargo value. |
