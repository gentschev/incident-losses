# Chernobyl reactor explosion

`chernobyl-1986` · energy_nuclear · started 1986-04-26 · confidence low

Reactor 4 exploded during a test, contaminating large areas of Ukraine, Belarus and Russia and forcing long-term relocation.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $67.5B | $126B | $234B |
| Loss to society | $67.5B | $126B | $234B |
| Loss to those harmed, lives and injuries priced | $67.6B | $135B | $614B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Lost property and first years of clean-up, 1986 to 1989: property_damage | 3,248.1 | 18,602.9 | 18,602.9 | 1 | adopted |
| 2 | Clean-up and resettlement after 1990: response_cleanup | 14,133.5 | 23,635.6 | 40,084.8 | 1 | calculated |
| 3 | Land not used and power not made: output_loss | 50,145.9 | 83,523.2 | 175,670.3 | 1 | adjusted |
| 4 | Social payments to people affected: death_injury_compensation (beside the loss, not added) | 18,525.2 | 22,996.8 | 28,905.8 | 0 | calculated |
| 5 | Treatment of the sick: health_care | not measured | not measured | not measured | 1 |  |

### 1. Lost property and first years of clean-up, 1986 to 1989

Direct losses and outlays of the Soviet Union in 1986 to 1989, $12.6B (national report of Ukraine, in the review by Samet and Seo, 2016). It covers lost property and the first years of clean-up and resettlement. Low is Ukraine's material losses alone. Soviet prices make the dollar value uncertain.

| | Formula | Gives | Stored, USD of 2010 |
|---|---|---|---|
| low | `ukraine_losses_in_zone + ukraine_losses_outside` | 2,226,000,000 | 2,200,000,000 |
| central | `soviet_losses` | 12,600,000,000 | 12,600,000,000 |
| high | `soviet_losses` | 12,600,000,000 | 12,600,000,000 |

To 2025 US dollars: multiply by 1.4764 (US consumer prices).

### 2. Clean-up and resettlement after 1990

Spending after 1990 without payments to people. Belarus: $13B in 1991 to 2003, of which 28 percent was compensation, leaves $9.4B. Ukraine: $5.4B in 1992 to 2000 less $3.45B of social protection leaves $1.95B, plus $42.5M a year for 2001 to 2015, the level of 2000. Shelter and new confinement: about $2.0B. Russia: $3.8B in 1992 to 1998 less about $3.0B of compensation leaves $0.8B. All from the review by Samet and Seo (2016). For Ukraine the budget figures of the United Nations agencies are used, because they start in 1992. The national report gives $23.2B, but it starts in 1986 and repeats the Soviet spending in the first row. Low and high are the standard range.

| | Formula | Gives | Stored, USD of 2006 |
|---|---|---|---|
| low | `(belarus_spending * (1 - belarus_payments_share) + ukraine_spending - ukraine_payments + ukraine_other_2000 * years_after_2000 + new_shelter + russia_spending - russia_payments) * range_estimate_low` | 8,854,140,000 | 8,850,000,000 |
| central | `belarus_spending * (1 - belarus_payments_share) + ukraine_spending - ukraine_payments + ukraine_other_2000 * years_after_2000 + new_shelter + russia_spending - russia_payments` | 14,756,900,000 | 14,800,000,000 |
| high | `(belarus_spending * (1 - belarus_payments_share) + ukraine_spending - ukraine_payments + ukraine_other_2000 * years_after_2000 + new_shelter + russia_spending - russia_payments) * range_estimate_high` | 25,086,730,000 | 25,100,000,000 |

To 2025 US dollars: multiply by 1.5970 (US consumer prices).

### 3. Land not used and power not made

Ukraine's own figures for 30 years: $68.4B for farm land, forest and water not used and $28.1B for power not made. These are output values. The standard 40 percent margin leaves $38.6B. Belarus gives $13.7B of lost profit. Ukraine's $67.3B for its ban on new reactors is a later policy and is left out. Low is the standard range and allows for poor land and for the fall in farm output after 1991. High takes the three published values in full.

