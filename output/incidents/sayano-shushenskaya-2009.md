# Sayano-Shushenskaya hydro turbine failure

`sayano-shushenskaya-2009` · power_infrastructure · started 2009-08-17 · confidence medium

A worn turbine broke loose and flooded the turbine hall of Russia's largest hydro station.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $822M | $1.6B | $3.35B |
| Loss to society | $581M | $1.2B | $2.67B |
| Loss to those harmed, lives and injuries priced | $978M | $1.98B | $4.44B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Replacing ten units, less age: property_damage | 340.3 | 797.3 | 1,993.3 | 1 | calculated |
| 2 | Operator business losses to 2013: business_interruption | 481.3 | 802.2 | 1,361.3 | 0.5 | adopted |

### 1. Replacing ten units, less age

All ten units were replaced for 41 billion roubles (International Water Power, 2014). The old ones were about 27 years into a 45-year life (assumed), so 60 percent is deducted. Low is the inspectorate's figure for damaged assets, 7 billion roubles. High takes nothing off.

| | Formula | Gives | Stored, RUB of 2010 |
|---|---|---|---|
| low | `damaged_assets` | 7,000,000,000 | 7,000,000,000 |
| central | `replacement_cost * (1 - age_years / life_years)` | 16,400,000,000 | 16,400,000,000 |
| high | `replacement_cost` | 41,000,000,000 | 41,000,000,000 |

To 2025 US dollars: divide by 30.37 RUB for a dollar, then multiply by 1.4764 (US consumer prices).

### 2. Operator business losses to 2013

Business losses to 2013 as the operator RusHydro expected them (via Wikipedia). It is a forecast; no final figure was found. Other plants supplied the grid at higher cost, so the share is 0.5. Low and high are the standard range for an estimate.

| | Formula | Gives | Stored, RUB of 2010 |
|---|---|---|---|
| low | `business_losses * range_estimate_low` | 9,900,000,000 | 9,900,000,000 |
| central | `business_losses` | 16,500,000,000 | 16,500,000,000 |
| high | `business_losses * range_estimate_high` | 28,050,000,000 | 28,000,000,000 |

To 2025 US dollars: divide by 30.37 RUB for a dollar, then multiply by 1.4764 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `replacement_cost` | 41,000,000,000 | RUB | [International Water Power, November 2014](https://www.waterpowermagazine.com/news/sayano-shushenskaya-restoration-complete-4438488) “The RUB 41 billion project, which was RUB 2 billion less than planned and fully funded by RusHydro, involved replacing all ten units” Price year of the row is 2010. The article is from 2014. |
| `damaged_assets` | 7,000,000,000 | RUB | [Sputnik (RIA Novosti), 7 October 2009, on the official accident probe](https://sputnikglobe.com/20091007/156383152.html) “some 7 billion rubles ($232.4 mln)” Loss of major power generating assets, preliminary. The basis calls it the inspectorate's figure. |
| `age_years` | 27 | years | **Our judgement.** The basis says the old units were about 27 years into their life. The station was built between 1978 and 1985. |
| `life_years` | 45 | years | **Our judgement.** Assumed, as the basis says. |
| `business_losses` | 16,500,000,000 | RUB | [RusHydro expectation, via Wikipedia, Sayano-Shushenskaya power station accident](https://en.wikipedia.org/wiki/Sayano-Shushenskaya_power_station_accident) “RusHydro's business losses will amount to 16.5 billion roubles (US$523 million) by 2013” |

Standard values from `data/cost_model.toml`: `range_estimate_high` = 1.7, `range_estimate_low` = 0.6.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Replacing ten units, less age | The cost of new units is cut by 60 percent for age. | The rules value property just before the loss. The life of 45 years is assumed. | Take nothing off, as the high case does. | +$1.2B |
| Replacing ten units, less age | The 41 billion roubles is used, not the figures of about $1 billion from IChemE and the press. | Those figures mix damage and lost production in one amount. |  |  |
| Operator business losses to 2013 | The operator's forecast is adopted. | No measured figure was found. The $3 billion often quoted was an early press forecast. |  |  |
| Operator business losses to 2013 | Half is a loss to society. | Other plants supplied the grid at higher cost. |  |  |
| the whole record | Lost aluminium output is left out. | It was not measured. |  |  |

## Lives and injuries

Deaths: 75 / 75 / 75 (low / central / high). official

Serious injuries: 0 / not known / 13 (low / central / high). 13 people were injured (Russian press). How many were in hospital is not known.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Lost aluminium output is not measured. The often quoted $3 billion was an early press forecast.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [IChemE Loss Prevention Bulletin 228](https://www.icheme.org/media/2314/lpb228_pg4.pdf) | direct_damage | USD 1,000,000,000 (2010) | Damage to plant and equipment and production disruption, lower bound |
| [The Hindu](https://www.thehindu.com/opinion/lead/Lessons-from-a-deadly-catastrophe/article16881528.ece) | total_economic | USD 3,000,000,000 (2009) | Early press forecast of total loss to the economy |
| [International Water Power, November 2014](https://www.waterpowermagazine.com/news/sayano-shushenskaya-restoration-complete-4438488) | direct_damage | RUB 41,000,000,000 (2014) | Full rebuilding with all ten units new. Nothing deducted for age. |
