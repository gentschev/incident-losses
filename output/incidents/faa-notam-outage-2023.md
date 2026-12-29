# FAA NOTAM system outage

`faa-notam-outage-2023` · software_it · started 2023-01-11 · confidence low

A file replacement error corrupted the NOTAM database and caused a nationwide ground stop.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $52.8M | $106M | $211M |
| Loss to society | $52.8M | $106M | $211M |
| Loss to those harmed, lives and injuries priced | $52.8M | $106M | $211M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Airlines' delay and cancellation costs: business_interruption | 52.8 | 105.7 | 211.3 | 1 | calculated |
| 2 | Passengers' time: time_loss (beside the loss, not added) | not measured | not measured | not measured | not known |  |

### 1. Airlines' delay and cancellation costs

Airlines' costs. About 10,000 delayed flights at an assumed 60 minutes and $101 a minute (Airlines for America, 2022) are $61 million. About 1,300 cancelled flights at an assumed $30,000 are $39 million. Low is RAND's floor for cancellations alone. High doubles the central case for longer delays. Nobody else could carry the passengers, so the share is 1.

| | Formula | Gives | Stored, USD of 2023 |
|---|---|---|---|
| low | `rand_floor` | 50,000,000 | 50,000,000 |
| central | `delayed_flights * delay_minutes * cost_per_minute + cancelled_flights * cost_per_cancel` | 99,600,000 | 100,000,000 |
| high | `2 * (delayed_flights * delay_minutes * cost_per_minute + cancelled_flights * cost_per_cancel)` | 199,200,000 | 200,000,000 |

To 2025 US dollars: multiply by 1.0566 (US consumer prices).

### 2. Passengers' time

Passengers' time on about 10,000 delayed and 1,300 cancelled flights. Not compiled.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `rand_floor` | 50,000,000 | USD | [RAND commentary](https://www.rand.org/pubs/commentary/2023/01/grounded-the-faa-alert-system-failure-could-be-a-wake.html) “could exceed $50 million from flight cancellations alone” |
| `delayed_flights` | 10,000 | flights | Press counts at the time, as in the basis (no link kept) No link recorded. |
| `cancelled_flights` | 1,300 | flights | Press counts at the time, as in the basis (no link kept) No link recorded. |
| `delay_minutes` | 60 | minutes | **Our judgement.** Assumed average delay. The stop lasted about an hour and a half. |
| `cost_per_minute` | 101 | USD a minute | Airlines for America, 2022, as in the basis (no link kept) No link recorded. |
| `cost_per_cancel` | 30,000 | USD | **Our judgement.** Assumed. A third of the $100,000 used for a long-haul flight in the GPS rollover record, because most of these flights were domestic. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Airlines' delay and cancellation costs | The cost is built from flight counts at unit costs. | No airline or agency published a total. RAND gives only a floor for cancellations. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in sources opened.

Serious injuries: 0 / 0 / 0 (low / central / high). None reported in sources opened.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [RAND commentary](https://www.rand.org/pubs/commentary/2023/01/grounded-the-faa-alert-system-failure-could-be-a-wake.html) | business_interruption | USD 50,000,000 (2023) | Cancellations only; same-week rough comparison |
