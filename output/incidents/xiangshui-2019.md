# Xiangshui chemical plant explosion

`xiangshui-2019` · industrial · started 2019-03-21 · confidence low

Illegally stored nitrated waste self-ignited and exploded.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $361M | $685M | $1.01B |
| Loss to society | $361M | $685M | $1.01B |
| Loss to those harmed, lives and injuries priced | $537M | $1.33B | $3.07B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Damage to the chemical park: property_damage | 361.4 | 685.0 | 1,007.4 | 1 | calculated |
| 2 | Lost output of the closed park: business_interruption | not measured | not measured | not measured | 0.5 |  |

### 1. Damage to the chemical park

Low is the official direct loss of 1.986bn yuan ($287M). High is Marsh's original loss of $800M. Central is their mean, by the general rule for two figures that differ by less than three times. Neither source shows how it valued the plants.

| | Formula | Gives | Stored, USD of 2019 |
|---|---|---|---|
| low | `official_loss/fx("CNY",2019)` | 287,476,740 | 287,000,000 |
| central | `mean(official_loss/fx("CNY",2019), property_marsh)` | 543,738,370 | 544,000,000 |
| high | `property_marsh` | 800,000,000 | 800,000,000 |

To 2025 US dollars: multiply by 1.2593 (US consumer prices).

### 2. Lost output of the closed park

The whole chemical park was closed for good. Lost output and staff costs were not measured in what we read.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `official_loss` | 1,986,000,000 | CNY | [Ministry of Emergency Management of China, investigation report, November 2019](http://www.mem.gov.cn/xw/bndt/201911/t20191115_340724.shtml) “直接经济损失19.86亿元” Official direct loss. |
| `property_marsh` | 800,000,000 | USD | [Marsh, 100 Largest Losses in the Hydrocarbon Industry, 29th edition](https://assets-usa.mkt.dynamics.com/f8e4c16b-724b-4dd9-ab8b-d4814f7b9f23/digitalassets/docs/a78dd833-1329-f111-8342-7c1e5246c77a) “The actual property damage loss as quantified at the time of occurrence” Original loss value in US dollars of 2019. Covers property, debris removal and clean-up. Leaves out lost trade, injuries and liability. The quote is the definition of the column; the amount stands in the table entry for this accident. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Damage to the chemical park | Central value is the mean of the two figures | Neither source shows how it valued the plants. They differ by a factor of 2.8, and the general rule takes the mean below three. | Use the official figure | −$323M |
| Lost output of the closed park | Leave blank the lost output | The whole park was closed for good, but lost output and staff costs were not measured in what was read. |  |  |

## Lives and injuries

Deaths: 78 / 78 / 78 (low / central / high). Ministry of Emergency Management

Serious injuries: 76 / 640 / 640 (low / central / high). 640 in hospital, of whom 76 were severely injured (Ministry of Emergency Management report).

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The official direct loss (about 2bn yuan) and Marsh's property figure ($800M) differ by a factor of 2.8. Neither shows how the plants were valued. The central value is their mean.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [China Ministry of Emergency Management report](http://www.mem.gov.cn/xw/bndt/201911/t20191115_340724.shtml) | direct_damage | CNY 1,986,000,000 (2019) | Official direct loss |
| [Marsh, 100 Largest Losses in the Hydrocarbon Industry, 29th edition](https://assets-usa.mkt.dynamics.com/f8e4c16b-724b-4dd9-ab8b-d4814f7b9f23/digitalassets/docs/a78dd833-1329-f111-8342-7c1e5246c77a) | direct_damage | USD 969,000,000 (2025) | Property damage, debris removal and clean-up only; original loss US$800M; excludes business interruption, deaths, liability |
