# South Africa load-shedding (2023 annual)

`south-africa-loadshedding-2023` · power_infrastructure · started 2023-01-01 · confidence medium

Planned rolling cuts from generation failures; record 16.6 TWh shed in 2023. One record for one year.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $6.01B | $6.41B | $10.9B |
| Loss to society | $6.01B | $6.41B | $10.9B |
| Loss to those harmed, lives and injuries priced | $6.01B | $6.41B | $10.9B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Lost national output: output_loss | 6,013.0 | 6,413.9 | 10,880.7 | 1 | adopted |

### 1. Lost national output

South African Reserve Bank: load-shedding took 1.5 to 1.8 points off growth in 2023, R105 billion to R125 billion; its central figure is R112 billion. A model compares output with and without the cuts, so firms' adaptation is included. High is the standard for an estimate, 1.7 times. It passes the top of the bank's range because output does not show some costs, such as generators and their fuel.

| | Formula | Gives | Stored, ZAR of 2023 |
|---|---|---|---|
| low | `sarb_low` | 105,000,000,000 | 105,000,000,000 |
| central | `sarb_central` | 112,000,000,000 | 112,000,000,000 |
| high | `sarb_central * range_estimate_high` | 190,400,000,000 | 190,000,000,000 |

To 2025 US dollars: divide by 18.45 ZAR for a dollar, then multiply by 1.0566 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `sarb_low` | 105,000,000,000 | ZAR | [South African Reserve Bank, 2023](https://www.resbank.co.za/content/dam/sarb/publications/occasional-bulletin-of-economic-notes/2023/reflections-on-load-shedding-and-potential-gdp-june-2023.pdf) Lower end, 1.5 points off growth on about R6.97 trillion of GDP (our conversion). |
| `sarb_central` | 112,000,000,000 | ZAR | [South African Reserve Bank, 2023](https://www.resbank.co.za/content/dam/sarb/publications/occasional-bulletin-of-economic-notes/2023/reflections-on-load-shedding-and-potential-gdp-june-2023.pdf) The bank's central figure. |

Standard values from `data/cost_model.toml`: `range_estimate_high` = 1.7.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Lost national output | The Reserve Bank's model estimate is used, not energy shed times a value of lost load. | Energy times value of lost load gives R1.25 trillion, implausible against GDP, because firms adapt to scheduled cuts. |  |  |
| the whole record | All of it is a loss to society. | It is a shortfall in national output. |  |  |
| the whole record | A year of cuts is one record and is not counted in the distribution. | It is a chronic yearly total, not an event. |  |  |

## Lives and injuries

Deaths: not known (low / central / high). not sourced

Serious injuries: not known (low / central / high). not sourced

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

VoLL times energy gives $80-330B and R1.25T, which is implausible against GDP: firms adapt to scheduled cuts. 'misconduct' stands for chronic mismanagement. Chronic annual aggregate, not an event.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [FTI Consulting (CSIR data)](https://www.fticonsulting.com/insights/articles/out-darkness-lasting-economic-costs-load-shedding) | total_economic | ZAR 1,250,000,000,000 (2023) | CSIR R116,570/MWh times energy shed; 18% of GDP. |
| [South African Reserve Bank](https://www.resbank.co.za/content/dam/sarb/publications/occasional-bulletin-of-economic-notes/2023/reflections-on-load-shedding-and-potential-gdp-june-2023.pdf) | gdp_output | ZAR 112,000,000,000 (2023) | GDP growth effect; 2023 view 1.5-1.8 points of R6.97T nominal GDP (Stats SA), derived by us. |
