# MV X-Press Pearl fire and sinking

`x-press-pearl-2021` · transport · started 2021-05-20 · confidence low

Burning container ship released chemicals and plastic pellets.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $234M | $398M | $454M |
| Loss to society | $234M | $398M | $454M |
| Loss to those harmed, lives and injuries priced | $234M | $398M | $454M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Wreck removal, clean-up and claims paid: response_cleanup | 149.6 | 187.0 | 233.2 | 1 | adopted |
| 2 | Lost fishing: other_loss | 84.7 | 211.5 | 221.0 | 1 | adjusted |
| 3 | Ship and containers, no figure: property_damage | not measured | not measured | not measured | not known |  |

### 1. Wreck removal, clean-up and claims paid

Owner and insurer say they spent more than $170 million on wreck removal, cleaning beaches and seabed, and claims of fishers (X-Press Feeders, September 2025). Low and high are the standard range for booked costs (0.8 and 1.25 times).

| | Formula | Gives | Stored, USD of 2022 |
|---|---|---|---|
| low | `(owner_spent) * range_reported_low` | 136,000,000 | 136,000,000 |
| central | `owner_spent` | 170,000,000 | 170,000,000 |
| high | `(owner_spent) * range_reported_high` | 212,500,000 | 212,000,000 |

To 2025 US dollars: multiply by 1.1001 (US consumer prices).

### 2. Lost fishing

Lost fishing. The government claimed $186 million, which is also the high value; $7.85 million had been paid by September 2022 and is inside the row above. A claim of one side that no court has tested is treated like an assumption, so low is 0.4 times.

| | Formula | Gives | Stored, USD of 2021 |
|---|---|---|---|
| low | `(fishing_claim - fishing_paid) * range_allowance_low` | 71,260,000 | 71,300,000 |
| central | `fishing_claim - fishing_paid` | 178,150,000 | 178,000,000 |
| high | `fishing_claim` | 186,000,000 | 186,000,000 |

To 2025 US dollars: multiply by 1.1881 (US consumer prices).

### 3. Ship and containers, no figure

The ship, three months old, and 1,486 containers. No value was found.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `owner_spent` | 170,000,000 | USD | [X-Press Feeders, via gCaptain, 2025](https://gcaptain.com?p=235039) “already contributed over USD 170 million through its insurer for “wreck removal, environmental remediation and compensation claims”” Over $170M, 2021 to 2025, including some payments to fishers. |
| `fishing_claim` | 186,000,000 | USD | Government of Sri Lanka claim, as given in our basis (no link kept) No link found. |
| `fishing_paid` | 7,850,000 | USD | Paid to fishers by September 2022, as given in our basis (no link kept) No link found. |

Standard values from `data/cost_model.toml`: `range_allowance_low` = 0.4, `range_reported_high` = 1.25, `range_reported_low` = 0.8.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Lost fishing | The government claim stands in for lost fishing, less what was paid and already counted in the clean-up row. | No measured loss was found. |  |  |
| the whole record | The $6.48B expert figure and the $1B court order are not used. | The figure prices nature that nobody uses directly. The owner refused to pay the order. Harm to sea life beyond fishing is not valued. | Use the court order. | not worked out |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). none reported in sources read

Serious injuries: not known (low / central / high). Not known. The crew were taken off; injuries were not checked.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The $6.48B claim puts a price on nature that nobody uses directly. The court ordered $1 billion, which the owner refused to pay. Harm to sea life beyond fishing is not valued here.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Sri Lanka government expert report (ITOPF review)](https://londonpandifacts.vercel.app/documents/XPRESS_PEARL_MEPA2ndInterimReport_ITOPFPreliminaryReview_29102024.pdf) | total_economic | USD 6,480,000,000 (2023) | $4.3B is lost viewing value of turtles; reviewer says unsubstantiated. Quote is from a secondary summary of the report. |
| [Supreme Court of Sri Lanka](https://supremecourt.lk/wp-content/uploads/judgements/sc_fr_168_176_184_277_2021.pdf) | settlement_compensation | USD 1,000,000,000 (2025) | Initial compensation order. |
| [X-Press Feeders, via gCaptain](https://gcaptain.com?p=235039) | response_cleanup | USD 170,000,000 (2022) | Paid through the insurer over 2021 to 2025. Includes some payments to fishers. |
