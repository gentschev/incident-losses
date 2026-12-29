# Philadelphia Energy Solutions refinery fire

`philadelphia-pes-2019` · industrial · started 2019-06-21 · confidence medium

A corroded elbow failed, causing explosions; the refinery closed permanently.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $530M | $699M | $699M |
| Loss to society | $289M | $458M | $458M |
| Loss to those harmed, lives and injuries priced | $530M | $699M | $708M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Damage to the refinery: property_damage | 209.0 | 377.8 | 377.8 | 1 | adopted |
| 2 | Owner's lost profit: business_interruption | 320.8 | 320.8 | 320.8 | 0.25 | adopted |

### 1. Damage to the refinery

Marsh, 29th edition: original property loss of $300M in 2019 prices. Low is the insurers' disputed replacement cost. Nothing is deducted for age in the central value; the plant was old, so it may be too high.

| | Formula | Gives | Stored, USD of 2019 |
|---|---|---|---|
| low | `insurers_replacement` | 166,000,000 | 166,000,000 |
| central | `property_marsh` | 300,000,000 | 300,000,000 |
| high | `property_marsh` | 300,000,000 | 300,000,000 |

To 2025 US dollars: multiply by 1.2593 (US consumer prices).

### 2. Owner's lost profit

Settled insurance claim for lost profit. Share 0.25: other refineries and imports replaced the fuel at once.

| | Formula | Gives | Stored, USD of 2021 |
|---|---|---|---|
| low | `interruption_settlement` | 270,000,000 | 270,000,000 |
| central | `interruption_settlement` | 270,000,000 | 270,000,000 |
| high | `interruption_settlement` | 270,000,000 | 270,000,000 |

To 2025 US dollars: multiply by 1.1881 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `insurers_replacement` | 166,000,000 | USD | [Claims Journal, December 2021](https://www.claimsjournal.com/news/east/2021/12/20/307646.htm) “the insurers have calculated these amounts as approximately $166 million and $73 million, respectively” Replacement cost by the insurers, disputed. They put the value after wear at $73 million. |
| `property_marsh` | 300,000,000 | USD | [Marsh, 100 Largest Losses in the Hydrocarbon Industry, 29th edition](https://assets-usa.mkt.dynamics.com/f8e4c16b-724b-4dd9-ab8b-d4814f7b9f23/digitalassets/docs/a78dd833-1329-f111-8342-7c1e5246c77a) “The actual property damage loss as quantified at the time of occurrence” Original loss value in US dollars of 2019. Covers property, debris removal and clean-up. Leaves out lost trade, injuries and liability. The quote is the definition of the column; the amount stands in the table entry for this accident. |
| `interruption_settlement` | 270,000,000 | USD | [Business Insurance](https://www.businessinsurance.com/insurers-reach-settlement-in-pes-refinery-fire/) “$270 million” Settled claim for lost trade. |
| `value_after_wear` | 73,000,000 | USD | [Claims Journal, December 2021](https://www.claimsjournal.com/news/east/2021/12/20/307646.htm) “the insurers have calculated these amounts as approximately $166 million and $73 million, respectively” Used only for the alternative. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Damage to the refinery | Deduct nothing for age in the central value | The basis says that the plant was old and that the value may be too high. | Use the insurers' value after wear | −$286M |
| Owner's lost profit | Use the insurance settlement as the lost profit | It is the only figure found. | Lost barrels times margin *Disputed:* A reviewer would keep the insurance as evidence of the firm's own loss only, and adjust openly for fuel that others supplied. | not worked out |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). none

Serious injuries: 0 / 0 / 6 (low / central / high). six minor injuries

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Business Insurance](https://www.businessinsurance.com/insurers-reach-settlement-in-pes-refinery-fire/) | insured | USD 270,000,000 (2021) | Business interruption claim settlement |
| [Claims Journal](https://www.claimsjournal.com/news/east/2021/12/20/307646.htm) | direct_damage | USD 166,000,000 (2019) | Insurers' replacement cost estimate, disputed |
| [Marsh, 100 Largest Losses in the Hydrocarbon Industry, 29th edition](https://assets-usa.mkt.dynamics.com/f8e4c16b-724b-4dd9-ab8b-d4814f7b9f23/digitalassets/docs/a78dd833-1329-f111-8342-7c1e5246c77a) | direct_damage | USD 363,000,000 (2025) | Property damage, debris removal and clean-up only; original loss US$300M; excludes business interruption, deaths, liability |
