# Attack on Abqaiq and Khurais oil facilities

`abqaiq-attack-2019` · terrorism_cbrn · started 2019-09-14 · confidence low

Drones and missiles halted 5.7 million barrels a day of output, restored within about two weeks.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $0 | $672M | $672M |
| Loss to society | $0 | $672M | $672M |
| Loss to those harmed, lives and injuries priced | $0 | $672M | $672M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Repairing the oil facilities: property_damage | 0.0 | 671.6 | 671.6 | 1 | adopted |
| 2 | Higher oil price paid by buyers: other_loss | not measured | not measured | not measured | 0 |  |

### 1. Repairing the oil facilities

Preliminary figure; Aramco's CEO called repair cost not material Repairs restored the old plant, so nothing was taken off. Low is zero because the chief executive's words allow a very small cost.

| | Formula | Gives | Stored, SAR of 2019 |
|---|---|---|---|
| low | `no_material_cost` | 0 | 0 |
| central | `reported_loss` | 2,000,000,000 | 2,000,000,000 |
| high | `reported_loss` | 2,000,000,000 | 2,000,000,000 |

To 2025 US dollars: divide by 3.75 SAR for a dollar, then multiply by 1.2593 (US consumer prices).

### 2. Higher oil price paid by buyers

Buyers paid more for oil for some days; the price rose about 15 percent on the first day. Producers elsewhere gained the same amount. No estimate was found.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `reported_loss` | 2,000,000,000 | SAR | [Shafaq News citing Reuters](https://shafaq.com/en/World/losses-of-saudi-aramco-by-the-attack-disclosed) “losses from the attack reached two billion riyals” |
| `no_material_cost` | 0 | SAR | **Our judgement.** The chief executive called the repair cost not material, which allows a very small cost. |

## Judgement calls

None recorded beyond the general rules.

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). none reported

Serious injuries: 0 / 0 / 0 (low / central / high). Set to 0: no source read reports anyone hurt.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Attack, not an accident. Sales were largely maintained from inventory.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Shafaq News citing Reuters](https://shafaq.com/en/World/losses-of-saudi-aramco-by-the-attack-disclosed) | direct_damage | SAR 2,000,000,000 (2019) | Preliminary loss |
