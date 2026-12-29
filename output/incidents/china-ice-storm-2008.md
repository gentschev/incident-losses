# China winter storms and grid collapse

`china-ice-storm-2008` · natural · started 2008-01-10 · confidence low

Ice brought down 172,000 high-voltage pylons and cut power and transport across much of southern China at the new year holiday.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $23.9B | $32.6B | $55.5B |
| Loss to society | $23.9B | $32.6B | $55.5B |
| Loss to those harmed, lives and injuries priced | $24.2B | $33.3B | $57.4B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Direct losses in all sectors: property_damage | 23,907.9 | 32,634.0 | 55,519.8 | 1 | adopted |

### 1. Direct losses in all sectors

Final government count of direct losses in all sectors, 151.65bn yuan (Ministry of Civil Affairs, 24 February 2008). Low is the count of the same ministry to 12 February, 111.1bn, which left out industry, mines, schools and hospitals. The parts added later may be overstated, because they rest on reports of local governments. High is the standard range for a published estimate; the count has no indirect losses. Share 1: no lost trade is separated in the source.

| | Formula | Gives | Stored, CNY of 2008 |
|---|---|---|---|
| low | `loss_12_february` | 111,100,000,000 | 111,100,000,000 |
| central | `loss_ministry` | 151,650,000,000 | 151,650,000,000 |
| high | `loss_ministry*range_estimate_high` | 257,805,000,000 | 258,000,000,000 |

To 2025 US dollars: divide by 6.949 CNY for a dollar, then multiply by 1.4953 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `loss_ministry` | 151,650,000,000 | CNY | [Chronicles of Modern China, 2008 Southern China Snowstorms](https://www.cmcarchive.org/events/southern-china-snowstorms-2008) “and direct economic losses of 151.65 billion yuan” Final figure of the Ministry of Civil Affairs, 24 February 2008. A World Bank report gives 151.7 billion, and Xinhua rounds it to 150 billion. |
| `loss_12_february` | 111,100,000,000 | CNY | [Xinhua, 13 February 2008, via ReliefWeb](https://reliefweb.int/report/china/harsh-winter-storms-kill-107-people-china) “direct economic loss was estimated at 111.1 billion yuan” Count to 12 February by the same ministry. It left out industry, mines, schools and hospitals (Chronicles of Modern China). |

Standard values from `data/cost_model.toml`: `range_estimate_high` = 1.7.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Direct losses in all sectors | Count all of it as a loss to society | The source does not separate lost trade from damage. | Take off the part that is lost trade made up later | not worked out |
| Direct losses in all sectors | Count the whole storm, not only the failure of the grid | The source gives one total for all sectors. The grid operator put its own losses from this storm and the May earthquake together at 22.5 billion yuan. | Count only the losses that followed from the power failure | not worked out |
| the whole record | Record no indirect losses | No reason on record. The source covers direct losses only. |  |  |
| Direct losses in all sectors | Accept the final government count for the central value | It is an official figure. No independent estimate is in the record. | Use the count to 12 February | −$8.73B |

## Lives and injuries

Deaths: 129 / 129 / 133 (low / central / high). Chinese government figures as reported by Baidu Baike

Serious injuries: not known (low / central / high). not sourced

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Farm and transport losses are inside; the grid operator put its own losses from the storm and the May earthquake together at 22.5 billion yuan.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Xinhua, via China Daily](http://www.chinadaily.com.cn/china/2008-03/09/content_6520007.htm) | direct_damage | CNY 150,000,000,000 (2008) | Direct loss, all sectors. No method given |
