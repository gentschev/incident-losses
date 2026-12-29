# Davis-Besse reactor head corrosion

`davis-besse-2002` · energy_nuclear · started 2002-03-05 · confidence medium

Boric acid ate almost through the reactor vessel head, undetected because inspections were deferred; the plant was offline about two years.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $1.02B | $1.02B | $1.02B |
| Loss to society | $1.02B | $1.02B | $1.02B |
| Loss to those harmed, lives and injuries priced | $1.02B | $1.02B | $1.02B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Repairs and a new vessel head: property_damage | 511.3 | 511.3 | 511.3 | 1 | adjusted |
| 2 | Replacement power: business_interruption | 511.3 | 511.3 | 511.3 | 1 | adjusted |

### 1. Repairs and a new vessel head

Half of the $600M for repairs and replacement power (Los Angeles Times). It includes a replacement vessel head. A later report gives the same split, $300M for the head and $300M for power. The outage is over and the cost is final, so low and high are equal to central.

| | Formula | Gives | Stored, USD of 2004 |
|---|---|---|---|
| low | `total_cost * repair_share` | 300,000,000 | 300,000,000 |
| central | `total_cost * repair_share` | 300,000,000 | 300,000,000 |
| high | `total_cost * repair_share` | 300,000,000 | 300,000,000 |

To 2025 US dollars: multiply by 1.7045 (US consumer prices).

### 2. Replacement power

Half of the $600M for repairs and replacement power (Los Angeles Times); a later report gives the same split. The outage is over and the cost is final, so low and high are equal to central. Share 1: this is extra fuel and purchased power, so it is a cost to society.

| | Formula | Gives | Stored, USD of 2004 |
|---|---|---|---|
| low | `total_cost * (1 - repair_share)` | 300,000,000 | 300,000,000 |
| central | `total_cost * (1 - repair_share)` | 300,000,000 | 300,000,000 |
| high | `total_cost * (1 - repair_share)` | 300,000,000 | 300,000,000 |

To 2025 US dollars: multiply by 1.7045 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `total_cost` | 600,000,000 | USD | [Los Angeles Times, March 2004](https://www.latimes.com/archives/la-xpm-2004-mar-09-na-nuke9-story.html) “about $600 million for repairs and replacement power” |
| `repair_share` | 0.5 | share | **Our judgement.** The split is ours. A later report gives the same one, $300 million for the vessel head and $300 million for power (nuclear-news.net, 18 October 2011). |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Replacement power | All of it is a loss to society. | It is extra fuel and purchased power. |  |  |
| the whole record | The accident that nearly happened has no price. | The record is a near miss. Only the real outage and repair are counted. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). none

Serious injuries: 0 / 0 / 0 (low / central / high). 0 because the kind of event rules it out: damage found while the reactor was shut down.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Recorded as near_miss with a real outage loss.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Los Angeles Times](https://www.latimes.com/archives/la-xpm-2004-mar-09-na-nuke9-story.html) | total_economic | USD 600,000,000 (2004) | Repairs and replacement power |
