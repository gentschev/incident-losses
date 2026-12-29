# Sverdlovsk anthrax release

`sverdlovsk-anthrax-1979` · biological · started 1979-04-02 · confidence low

A missing exhaust filter at a Soviet military plant released anthrax spores that killed people and livestock downwind; the state blamed bad meat until 1992.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $17.7M | $44.4M | $111M |
| Loss to society | $17.7M | $44.4M | $111M |
| Loss to those harmed, lives and injuries priced | $157M | $391M | $1.64B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Vaccination, cleaning and treatment: response_cleanup | 17.7 | 44.4 | 110.9 | 1 | assumed |

### 1. Vaccination, cleaning and treatment

No figure was found in any source. The amount is an allowance for the known response: vaccination of tens of thousands of people, washing of buildings, paving and treatment of 77 patients. It is set at about half of the clean-up cost of the Goiânia accident, which is the nearest case with a source. Low and high are the wide standard range for an assumption.

| | Formula | Gives | Stored, USD of 1979 |
|---|---|---|---|
| low | `response * range_allowance_low` | 4,000,000 | 4,000,000 |
| central | `response` | 10,000,000 | 10,000,000 |
| high | `response * range_allowance_high` | 25,000,000 | 25,000,000 |

To 2025 US dollars: multiply by 4.4360 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `response` | 10,000,000 | USD | **Our judgement.** Allowance. Covers vaccination of tens of thousands of people, washing of buildings and streets, paving, and hospital care for 77 patients. The clean-up after the Goiânia accident, with 249 people contaminated and houses torn down, cost about $18M in dollars of 1979. Here nothing was torn down, but many more people were treated or vaccinated. |

Standard values from `data/cost_model.toml`: `range_allowance_high` = 2.5, `range_allowance_low` = 0.4.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Vaccination, cleaning and treatment | The amount is an allowance. | No figure was found in any source. The Soviet state denied the cause until 1992. | *Disputed:* A reviewer would leave the row without an amount. | not worked out |

## Lives and injuries

Deaths: 66 / 68 / 105 (low / central / high). Meselson and co-authors identified 77 patients, 66 of whom died; Durant's review gives at least 68, possibly 105.

Serious injuries: 11 / 11 / 30 (low / central / high). 77 patients less 66 deaths.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The loss is trivial in dollars; its value here is as evidence on accident and concealment. A different wind would have exposed the city centre.
