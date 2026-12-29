# Beslan school siege

`beslan-school-siege-2004` · terrorism_cbrn · started 2004-09-01 · confidence low

Attackers held more than 1,000 people in a school; most of the deaths came during the chaotic assault.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $11.3M | $28.4M | $72.3M |
| Loss to society | $11.3M | $28.4M | $72.3M |
| Loss to those harmed, lives and injuries priced | $792M | $1.98B | $5.97B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Destroyed school: property_damage | 3.4 | 8.5 | 21.3 | 1 | assumed |
| 2 | Medical care: health_care | 3.9 | 9.7 | 24.4 | 1 | calculated |
| 3 | Security operation: response_cleanup | 3.4 | 8.5 | 21.3 | 1 | assumed |
| 4 | Lawyers and administration: legal_admin | 0.5 | 1.6 | 5.3 | 1 | calculated |
| 5 | Payments to victims: death_injury_compensation (beside the loss, not added) | 42.4 | 52.9 | 66.3 | 0 | calculated |

### 1. Destroyed school

One destroyed school. Our allowance is $5M; two replacement schools were built. Low and high are the standard range for our own assumptions (0.4 and 2.5 times).

| | Formula | Gives | Stored, USD of 2004 |
|---|---|---|---|
| low | `(school) * range_allowance_low` | 2,000,000 | 2,000,000 |
| central | `school` | 5,000,000 | 5,000,000 |
| high | `(school) * range_allowance_high` | 12,500,000 | 12,500,000 |

To 2025 US dollars: multiply by 1.7045 (US consumer prices).

### 2. Medical care

151 people with grave injuries at $20,000, 530 with medium ones at $5,000 and 102 with light ones at $500. The counts are from the European Court of Human Rights, which also says that more than 200 were flown to Moscow. The unit costs are assumed. Low and high are the standard range for our own assumptions (0.4 and 2.5 times).

| | Formula | Gives | Stored, USD of 2004 |
|---|---|---|---|
| low | `(grave * cost_grave + medium * cost_medium + light * cost_light) * range_allowance_low` | 2,288,400 | 2,290,000 |
| central | `grave * cost_grave + medium * cost_medium + light * cost_light` | 5,721,000 | 5,720,000 |
| high | `(grave * cost_grave + medium * cost_medium + light * cost_light) * range_allowance_high` | 14,302,500 | 14,300,000 |

To 2025 US dollars: multiply by 1.7045 (US consumer prices).

### 3. Security operation

Security operation and investigation. No total was found; our allowance is $5M, some thousand people for about three weeks. Low and high are the standard range for our own assumptions (0.4 and 2.5 times).

| | Formula | Gives | Stored, USD of 2004 |
|---|---|---|---|
| low | `(response) * range_allowance_low` | 2,000,000 | 2,000,000 |
| central | `response` | 5,000,000 | 5,000,000 |
| high | `(response) * range_allowance_high` | 12,500,000 | 12,500,000 |

To 2025 US dollars: multiply by 1.7045 (US consumer prices).

### 4. Lawyers and administration

3 percent (1 to 10) of the payments to victims.

| | Formula | Gives | Stored, RUB of 2004 |
|---|---|---|---|
| low | `(deaths * pay_death + grave * pay_grave + medium * pay_medium + light * pay_light) * legal_other_low` | 8,947,620 | 9,000,000 |
| central | `(deaths * pay_death + grave * pay_grave + medium * pay_medium + light * pay_light) * legal_other_central` | 26,842,860 | 27,000,000 |
| high | `(deaths * pay_death + grave * pay_grave + medium * pay_medium + light * pay_light) * legal_other_high` | 89,476,200 | 90,000,000 |

To 2025 US dollars: divide by 28.81 RUB for a dollar, then multiply by 1.7045 (US consumer prices).

### 5. Payments to victims

Federal, regional and donated payments: about 1.24M roubles for each of 334 deaths, 0.8M for 151 grave, 0.6M for 530 moderate and 0.4M for 102 light injuries (European Court of Human Rights). Low and high are the standard range for booked costs (0.8 and 1.25 times).

| | Formula | Gives | Stored, RUB of 2004 |
|---|---|---|---|
| low | `(deaths * pay_death + grave * pay_grave + medium * pay_medium + light * pay_light) * range_reported_low` | 715,809,600 | 716,000,000 |
| central | `deaths * pay_death + grave * pay_grave + medium * pay_medium + light * pay_light` | 894,762,000 | 895,000,000 |
| high | `(deaths * pay_death + grave * pay_grave + medium * pay_medium + light * pay_light) * range_reported_high` | 1,118,452,500 | 1,120,000,000 |

