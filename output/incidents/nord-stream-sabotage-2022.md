# Nord Stream pipeline sabotage

`nord-stream-sabotage-2022` · terrorism_cbrn · started 2022-09-26 · confidence low

Explosions broke three of four strings of the Nord Stream gas pipelines, which were not delivering gas at the time.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $457M | $1.46B | $2.17B |
| Loss to society | $457M | $1.46B | $2.17B |
| Loss to those harmed, lives and injuries priced | $457M | $1.46B | $2.17B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Pipeline repair and lost gas: property_damage | 457.0 | 1,456.6 | 2,170.7 | 1 | adopted |
| 2 | Climate harm of the methane: environmental_damage | not measured | not measured | not measured | not known |  |

### 1. Pipeline repair and lost gas

Nord Stream AG's claim in the London court: EUR 1.2 billion to 1.35 billion to drain and stabilise the pipes, repair them fully and replace the lost gas. High adds half as much for the broken string of the second pipeline (assumed). Low is about the EUR 400 million claimed from insurers, because idle pipes may never be repaired. The $10 billion once invested is not used.

| | Formula | Gives | Stored, EUR of 2023 |
|---|---|---|---|
| low | `insurance_claim` | 400,000,000 | 400,000,000 |
| central | `mean(repair_low, repair_high)` | 1,275,000,000 | 1,275,000,000 |
| high | `mean(repair_low, repair_high) * (1 + second_line_share)` | 1,912,500,000 | 1,900,000,000 |

To 2025 US dollars: divide by 0.9248 EUR for a dollar, then multiply by 1.0566 (US consumer prices).

### 2. Climate harm of the methane

Climate harm of the methane, from about 800 million cubic metres of gas. No figure was found.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `repair_low` | 1,200,000,000 | EUR | [Nord Stream AG court filing, via City AM](https://www.cityam.com/nord-stream-launches-lawsuit-against-lloyds-of-london-insurers-over-pipeline-sabotage/) “the estimated costs of repairing Nord Stream pipelines range between €1.2bn and €1.35bn” |
| `repair_high` | 1,350,000,000 | EUR | [Nord Stream AG court filing, via City AM](https://www.cityam.com/nord-stream-launches-lawsuit-against-lloyds-of-london-insurers-over-pipeline-sabotage/) “the estimated costs of repairing Nord Stream pipelines range between €1.2bn and €1.35bn” |
| `insurance_claim` | 400,000,000 | EUR | [Nord Stream AG court filing, via City AM](https://www.cityam.com/nord-stream-launches-lawsuit-against-lloyds-of-london-insurers-over-pipeline-sabotage/) “the estimated costs of repairing Nord Stream pipelines range between €1.2bn and €1.35bn” The insurance claim against the underwriters. |
| `second_line_share` | 0.5 | share | **Our judgement.** High adds half as much for the broken string of the second pipeline. Assumed. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Pipeline repair and lost gas | The claimant's own repair estimate is central, in full. | It already includes the lost gas. The old row cut the claim by judgement and added the gas again. | Use the insurance claim of EUR 400 million, because idle pipes may never be repaired. | −$1e+03M |
| Pipeline repair and lost gas | The $10 billion once invested is not used. | The pipes were not in use, so their value just before the explosions is far less certain than their cost. |  |  |
| the whole record | No effect on gas prices is counted. | European gas prices were already high and the lines were not delivering gas. |  |  |
| Climate harm of the methane | Left unmeasured. | No figure was found. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). None.

Serious injuries: 0 / 0 / 0 (low / central / high). None.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

European gas prices were already high; no price effect is assigned to the explosions. The pipes were not in use, so their value just before the explosions is uncertain. With a low value the loss would be under $1 billion. The insurance claim was rejected in July 2026.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Nord Stream AG court filing, via City AM](https://www.cityam.com/nord-stream-launches-lawsuit-against-lloyds-of-london-insurers-over-pipeline-sabotage/) | direct_damage | EUR 1,275,000,000 (2024) | Claimant's own estimate of repair cost; the insurance claim is for 400M euros. Not tested in court when read; no repair has been made. |
