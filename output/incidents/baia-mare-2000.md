# Baia Mare cyanide spill

`baia-mare-2000` · environmental · started 2000-01-30 · confidence low

A tailings dam breach released cyanide into the Tisza and Danube, killing over 1,200 tonnes of fish.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $26.5M | $66.3M | $195M |
| Loss to society | $26.5M | $66.3M | $195M |
| Loss to those harmed, lives and injuries priced | $26.5M | $66.3M | $195M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Fish and river life: environmental_damage | 26.5 | 66.3 | 194.8 | 1 | assumed |

### 1. Fish and river life

No measured loss was found. The claim of Hungary, 29.37bn forints, was never paid and is the upper bound. Central is an allowance of about a third of it. Low is the wide standard range for an assumption.

| | Formula | Gives | Stored, HUF of 2000 |
|---|---|---|---|
| low | `loss_central * range_allowance_low` | 4,000,000,000 | 4,000,000,000 |
| central | `loss_central` | 10,000,000,000 | 10,000,000,000 |
| high | `claim` | 29,370,000,000 | 29,400,000,000 |

To 2025 US dollars: divide by 282.2 HUF for a dollar, then multiply by 1.8696 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `loss_central` | 10,000,000,000 | HUF | **Our judgement.** Allowance. Covers fish and river life in Hungary and Romania. About a third of what Hungary claimed, because a claim of this kind is an upper bound and river life came back within a few years. |
| `claim` | 29,370,000,000 | HUF | [BBC News, 2000](http://news.bbc.co.uk/2/hi/europe/827995.stm) “29.37 billion forints” Hungary's claim. It was never paid. |

Standard values from `data/cost_model.toml`: `range_allowance_low` = 0.4.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Fish and river life | A claim that was never paid is the upper bound. | No measured loss was found. A claim that was never tested says more about the most that could have been lost. | Use the claim. | +$128M |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). none

Serious injuries: 0 / 0 / 0 (low / central / high). none reported

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [BBC News](http://news.bbc.co.uk/2/hi/europe/827995.stm) | settlement_compensation | HUF 29,370,000,000 (2000) | Hungary's claim; never paid |
