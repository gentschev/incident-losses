# Modelled: 10-kiloton nuclear explosion at the Port of Long Beach (RAND)

`scenario-nuclear-port-attack-2006` · terrorism_cbrn · started 2006 · confidence low

A nuclear device hidden in a shipping container explodes in the port.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $862B | $1.44T | $2.44T |
| Loss to society | $862B | $1.44T | $2.44T |
| Loss to those harmed, lives and injuries priced | $987B | $1.74T | $3.29T |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Homes, commercial property and port: property_damage | 574,921.0 | 958,201.7 | 1,628,942.9 | 1 | adopted |
| 2 | Evacuation and relocation: relocation | 287,460.5 | 479,100.9 | 814,471.5 | 1 | adopted |
| 3 | Closed ports and lost trade: output_loss | not measured | not measured | not measured | not known |  |

### 1. Homes, commercial property and port

Homes $300B, commercial property $200B, port and surroundings $100B, as published. Low and high are the standard range for an estimate.

| | Formula | Gives | Stored, USD of 2006 |
|---|---|---|---|
| low | `(homes + commercial + port) * range_estimate_low` | 360,000,000,000 | 360,000,000,000 |
| central | `homes + commercial + port` | 600,000,000,000 | 600,000,000,000 |
| high | `(homes + commercial + port) * range_estimate_high` | 1,020,000,000,000 | 1,020,000,000,000 |

To 2025 US dollars: multiply by 1.5970 (US consumer prices).

### 2. Evacuation and relocation

Evacuation and relocation $300B, as published. Low and high are the standard range for an estimate.

| | Formula | Gives | Stored, USD of 2006 |
|---|---|---|---|
| low | `evacuation * range_estimate_low` | 180,000,000,000 | 180,000,000,000 |
| central | `evacuation` | 300,000,000,000 | 300,000,000,000 |
| high | `evacuation * range_estimate_high` | 510,000,000,000 | 510,000,000,000 |

To 2025 US dollars: multiply by 1.5970 (US consumer prices).

### 3. Closed ports and lost trade

Closed ports and lost trade across the United States for weeks. RAND names it and gives no figure. The earlier $500 billion was our own range.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `homes` | 300,000,000,000 | USD | [RAND TR-391, 2006, Table 2](https://www.rand.org/content/dam/rand/pubs/technical_reports/2006/RAND_TR391.pdf) “600,000 homes lost $300 billion” |
| `commercial` | 200,000,000,000 | USD | [RAND TR-391, 2006, Table 2](https://www.rand.org/content/dam/rand/pubs/technical_reports/2006/RAND_TR391.pdf) “1 billion commercial square footage lost $200 billion” |
| `port` | 100,000,000,000 | USD | [RAND TR-391, 2006, Table 2](https://www.rand.org/content/dam/rand/pubs/technical_reports/2006/RAND_TR391.pdf) “Port and surrounding infrastructure damage $100 billion” |
| `evacuation` | 300,000,000,000 | USD | [RAND TR-391, 2006, Table 2](https://www.rand.org/content/dam/rand/pubs/technical_reports/2006/RAND_TR391.pdf) “3 million people evacuated for three years $300 billion” |

Standard values from `data/cost_model.toml`: `range_estimate_high` = 1.7, `range_estimate_low` = 0.6.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Homes, commercial property and port | RAND's notional figures are adopted as published. | This is a modelled scenario and it is not counted in the statistics. |  |  |
| Closed ports and lost trade | Lost trade and output is left unmeasured. | RAND names it and gives no figure. |  |  |
| the whole record | RAND's $80 billion of workers' compensation and $20 billion for lives are left out. | They are insurance payments for deaths and injuries. |  |  |

## Lives and injuries

Deaths: not known / 60000 / not known (low / central / high). RAND scenario; another 150,000 people exposed to hazardous fallout.

Serious injuries: not known (low / central / high). Not given. RAND counts 150,000 people exposed to radiation, which is not the number badly hurt.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Conditional on the event. The report gives no probability.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [RAND TR-391](https://www.rand.org/content/dam/rand/pubs/technical_reports/2006/RAND_TR391.pdf) | total_economic | USD 1,000,000,000,000 (2006) | Early costs only, described as notional: homes $300B, evacuation $300B, commercial property $200B, port $100B, workers' compensation $80B, lives $20B (about $350,000 each, insurance payments). Mixes damage with insurance transfers. No long-run trade or output loss, which it says could be larger. |
