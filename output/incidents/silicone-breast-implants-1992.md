# Silicone breast implant litigation

`silicone-breast-implants-1992` · product_health · started 1992 · confidence medium

Claims that silicone implants caused autoimmune disease led to a sales halt, multi-billion settlements and Dow Corning's bankruptcy, before the Institute of Medicine found no link.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $1.39B | $3.48B | $4.64B |
| Loss to society | $1.39B | $3.48B | $4.64B |
| Loss to those harmed, lives and injuries priced | $1.39B | $3.48B | $4.64B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Repeat operations for rupture and scars: health_care | not measured | not measured | not measured | 1 |  |
| 2 | Lawyers and courts: legal_admin | 1,391.6 | 3,478.9 | 4,638.5 | 1 | calculated |
| 3 | Settlements by the makers: death_injury_compensation (beside the loss, not added) | 13,915.6 | 13,915.6 | 13,915.6 | 0 | adopted |

### 1. Repeat operations for rupture and scars

Repeat operations for rupture and hard scar tissue are real and common, but no cost for the disputed period was found. The alleged diseases of the whole body are not counted: the Institute of Medicine found no link.

### 2. Lawyers and courts

A quarter (10 to 33 percent) of $7.2B of settlements. Implant makers' own defence is not itemised.

| | Formula | Gives | Stored, USD of 1999 |
|---|---|---|---|
| low | `settlements * legal_injury_low` | 720,000,000 | 720,000,000 |
| central | `settlements * legal_injury_central` | 1,800,000,000 | 1,800,000,000 |
| high | `settlements * legal_injury_high` | 2,376,000,000 | 2,400,000,000 |

To 2025 US dollars: multiply by 1.9327 (US consumer prices).

### 3. Settlements by the makers

Settlements by the makers, lawyers' share included. Mostly for diseases that the Institute of Medicine did not find to be caused by implants.

| | Formula | Gives | Stored, USD of 1999 |
|---|---|---|---|
| low | `settlements` | 7,200,000,000 | 7,200,000,000 |
| central | `settlements` | 7,200,000,000 | 7,200,000,000 |
| high | `settlements` | 7,200,000,000 | 7,200,000,000 |

To 2025 US dollars: multiply by 1.9327 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `settlements` | 7,200,000,000 | USD of 1999 | [Science, on the Institute of Medicine report](https://www.science.org/doi/10.1126/science.284.5423.2065a) “manufacturers have agreed to create settlement funds totaling about $7.2 billion” Lawyers' share included. |

Standard values from `data/cost_model.toml`: `legal_injury_central` = 0.25, `legal_injury_high` = 0.33, `legal_injury_low` = 0.1.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Repeat operations for rupture and scars | The row has no amount. | The operations are real and common, but no cost for the disputed years was found. | A number of operations times a unit cost, if a count is found. | not worked out |
| the whole record | The alleged diseases of the whole body are not counted. | The Institute of Medicine found no link. | *Disputed:* A reviewer would apply one stated standard of proof to this, talc and glyphosate. | not worked out |
| Lawyers and courts | The quarter is taken of all settlements agreed, also for claims that were not supported. | No reason on record. | The low of the rule, 10 percent. | −$2.09B |
| Lawyers and courts | The makers' own defence is not added. | It is not itemised. | Add it. No figure was found. | not worked out |
| the whole record | Removal of sound implants by worried women is not priced. | It is a reaction to the scare. | Show it beside the loss. | not worked out |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths from the alleged systemic disease.

Serious injuries: not known (low / central / high). Local complications (rupture, scarring, re-operation) are real and common; not counted here.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The Institute of Medicine: 'There is no evidence that silicone implants are responsible for any major diseases of the whole body.' A rare lymphoma linked to textured implants was identified later. Removals by worried women without a fault are a reaction and were not priced.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Science, on the Institute of Medicine report](https://www.science.org/doi/10.1126/science.284.5423.2065a) | settlement_compensation | USD 7,200,000,000 (1999) | Settlement funds agreed by Dow Corning, Bristol-Myers Squibb and others. Mostly a transfer for a disease link that was not supported. |