| | Formula | Gives | Stored, USD of 2006 |
|---|---|---|---|
| low | `((ukraine_land + ukraine_power) * margin_other + belarus_profit) * range_estimate_low` | 31,360,800,000 | 31,400,000,000 |
| central | `(ukraine_land + ukraine_power) * margin_other + belarus_profit` | 52,268,000,000 | 52,300,000,000 |
| high | `ukraine_land + ukraine_power + belarus_profit` | 110,120,000,000 | 110,000,000,000 |

To 2025 US dollars: multiply by 1.5970 (US consumer prices).

### 4. Social payments to people affected

Social payments to people affected: Ukraine $3.45B in 1992 to 2000 and then $290M a year to 2015, the level of 2000; Russia about $3.0B in 1992 to 1998; Belarus about $3.6B in 1991 to 2003. Later years in Russia and Belarus are not included. Low and high are the standard range for budget figures.

| | Formula | Gives | Stored, USD of 2006 |
|---|---|---|---|
| low | `(ukraine_payments + ukraine_payments_2000 * years_after_2000 + russia_payments + belarus_spending * belarus_payments_share) * range_reported_low` | 11,552,480,000 | 11,600,000,000 |
| central | `ukraine_payments + ukraine_payments_2000 * years_after_2000 + russia_payments + belarus_spending * belarus_payments_share` | 14,440,600,000 | 14,400,000,000 |
| high | `(ukraine_payments + ukraine_payments_2000 * years_after_2000 + russia_payments + belarus_spending * belarus_payments_share) * range_reported_high` | 18,050,750,000 | 18,100,000,000 |

To 2025 US dollars: multiply by 1.5970 (US consumer prices).

### 5. Treatment of the sick