To 2025 US dollars: divide by 28.81 RUB for a dollar, then multiply by 1.7045 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `deaths` | 334 | people | [European Court of Human Rights, as in the casualty count of the record](https://hudoc.echr.coe.int/app/conversion/pdf/?filename=001-155843.pdf&id=001-155843&library=ECHR) The judgment says over 330. |
| `grave` | 151 | people | [European Court of Human Rights, Tagayeva and others v. Russia, facts](https://hudoc.echr.coe.int/app/conversion/pdf/?filename=001-155843.pdf&id=001-155843&library=ECHR) “151 – grave injuries; 530 – injuries of medium gravity; and 102 – light injuries” |
| `medium` | 530 | people | [European Court of Human Rights, Tagayeva and others v. Russia, facts](https://hudoc.echr.coe.int/app/conversion/pdf/?filename=001-155843.pdf&id=001-155843&library=ECHR) |
| `light` | 102 | people | [European Court of Human Rights, Tagayeva and others v. Russia, facts](https://hudoc.echr.coe.int/app/conversion/pdf/?filename=001-155843.pdf&id=001-155843&library=ECHR) |
| `pay_death` | 1,243,000 | RUB of 2004 | [European Court of Human Rights, Tagayeva and others v. Russia, facts](https://hudoc.echr.coe.int/app/conversion/pdf/?filename=001-155843.pdf&id=001-155843&library=ECHR) “RUB 1,000,000 for each person who had died” 1,000,000 from donations, 100,000 and 18,000 from the federal state, 100,000 and 25,000 from North Ossetia. |
| `pay_grave` | 800,000 | RUB of 2004 | [European Court of Human Rights, Tagayeva and others v. Russia, facts](https://hudoc.echr.coe.int/app/conversion/pdf/?filename=001-155843.pdf&id=001-155843&library=ECHR) “persons who had received grave injuries were granted RUB 700,000” 700,000 from donations and 50,000 each from the federal state and North Ossetia. |
| `pay_medium` | 600,000 | RUB of 2004 | [European Court of Human Rights, Tagayeva and others v. Russia, facts](https://hudoc.echr.coe.int/app/conversion/pdf/?filename=001-155843.pdf&id=001-155843&library=ECHR) “persons with medium gravity injuries received RUB 500,000 each” 500,000 from donations and 50,000 each from the federal state and North Ossetia. |
| `pay_light` | 400,000 | RUB of 2004 | [European Court of Human Rights, Tagayeva and others v. Russia, facts](https://hudoc.echr.coe.int/app/conversion/pdf/?filename=001-155843.pdf&id=001-155843&library=ECHR) 350,000 from donations and 25,000 each from the federal state and North Ossetia. |
| `school` | 5,000,000 | USD of 2004 | **Our judgement.** Allowance. One school for about a thousand pupils at the building cost of Russia. Two were built as replacement; only the lost one counts. |
| `cost_grave` | 20,000 | USD of 2004 a person | **Our judgement.** Assumed. Several operations and long care; many were flown to Moscow. |
| `cost_medium` | 5,000 | USD of 2004 a person | **Our judgement.** Assumed: some weeks in hospital. |
| `cost_light` | 500 | USD of 2004 a person | **Our judgement.** Assumed. |
| `response` | 5,000,000 | USD of 2004 | **Our judgement.** Allowance. Some thousand soldiers, police and investigators for about three weeks at $50 a day, with transport. |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01, `range_allowance_high` = 2.5, `range_allowance_low` = 0.4, `range_reported_high` = 1.25, `range_reported_low` = 0.8.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Payments to victims | Donated money is counted with the state payments. | The court lists them together, and the families received both. | State payments only. | not worked out |

## Lives and injuries

Deaths: 330 / 334 / 334 (low / central / high). Over 330, including more than 180 children (European Court of Human Rights).

Serious injuries: 556 / 681 / 783 (low / central / high). 151 grave and 530 moderate injuries (European Court of Human Rights). Low: people taken to hospital on 3 September. High adds 102 light injuries.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

No published economic total was found. Kept for the contrast between very high deaths and small measurable loss.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [European Court of Human Rights, Tagayeva and others v. Russia](https://hudoc.echr.coe.int/app/conversion/pdf/?filename=Judgment+Tagayeva+and+Others+v.+Russia+-+serious+failings+in+the+authorities%E2%80%99+response+to+the+Beslan+attack+.pdf&id=003-5684105-7210070&library=ECHR) | settlement_compensation | EUR 2,955,000 (2017) | Award to 409 applicants for suffering, on top of earlier Russian payments. Not a measure of loss. |
