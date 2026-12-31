# RMS Titanic sinking

`titanic-1912` · transport · started 1912-04-14 · confidence medium

Liner sank after striking an iceberg.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $204M | $284M | $308M |
| Loss to society | $204M | $284M | $308M |
| Loss to those harmed, lives and injuries priced | $3.32B | $7.91B | $21.8B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Ship, cargo and belongings: property_damage | 204.5 | 283.7 | 307.5 | 1 | calculated |

### 1. Ship, cargo and belongings

The ship cost £1.5 million (US Senate inquiry, 1912) and was new, so nothing is taken off for age. An insurance paper of 1912 put the cargo at $420,000 and the belongings of people on board at $1 million, together £0.29 million. Low takes the £1 million for which the hull was insured with others; the owner carried the rest itself. High is the paper's total of $9.42 million.

| | Formula | Gives | Stored, GBP of 1912 |
|---|---|---|---|
| low | `hull_insured + (cargo_usd + effects_usd) * fx("GBP", 1912)` | 1,291,810 | 1,290,000 |
| central | `building_cost + (cargo_usd + effects_usd) * fx("GBP", 1912)` | 1,791,810 | 1,790,000 |
| high | `press_total_usd * fx("GBP", 1912)` | 1,935,810 | 1,940,000 |

To 2025 US dollars: divide by 0.2055 GBP for a dollar, then multiply by 32.5754 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `hull_insured` | 1,000,000 | GBP | [Lloyd's, 2017](https://www.lloyds.com/about-lloyds/history/catastrophes-and-claims/titanic) “the ship was insured for over £1m” Hull. |
| `building_cost` | 1,500,000 | GBP | [US Senate inquiry, 1912, quoted by titanicswitch.com](https://www.titanicswitch.com/evidence.html) “the vessel, fully equipped, cost £1,500,000 sterling, or about $7,500,000” The insurance of £1 million left the rest with the owner. |
| `cargo_usd` | 420,000 | USD | [The Spectator, in the New York Times of 28 April 1912, quoted by Wolf's Howl](https://wolfshowl.com/3240/op-ed/r-m-s-titanic-was-not-purposely-sunk-to-collect-on-insurance) “$420,00 for the cargo and $1,000,000 for personal effects” The quotation has a misprint; the parts add to the total of $9,420,000 only with $420,000. |
| `effects_usd` | 1,000,000 | USD | [The Spectator, in the New York Times of 28 April 1912, quoted by Wolf's Howl](https://wolfshowl.com/3240/op-ed/r-m-s-titanic-was-not-purposely-sunk-to-collect-on-insurance) “$420,00 for the cargo and $1,000,000 for personal effects” Belongings of passengers and crew. |
| `press_total_usd` | 9,420,000 | USD | [The Spectator, in the New York Times of 28 April 1912, quoted by Wolf's Howl](https://wolfshowl.com/3240/op-ed/r-m-s-titanic-was-not-purposely-sunk-to-collect-on-insurance) “aggregate property loss is placed by The Spectator at $9,420,000” $8 million of it for the ship. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Ship, cargo and belongings | The building cost is used, with nothing taken off for age. | The ship was new and was insured for only two thirds of its cost. The £6M total of all claims includes life insurance and is not a loss measure. | Use the insured value of the hull. | −$79.3M |

## Lives and injuries

Deaths: 1496 / 1514 / 1517 (low / central / high). Lloyd's

Serious injuries: not known (low / central / high). Not known. About 700 people survived; how many were treated in hospital was not found.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Lloyd's](https://www.lloyds.com/about-lloyds/history/catastrophes-and-claims/titanic) | insured | GBP 1,000,000 (1912) | Hull. |
| [IUMI presentation](https://www.iims.org.uk/wp-content/uploads/2021/04/Titanic_if_she_sank_today.pdf) | insured | GBP 6,000,000 (1912) | All insurance claims including life, so not all a loss measure. |