Treatment of thyroid cancer and other illness. National totals mix it with general health spending (Belarus gives $93B), so no figure is used.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `soviet_losses` | 12,600,000,000 | USD | [Samet and Seo, review for Green Cross, 2016](https://www.greencross.ch/wp-content/uploads/uploads/media/2016_chernobyl_costs_report.pdf) “Total direct losses and expenses \| 1986-1989 \| Soviet Union \| $12.6 billion” National report of Ukraine, from figures of the Soviet finance ministry. Soviet prices make the dollar value uncertain. |
| `ukraine_losses_in_zone` | 1,385,000,000 | USD | [Samet and Seo, review for Green Cross, 2016](https://www.greencross.ch/wp-content/uploads/uploads/media/2016_chernobyl_costs_report.pdf) “Direct losses in exclusion zone \| 1986 \| Ukraine \| $1.385 billion” |
| `ukraine_losses_outside` | 841,000,000 | USD | [Samet and Seo, review for Green Cross, 2016](https://www.greencross.ch/wp-content/uploads/uploads/media/2016_chernobyl_costs_report.pdf) “Total direct loss outside exclusion zone \| Evaluated in 1986 \| Ukraine \| $0.841 billion” |
| `belarus_spending` | 13,000,000,000 | USD | [Samet and Seo, review for Green Cross, 2016](https://www.greencross.ch/wp-content/uploads/uploads/media/2016_chernobyl_costs_report.pdf) “Total spending \| 1991-2003 \| Belarus \| $13 billion” From the Chernobyl Forum: over $13 billion. |
| `belarus_payments_share` | 0.28 | share | [Samet and Seo, review for Green Cross, 2016](https://www.greencross.ch/wp-content/uploads/uploads/media/2016_chernobyl_costs_report.pdf) “percentage of expenditure as of 1995: improving living conditions (58.7), resettlement (10.6), compensation (28)” One year, 1995, applied to 1991 to 2003. |
| `ukraine_spending` | 5,400,000,000 | USD | [Samet and Seo, review for Green Cross, 2016](https://www.greencross.ch/wp-content/uploads/uploads/media/2016_chernobyl_costs_report.pdf) “Budget expenditures \| 1992-2000 \| Ukraine \| $5.4 billion” From UN agencies, 2002. It starts after the Soviet period, so it does not repeat the first row. |
| `ukraine_payments` | 3,450,600,000 | USD | [Samet and Seo, review for Green Cross, 2016](https://www.greencross.ch/wp-content/uploads/uploads/media/2016_chernobyl_costs_report.pdf) “Budget expenditures: Ukraine – 1992-2000 \| Social protection \| $3450.6 million” |
| `new_shelter` | 2,010,000,000 | USD | [Samet and Seo, review for Green Cross, 2016](https://www.greencross.ch/wp-content/uploads/uploads/media/2016_chernobyl_costs_report.pdf) “2.01 billion USD \| Ukraine \| Current estimated costs of the Shelter Implementation Plan” From the European Bank for Reconstruction and Development. Includes the new confinement. A later estimate is $2B to $3B. |
| `russia_spending` | 3,800,000,000 | USD | [Samet and Seo, review for Green Cross, 2016](https://www.greencross.ch/wp-content/uploads/uploads/media/2016_chernobyl_costs_report.pdf) “3.8 billion USD \| Russia \| Costs between 1992 and 1998” |
| `russia_payments` | 3,000,000,000 | USD | [Samet and Seo, review for Green Cross, 2016](https://www.greencross.ch/wp-content/uploads/uploads/media/2016_chernobyl_costs_report.pdf) “Costs between 1992 and 1998 (of sum, 3 billion USD used as compensation to victims and helpers)” |
| `ukraine_land` | 68,370,000,000 | USD | [Samet and Seo, review for Green Cross, 2016](https://www.greencross.ch/wp-content/uploads/uploads/media/2016_chernobyl_costs_report.pdf) “Misuse of agricultural lands, water, and forestry resources \| $68.37 billion” Thirty years to 2015. Output value. |
| `ukraine_power` | 28,050,000,000 | USD | [Samet and Seo, review for Green Cross, 2016](https://www.greencross.ch/wp-content/uploads/uploads/media/2016_chernobyl_costs_report.pdf) “Value of the deficiency of electrical energy production \| $28.05 billion” Thirty years to 2015. Output value. |
| `belarus_profit` | 13,700,000,000 | USD | [Samet and Seo, review for Green Cross, 2016](https://www.greencross.ch/wp-content/uploads/uploads/media/2016_chernobyl_costs_report.pdf) “Loss of profit \| $13.7 billion” 1986 to 2015. Already a profit, so it is not cut. |
| `ukraine_other_2000` | 42,500,000 | USD a year | [Samet and Seo, review for Green Cross, 2016](https://www.greencross.ch/wp-content/uploads/uploads/media/2016_chernobyl_costs_report.pdf) “Expenditures: Ukraine – 2000 \| Social protection \| $290 million \| Special healthcare to affected population \| $6.4 million” Everything except social protection in the budget of 2000: health care, research, radiation control, resettlement and work in the exclusion zone. |
| `ukraine_payments_2000` | 290,000,000 | USD a year | [Samet and Seo, review for Green Cross, 2016](https://www.greencross.ch/wp-content/uploads/uploads/media/2016_chernobyl_costs_report.pdf) “Expenditures: Ukraine – 2000 \| Social protection \| $290 million” |
| `years_after_2000` | 15 | years | **Our judgement.** 2001 to 2015, the end of the period in the national reports. Spending is taken to stay at the level of 2000, because no later budget was found. |
| `ukraine_national_total` | 23,234,000,000 | USD | [Samet and Seo, review for Green Cross, 2016](https://www.greencross.ch/wp-content/uploads/uploads/media/2016_chernobyl_costs_report.pdf) “Costs of eliminating consequences \| 1986-1997 \| Ukraine \| $23 billion” National report of Ukraine, 2006. The lines add up to $23.2B. They start in 1986, so they repeat the Soviet spending of the first row. |
| `ukraine_national_payments` | 9,048,000,000 | USD | [Samet and Seo, review for Green Cross, 2016](https://www.greencross.ch/wp-content/uploads/uploads/media/2016_chernobyl_costs_report.pdf) “Social protection of people \| $9048.01 million” Part of that total. |

Standard values from `data/cost_model.toml`: `margin_other` = 0.4, `range_estimate_high` = 1.7, `range_estimate_low` = 0.6, `range_reported_high` = 1.25, `range_reported_low` = 0.8.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Land not used and power not made | The national figures are cut to 40 percent. | They are output values, and only the margin is lost. | Take the published values in full. | +$92.3B |
| Land not used and power not made | Ukraine's $67.3B for its ban on new reactors is left out. | It is a later policy. |  |  |
| Clean-up and resettlement after 1990 | For Ukraine the United Nations budget figure is used and not the larger national count. | The national count starts in 1986, so $12.6B of Soviet spending would partly be counted twice. The United Nations figure starts in 1992. | Use the national count without payments to people. It repeats part of the first row. *Disputed:* A reviewer would ask for the spending of 1990 and 1991, which neither row covers. | +$19.5B |
| Social payments to people affected | Shown beside the loss. | They are payments to people for harm and go from one budget to another. |  |  |
| the whole record | The national totals ($235B for Belarus, $180B to $198B for Ukraine) are not used. | They are political estimates with transfers inside. The Belarus total is far above its recorded spending of about $13B. |  |  |
| Treatment of the sick | Not measured. | National totals mix it with general health spending. |  |  |

## Lives and injuries

Deaths: 31 / 4000 / 60000 (low / central / high). low: acute/early deaths about 30-50; central: Chernobyl Forum projection of up to 4,000 eventual cancer deaths in the most exposed; high: TORCH report 30,000-60,000. Other projections reach 93,000. Most projected deaths are late cancers, so fewer life-years are lost per death

Serious injuries: not known (low / central / high). not sourced

Priced at 15 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The national totals ($235B for Belarus, about $180B to $198B for Ukraine) are political estimates with transfers inside. Do not add them to the components. About two thirds of our total is lost output, taken from national figures and cut to value added; with the low value of that part the total falls below $100B. Our total is close to the 1991 range of the International Institute for Applied Systems Analysis ($50B to $100B then, about $118B to $236B now).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [IAEA Chernobyl Forum](https://www.iaea.org/sites/default/files/chernobyl.pdf) | total_economic | USD 235,000,000,000 (2001) | Belarus government estimate of its own losses over 30 years; includes social benefits and lost output |
| [Samet and Seo review (Green Cross), citing Ukraine national report](https://www.greencross.ch/wp-content/uploads/uploads/media/2016_chernobyl_costs_report.pdf) | total_economic | USD 198,000,000,000 (2010) | Ukraine only, about 25 years; mostly indirect (land use and forgone electricity) |
| [IIASA (1991)](https://pure.iiasa.ac.at/id/eprint/3478/1/XB-91-003.pdf) | total_economic | USD 50,000,000,000 to 100,000,000,000 (1991) | Early expert range for total cost |
| [Sovacool/Wheatley/Sornette nuclear events data set (GitHub mirror)](https://raw.githubusercontent.com/Vatshayan/Nuclear-Power-Plant-Accident-/master/C_id_35_NuclearPowerAccidents2016%20(1).csv) | total_economic | USD 259,336,000,000 (2013) | CSV cost column in millions of 2013 USD; fatalities column 4056. The authors add US$6M per fatality (inference checked on Chernobyl: 259,336 minus 4,056 x 6 = 235,000, the Belarus figure) |
| [Samet and Seo review, citing the Soviet Union in Ukraine national report](https://www.greencross.ch/wp-content/uploads/uploads/media/2016_chernobyl_costs_report.pdf) | direct_damage | USD 12,600,000,000 (2010) | Direct losses and outlays of the Soviet Union, 1986 to 1989. Price year assumed. |
| [Samet and Seo review, citing Ukraine national report (land not used)](https://www.greencross.ch/wp-content/uploads/uploads/media/2016_chernobyl_costs_report.pdf) | gdp_output | USD 68,370,000,000 (2006) | Ukraine, 30 years to 2015. Output value, not value added. Price year assumed. The same table has $28.05B for power not made. |
