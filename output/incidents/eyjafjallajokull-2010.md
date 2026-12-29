# Eyjafjallajökull ash airspace closure

`eyjafjallajokull-2010` · transport · started 2010-04-15 · confidence medium

Ash led regulators to close much of European airspace; about 100,000 flights cancelled.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $2.21B | $6.94B | $7.38B |
| Loss to society | $2.21B | $6.94B | $7.38B |
| Loss to those harmed, lives and injuries priced | $2.21B | $6.94B | $7.38B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Lost world output: output_loss | 2,214.6 | 6,939.2 | 7,382.1 | 1 | adopted |

### 1. Lost world output

Loss of world output in the first week, $4.7B (Oxford Economics 2010). It includes airlines, airports, visitor spending and lost working time, and is already net of trips that were postponed or diverted and of spending by stranded passengers. High is its figure up to 24 May. Low is the direct part alone.

| | Formula | Gives | Stored, USD of 2010 |
|---|---|---|---|
| low | `direct_part` | 1,500,000,000 | 1,500,000,000 |
| central | `first_week` | 4,700,000,000 | 4,700,000,000 |
| high | `to_24_may` | 5,000,000,000 | 5,000,000,000 |

To 2025 US dollars: multiply by 1.4764 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `direct_part` | 1,500,000,000 | USD | [Oxford Economics for Airbus 2010](https://controverses.minesparis.psl.eu/public/promo10/promo10_G11/data/documents/Volcanic-Update.pdf) “Direct - Air Transport” The table gives $1,487,282,277 and the chart $1,500M. |
| `first_week` | 4,700,000,000 | USD | [Oxford Economics for Airbus 2010](https://controverses.minesparis.psl.eu/public/promo10/promo10_G11/data/documents/Volcanic-Update.pdf) “The total impact on global GDP caused by the first week's disruption amounts to approximately US$4.7 billion” |
| `to_24_may` | 5,000,000,000 | USD | [Oxford Economics for Airbus 2010](https://controverses.minesparis.psl.eu/public/promo10/promo10_G11/data/documents/Volcanic-Update.pdf) “bringing the total cost to US$5.0 billion lost GDP through 24 May, 2010” |
| `net_revenue` | 3,800,000,000 | USD | [Oxford Economics for Airbus 2010](https://controverses.minesparis.psl.eu/public/promo10/promo10_G11/data/documents/Volcanic-Update.pdf) “airlines and destinations lost US$3.8 billion in net revenue” After trips that were postponed or replaced. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Lost world output | One study is used for the whole loss. | It covers airlines, airports, visitor spending and lost working time together, and it is already net of trips that were postponed or replaced. | Use the net loss of revenue of airlines and destinations. | −$1.33B |
| Lost world output | The first week is the central value and the period to 24 May the high one. | No reason on record. | Use the longer period. | +$443M |
| Lost world output | The study includes the effect of lower consumer spending further on. | The central value is adopted as published. The low case takes only the direct part. | Take only the direct part. | −$4.72B |
| Lost world output | The $1.7B of the airline association IATA is not added. | It is gross airline revenue and is inside the study. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). Flights were cancelled and no aircraft crashed.

Serious injuries: 0 / 0 / 0 (low / central / high). Flights were cancelled and no aircraft crashed.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The estimate of lost world output already allows for trips that were postponed or replaced. Airline revenue of $1.7B is inside it.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [IATA](https://www.iata.org/en/iata-repository/publications/economic-reports/impact-of-ash-plume) | business_interruption | USD 1,700,000,000 (2010) | Airline scheduled revenue, gross. |
| [Oxford Economics](https://controverses.minesparis.psl.eu/public/promo10/promo10_G11/data/documents/Volcanic-Update.pdf) | gdp_output | USD 4,700,000,000 (2010) | First week global GDP effect, $5.0B through May 24. |
