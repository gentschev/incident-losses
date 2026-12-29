# Aisin Seiki brake valve plant fire

`aisin-fire-1997` · industrial · started 1997-02-01 · confidence medium

A fire destroyed the sole source of a brake valve and stopped Toyota assembly for days.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $409M | $544M | $627M |
| Loss to society | $409M | $544M | $627M |
| Loss to those harmed, lives and injuries priced | $409M | $544M | $627M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Cost of the fire to Aisin: property_damage | 77.9 | 129.3 | 129.3 | 1 | adopted |
| 2 | Toyota's losses not recovered: business_interruption | 331.5 | 414.4 | 497.3 | 1 | adopted |

### 1. Cost of the fire to Aisin

Aisin put the cost of the fire at 7.8bn yen. The source does not say whether machines are at old or new value, so nothing is deducted; low takes off 40 percent (our assumption).

| | Formula | Gives | Stored, JPY of 1997 |
|---|---|---|---|
| low | `aisin_cost*(1-worn_share)` | 4,680,000,000 | 4,700,000,000 |
| central | `aisin_cost` | 7,800,000,000 | 7,800,000,000 |
| high | `aisin_cost` | 7,800,000,000 | 7,800,000,000 |

To 2025 US dollars: divide by 121 JPY for a dollar, then multiply by 2.0057 (US consumer prices).

### 2. Toyota's losses not recovered

Toyota's losses that could not be avoided, 20bn to 30bn yen; central is the middle. Most lost cars were built later. The source says that these losses came mainly from the cost of making the valves at other sites, which is extra spending. So share 1.

| | Formula | Gives | Stored, JPY of 1997 |
|---|---|---|---|
| low | `toyota_low` | 20,000,000,000 | 20,000,000,000 |
| central | `mean(toyota_low,toyota_high)` | 25,000,000,000 | 25,000,000,000 |
| high | `toyota_high` | 30,000,000,000 | 30,000,000,000 |

To 2025 US dollars: divide by 121 JPY for a dollar, then multiply by 2.0057 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `aisin_cost` | 7,800,000,000 | JPY | [Nishiguchi and Beaudet, MIT Sloan Management Review, 1998](https://sloanreview.mit.edu/article/the-toyota-group-and-the-aisin-fire/) “the fire cost Aisin ¥7.8 billion and Toyota about 70,000 vehicles and ¥160 billion in revenues” |
| `worn_share` | 0.4 | share | **Our judgement.** Low takes off 40 percent, because the source does not say whether machines are at old or new value. Our assumption. |
| `toyota_low` | 20,000,000,000 | JPY | [Nishiguchi and Beaudet, MIT Sloan Management Review, 1998](https://sloanreview.mit.edu/article/the-toyota-group-and-the-aisin-fire/) “losses in the range of ¥20 billion to ¥30 billion were unavoidable” After most lost cars were built later. |
| `toyota_high` | 30,000,000,000 | JPY | [Nishiguchi and Beaudet, MIT Sloan Management Review, 1998](https://sloanreview.mit.edu/article/the-toyota-group-and-the-aisin-fire/) “losses in the range of ¥20 billion to ¥30 billion were unavoidable” After most lost cars were built later. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Toyota's losses not recovered | Use the 20 to 30 billion yen, not the 160 billion of sales | Most of the lost sales were made up later with overtime. The smaller figure is a loss of profit. | Use the top of the range | +$82.9M |
| Toyota's losses not recovered | Count all of it as a loss to society | The source says that the losses came mainly from the cost of making valves elsewhere, which is extra spending. | Count half, as for lost sales that rivals could partly serve | not worked out |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). not reported

Serious injuries: not known (low / central / high). not sourced

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [MIT Sloan Management Review (Nishiguchi and Beaudet)](https://sloanreview.mit.edu/article/the-toyota-group-and-the-aisin-fire/) | business_interruption | JPY 160,000,000,000 (1997) | Toyota revenue affected; most later recovered |
