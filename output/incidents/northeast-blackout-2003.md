# Northeast blackout

`northeast-blackout-2003` · power_infrastructure · started 2003-08-14 · confidence medium

An alarm-software bug and tree contacts cascaded to 61,800 MW lost and 50 million people without power.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $7B | $12.1B | $19B |
| Loss to society | $7B | $12.1B | $19B |
| Loss to those harmed, lives and injuries priced | $7.1B | $12.5B | $21B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Lost output, United States: output_loss | 7,000.4 | 11,200.6 | 17,500.9 | 1 | adopted |
| 2 | Lost output, Canada: output_loss | 0.0 | 885.7 | 1,499.0 | 1 | calculated |

### 1. Lost output, United States

United States: $6.4B (Anderson Economic Group 2003), within the official range of $4B to $10B (US-Canada task force 2004). Check: 918,800 MWh not delivered at $5,000 to $20,000 per MWh is $4.6B to $18B.

| | Formula | Gives | Stored, USD of 2003 |
|---|---|---|---|
| low | `task_force_low` | 4,000,000,000 | 4,000,000,000 |
| central | `anderson` | 6,400,000,000 | 6,400,000,000 |
| high | `task_force_high` | 10,000,000,000 | 10,000,000,000 |

To 2025 US dollars: multiply by 1.7501 (US consumer prices).

### 2. Lost output, Canada

Canada: gross domestic product fell 0.7 percent in August 2003 (Statistics Canada), and one month's product was about C$101B. Low is zero, if all of it was made up in later months. High is the standard range for our own calculation, because the monthly figure is a rounded estimate and firms also had losses that do not show in output. 18.9 million work hours were lost.

| | Formula | Gives | Stored, CAD of 2003 |
|---|---|---|---|
| low | `0` | 0 | 0 |
| central | `gdp_fall * gdp_2003 / 12` | 708,517,250 | 709,000,000 |
| high | `gdp_fall * gdp_2003 / 12 * range_estimate_high` | 1,204,479,325 | 1,200,000,000 |

To 2025 US dollars: divide by 1.401 CAD for a dollar, then multiply by 1.7501 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `task_force_low` | 4,000,000,000 | USD | [US-Canada Power System Outage Task Force, final report 2004](https://prod.nerc.com/globalassets/our-work/reports/event-reports/august_2003_blackout_final_report.pdf) “Estimates of total costs in the United States range between $4 billion and $10 billion” The task force took the range from other studies. |
| `task_force_high` | 10,000,000,000 | USD | [US-Canada Power System Outage Task Force, final report 2004](https://prod.nerc.com/globalassets/our-work/reports/event-reports/august_2003_blackout_final_report.pdf) “Estimates of total costs in the United States range between $4 billion and $10 billion” |
| `anderson` | 6,400,000,000 | USD | [Anderson Economic Group, August 2003](https://andersoneconomicgroup.com/Portals/0/upload/Doc544.pdf) “a loss of approximately $6.4 billion” Its own range is $4.5B to $8.2B. Lost earnings $4.2B, spoiled goods $0.4B to $0.9B, utilities $1B to $2B. |
| `gdp_fall` | 0.007 | share of one month | [Statistics Canada 2003](https://www150.statcan.gc.ca/n1/pub/75-001-x/01103/4096393-eng.html) “Gross domestic product plummeted 0.7%” August 2003. |
| `gdp_2003` | 1,214,601,000,000 | CAD a year | [Statistics Canada, Canadian economic accounts, fourth quarter 2003](https://www150.statcan.gc.ca/n1/pub/13-010-x/13-010-x2003004-eng.pdf) “Gross domestic product at market prices” Current prices, whole year 2003. C$101B a month. |

Standard values from `data/cost_model.toml`: `range_estimate_high` = 1.7.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Lost output, United States | The Anderson Economic Group figure is the central value. | It lies inside the official range and lists its parts. | Take the middle of the official range. | +$1.05B |
| Lost output, United States | The estimate of August 2003 is used although it was issued five days after the blackout and never updated. | No later study was found. The notes to the record say that the range rests on early estimates. | Use ICF Consulting, $7B to $10B, or the Department of Energy, $6B. | not worked out |
| Lost output, Canada | The fall of output in August counts in full in the central case and not at all in the low case. | Low allows for all of it being made up in later months. | Count half. | −$443M |

## Lives and injuries

Deaths: 46 / 90 / 138 (low / central / high). NYC excess mortality, Anderson and Bell 2012; NYC only

Serious injuries: not known (low / central / high). not sourced

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The range for the United States rests on early estimates that were never updated. The central total is about $12B in 2025 prices; with the lowest official figure it would be about $7B.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [US-Canada Task Force](https://prod.nerc.com/globalassets/our-work/reports/event-reports/august_2003_blackout_final_report.pdf) | total_economic | USD 7,000,000,000 (2003) | US only; rests on ELCON's review of others. |
| [ICF Consulting](https://www.solarstorms.org/ICFBlackout2003.pdf) | total_economic | USD 8,500,000,000 (2003) | Willingness-to-pay at 80-120x retail price on 918,800 MWh (our sum of its phases), so VoLL $7,400-11,200/MWh. Table shows $6.8-10.3B. |
| [Anderson Economic Group](https://andersoneconomicgroup.com/Portals/0/upload/Doc544.pdf) | total_economic | USD 6,400,000,000 (2003) | Lost earnings $4.2B (with 1.2 multiplier), spoilage $0.4-0.9B, government under $0.1B, utilities $1-2B. Issued five days after and never updated. |
| [DOE as quoted by ELCON](https://www.nrc.gov/docs/ML1113/ML111300584.pdf) | total_economic | USD 6,000,000,000 (2003) | DOE figure; method not shown in the excerpt. |
