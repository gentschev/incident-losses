# Exxon Valdez oil spill

`exxon-valdez-1989` · environmental · started 1989-03-24 · confidence medium

A tanker grounded and spilled about 11 million gallons of crude.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $7.85B | $8.4B | $14.3B |
| Loss to society | $7.5B | $7.77B | $13.7B |
| Loss to those harmed, lives and injuries priced | $7.85B | $8.4B | $14.3B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Response and clean-up: response_cleanup | 4,928.0 | 4,928.0 | 6,160.0 | 1 | adopted |
| 2 | Harm to nature: environmental_damage | 2,217.6 | 2,217.6 | 6,899.2 | 1 | adopted |
| 3 | Lost income of fishermen, villages and towns: business_interruption | 707.2 | 1,250.5 | 1,250.5 | 0.5 | adopted |

### 1. Response and clean-up

Exxon's spending on response and clean-up, more than $2B (Carson and co-authors, 2003). Low is equal to central because the figure is a minimum. High is the standard range for reported spending.

| | Formula | Gives | Stored, USD of 1990 |
|---|---|---|---|
| low | `cleanup` | 2,000,000,000 | 2,000,000,000 |
| central | `cleanup` | 2,000,000,000 | 2,000,000,000 |
| high | `cleanup * range_reported_high` | 2,500,000,000 | 2,500,000,000 |

To 2025 US dollars: multiply by 2.4640 (US consumer prices).

### 2. Harm to nature

Civil settlement of $900M for harm to natural resources, used as the measure of that harm, as for Deepwater Horizon in this data set. High is $2.8B: what US households said they would pay to avoid such a spill (Carson and co-authors).

| | Formula | Gives | Stored, USD of 1990 |
|---|---|---|---|
| low | `settlement` | 900,000,000 | 900,000,000 |
| central | `settlement` | 900,000,000 | 900,000,000 |
| high | `willing_to_pay` | 2,800,000,000 | 2,800,000,000 |

To 2025 US dollars: multiply by 2.4640 (US consumer prices).

### 3. Lost income of fishermen, villages and towns

Losses of fishermen, fish processors, Native villages, landowners and towns: $507.5M in court awards and settlements (US Supreme Court, Exxon Shipping v. Baker, 2008), used as the measure of lost income because no survey was found. Low is the 1994 jury verdict for fishermen, $287M. Share 0.5: part is lower fish prices and part was caught elsewhere.

| | Formula | Gives | Stored, USD of 1990 |
|---|---|---|---|
| low | `jury_verdict` | 287,000,000 | 287,000,000 |
| central | `awards` | 507,500,000 | 507,500,000 |
| high | `awards` | 507,500,000 | 507,500,000 |

To 2025 US dollars: multiply by 2.4640 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `cleanup` | 2,000,000,000 | USD | [Carson and co-authors, 2003](https://econweb.ucsd.edu/~rcarson/papers/ExxonERE.pdf) “Exxon spent over 2 billion dollars on oil spill response and restoration” |
| `settlement` | 900,000,000 | USD | [McCammon, symposium paper, 2003](https://www.pcs.gr.jp/doc/esymposium/2003/2003_McCammon_E.pdf) “the governments were to receive $900 million from Exxon over a 10 year period” |
| `willing_to_pay` | 2,800,000,000 | USD | [Carson and co-authors, 2003](https://econweb.ucsd.edu/~rcarson/papers/ExxonERE.pdf) “an estimate of $2.8 billion (1990) dollars as the lower bound” What US households said they would pay to avoid such a spill. |
| `awards` | 507,500,000 | USD | [US Supreme Court, Exxon Shipping v. Baker, 2008](https://supreme.justia.com/cases/federal/us/554/471) “District Court’s calculation of the total relevant compensatory damages at $507.5 million” Awards and settlements together. Price year assumed. |
| `jury_verdict` | 287,000,000 | USD | [Article on Exxon Shipping v. Baker, University of Chicago Press journals](https://www.journals.uchicago.edu/doi/full/10.1086/659989) “the $287 million Phase II jury verdict as well as twenty other court awards and settlements” For fishermen, 1994. |

Standard values from `data/cost_model.toml`: `range_reported_high` = 1.25.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Harm to nature | The civil settlement measures the harm. | Deepwater Horizon is treated in the same way in this data set. | Use what households said they would pay. The total would be about $13B in 2025 dollars. | +$4.68B |
| Lost income of fishermen, villages and towns | Court awards stand for lost income. | No survey of lost income was found. | Use the jury verdict for fishermen alone. | −$543M |
| Lost income of fishermen, villages and towns | Half is a loss to society. | Part is lower fish prices and part was caught elsewhere. |  |  |
| Harm to nature | The criminal fine and restitution are left out. | Fines are not losses. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). none from the grounding

Serious injuries: 0 / 0 / 0 (low / central / high). 0: the grounding injured nobody. Illness of clean-up workers is claimed and was not counted.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The loss of nature is measured by the civil settlement, as for Deepwater Horizon. With the $2.8B that US households said they would pay to avoid such a spill, the total would be about $13B.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Carson et al, contingent valuation of the spill](https://econweb.ucsd.edu/~rcarson/papers/ExxonERE.pdf) | response_cleanup | USD 2,000,000,000 (1990) | Exxon response and restoration spending |
| [Carson et al](https://econweb.ucsd.edu/~rcarson/papers/ExxonERE.pdf) | other | USD 2,800,000,000 (1990) | Lost passive-use value, US households |
| [McCammon, symposium paper](https://www.pcs.gr.jp/doc/esymposium/2003/2003_McCammon_E.pdf) | settlement_compensation | USD 1,000,000,000 (1991) | Civil and criminal settlement with governments |
| [US Supreme Court, Exxon Shipping v. Baker](https://supreme.justia.com/cases/federal/us/554/471) | settlement_compensation | USD 507,500,000 (1990) | Awards and settlements for fishermen, processors, Native villages, landowners and towns. Price year assumed. |
