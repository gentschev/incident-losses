# Tesla Autopilot fatal crash at Key Largo and verdict

`tesla-autopilot-key-largo-2019` · ai_automation · started 2019-04-25 · confidence low

A Model S on Autopilot hit a parked car, killing one person and seriously injuring another; a 2025 jury found Tesla 33% at fault.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $9.34M | $23.3M | $111M |
| Loss to society | $9.34M | $23.3M | $111M |
| Loss to those harmed, lives and injuries priced | $11.6M | $28.7M | $127M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Care and lost work of the survivor: health_care | 5.0 | 12.6 | 31.5 | 1 | assumed |
| 2 | Lawyers and court: legal_admin | 4.3 | 10.7 | 80.0 | 1 | calculated |
| 3 | Jury award without the punitive part: death_injury_compensation (beside the loss, not added) | 43.0 | 43.0 | 129.0 | 0 | adopted |

### 1. Care and lost work of the survivor

Lifetime care and lost work of the one survivor, who has lasting injuries. An allowance of $10M, because no bill or court figure separates care and pay from pain. The jury award to him of $70M before the split of fault also covers pain and is not used.

| | Formula | Gives | Stored, USD of 2019 |
|---|---|---|---|
| low | `care_work * range_allowance_low` | 4,000,000 | 4,000,000 |
| central | `care_work` | 10,000,000 | 10,000,000 |
| high | `care_work * range_allowance_high` | 25,000,000 | 25,000,000 |

To 2025 US dollars: multiply by 1.2593 (US consumer prices).

### 2. Lawyers and court

A quarter (10 to 33 percent) of Tesla's $43M share of the award without the punitive part. High is a third of the full $243M. The verdict was under appeal when last read.

| | Formula | Gives | Stored, USD of 2025 |
|---|---|---|---|
| low | `legal_injury_low * tesla_award` | 4,257,000 | 4,300,000 |
| central | `legal_injury_central * tesla_award` | 10,642,500 | 10,700,000 |
| high | `legal_injury_high * tesla_total` | 80,190,000 | 80,000,000 |

To 2025 US dollars: multiply by 1.0000 (US consumer prices).

### 3. Jury award without the punitive part

Tesla's share of the jury award of $129M for one death and one injury. $200M of punitive damages is a penalty and is left out.

| | Formula | Gives | Stored, USD of 2025 |
|---|---|---|---|
| low | `tesla_award` | 42,570,000 | 43,000,000 |
| central | `tesla_award` | 42,570,000 | 43,000,000 |
| high | `award_estate + award_survivor` | 129,000,000 | 129,000,000 |

To 2025 US dollars: multiply by 1.0000 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `award_estate` | 59,000,000 | USD | [Recording Law, overview of the case](https://www.recordinglaw.com/us-laws/self-driving-car-laws/tesla-autopilot-fsd-lawsuits/) “$59 million for the [estate] and $70 million” Before the split of fault. |
| `award_survivor` | 70,000,000 | USD | [Recording Law, overview of the case](https://www.recordinglaw.com/us-laws/self-driving-car-laws/tesla-autopilot-fsd-lawsuits/) Before the split of fault. Also covers pain. |
| `fault_share` | 0.33 | share | [Jury verdict of August 2025, as given in the record](https://www.recordinglaw.com/us-laws/self-driving-car-laws/tesla-autopilot-fsd-lawsuits/) The jury put 33 percent of the fault on Tesla. |
| `tesla_total` | 243,000,000 | USD | [Reuters, 1 August 2025](https://www.reuters.com/legal/government/tesla-ordered-by-florida-jury-pay-243-million-fatal-autopilot-crash-2025-08-01/) “$243 million” With $200M of punitive damages. Used only for the high legal cost. |
| `tesla_award` | 42,570,000 | USD | `(award_estate + award_survivor) * fault_share` Tesla's share without the punitive part. The record rounds it to $43M. |
| `care_work` | 10,000,000 | USD | **Our judgement.** Allowance. Lifetime care and lost work of one person with lasting injuries. Severe injuries of a young adult usually cost several million dollars of care and one to two million of lost pay over a lifetime. The jury put all harm to the survivor, pain included, at $70M. |

Standard values from `data/cost_model.toml`: `legal_injury_central` = 0.25, `legal_injury_high` = 0.33, `legal_injury_low` = 0.1, `range_allowance_high` = 2.5, `range_allowance_low` = 0.4.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Care and lost work of the survivor | Care and lost work are an assumed amount. The jury award to the survivor is not used. | The award also covers pain. | Take the whole award as an upper value. | +$57.4M |
| Jury award without the punitive part | The verdict counts although Tesla has appealed. | No reason on record. | Wait for the appeal. | not worked out |

## Lives and injuries

Deaths: 1 / 1 / 1 (low / central / high). This crash. Across all Autopilot/FSD crashes: NHTSA cites at least 13 fatal crashes; tesladeaths.com counts 65 to 91 deaths.

Serious injuries: 1 / 1 / 1 (low / central / high). One survivor with lasting injuries.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Punitive damages are a penalty transfer. Fleet-wide deaths are not in this record.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Reuters](https://www.reuters.com/legal/government/tesla-ordered-by-florida-jury-pay-243-million-fatal-autopilot-crash-2025-08-01/) | settlement_compensation | USD 243,000,000 (2025) | Tesla share: compensatory plus $200M punitive; on appeal. Compensatory includes value for the death; per-death value not separated |
| [Recording Law](https://www.recordinglaw.com/us-laws/self-driving-car-laws/tesla-autopilot-fsd-lawsuits/) | other | USD 129,000,000 (2025) | Full compensatory awards before fault split |
