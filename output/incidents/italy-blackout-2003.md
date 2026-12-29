# Italy blackout

`italy-blackout-2003` · power_infrastructure · started 2003-09-28 · confidence medium

A tree flashover on a Swiss line cascaded into a national blackout on a Sunday night.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $243M | $1.27B | $1.62B |
| Loss to society | $243M | $1.27B | $1.62B |
| Loss to those harmed, lives and injuries priced | $243M | $1.28B | $1.67B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Lost output of firms: output_loss | 243.5 | 1,267.0 | 1,615.4 | 1 | adopted |
| 2 | Household inconvenience, shown beside: time_loss (beside the loss, not added) | 308.8 | 512.7 | 873.0 | 1 | adjusted |

### 1. Lost output of firms

The Italian expert board gave EUR 640 million, an assumed value for each unit of power that firms and public bodies did not get. It leaves households out. Low is the input-output model of the European Commission's Joint Research Centre, which counts output only. High is the EUR 897 million of Schmidthaler and Reichl for all economic sectors, also without households. They give no price year; their survey is from 2012, so we take the figure as 2012 euros and convert it. No study measured output.

| | Formula | Gives | Stored, EUR of 2003 |
|---|---|---|---|
| low | `jrc_output` | 123,000,000 | 123,000,000 |
| central | `board_total` | 640,000,000 | 640,000,000 |
| high | `firms_2003` | 816,315,601 | 816,000,000 |

To 2025 US dollars: divide by 0.884 EUR for a dollar, then multiply by 1.7501 (US consumer prices).

### 2. Household inconvenience, shown beside

What households would have paid to avoid this blackout, EUR 285 million in the survey model of Schmidthaler and Reichl. We take it as 2012 euros and convert it. It is an assumed value and is shown beside the loss. Low and high are the standard range for an estimate.

| | Formula | Gives | Stored, EUR of 2003 |
|---|---|---|---|
| low | `households_2003 * range_estimate_low` | 155,618,693 | 156,000,000 |
| central | `households_2003` | 259,364,489 | 259,000,000 |
| high | `households_2003 * range_estimate_high` | 440,919,631 | 441,000,000 |

To 2025 US dollars: divide by 0.884 EUR for a dollar, then multiply by 1.7501 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `board_total` | 640,000,000 | EUR | [Italian expert board (cited there)](https://link.springer.com/article/10.1007/s00450-014-0281-9) “approximately € 640 m in damages” The page says this figure "only takes into account non-households' damages", for 160 gigawatt-hours. |
| `jrc_output` | 123,000,000 | EUR | [JRC input-output model](https://www.iioa.org/conferences/20th/papers/files/903_20120516091_JonkerenIIOA2012SE-IIMmodel.pdf) “€81.79 million for the 11 CI industries and €123.17 million for all industries together” |
| `firms_schmidthaler` | 897,000,000 | EUR 2012 | [Schmidthaler and Reichl, 2014](https://link.springer.com/article/10.1007/s00450-014-0281-9) “The damage of all economic sectors in the affected regions of Italy was calculated at € 897 m” Agriculture, industry, services and public administration. The page gives no price year; the survey behind it is from 2012. |
| `households_schmidthaler` | 285,000,000 | EUR 2012 | [Schmidthaler and Reichl, 2014](https://link.springer.com/article/10.1007/s00450-014-0281-9) “Households' willingness to pay to avoid this specific power cut was assessed at € 285 m” The page gives no price year; the survey behind it is from 2012. |
| `firms_2003` | 816,315,601 | EUR | `firms_schmidthaler / fx("EUR", 2012) * cpi(2012, 2003) * fx("EUR", 2003)` The same in 2003 prices. |
| `households_2003` | 259,364,489 | EUR | `households_schmidthaler / fx("EUR", 2012) * cpi(2012, 2003) * fx("EUR", 2003)` The same in 2003 prices. |

Standard values from `data/cost_model.toml`: `range_estimate_high` = 1.7, `range_estimate_low` = 0.6.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Lost output of firms | The expert board's figure is counted in full. Households are shown beside the loss, from another study. | The page cited for the board says it covers the damages of non-households only. | Use Schmidthaler and Reichl's figure for all economic sectors. | +$349M |

## Lives and injuries

Deaths: 0 / 3 / 4 (low / central / high). unofficial reports (Royal Academy of Engineering 2014)

Serious injuries: not known (low / central / high). not sourced

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Schmidthaler and Reichl](https://link.springer.com/article/10.1007/s00450-014-0281-9) | total_economic | EUR 1,182,000,000 (2012) | Willingness-to-pay/VoLL model, 196 GWh including households. |
| [Italian expert board (cited there)](https://link.springer.com/article/10.1007/s00450-014-0281-9) | total_economic | EUR 640,000,000 (2003) | Non-households, 160 GWh. |
| [JRC input-output model](https://www.iioa.org/conferences/20th/papers/files/903_20120516091_JonkerenIIOA2012SE-IIMmodel.pdf) | gdp_output | EUR 123,000,000 (2003) | Inoperability input-output model. |
