# Tokyo subway sarin attack

`tokyo-sarin-attack-1995` · terrorism_cbrn · started 1995-03-20 · confidence low

The Aum Shinrikyo cult released home-made sarin on five subway trains in the morning rush.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $67.8M | $170M | $426M |
| Loss to society | $54.3M | $136M | $342M |
| Loss to those harmed, lives and injuries priced | $104M | $650M | $2.15B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Medical care: health_care | 13.3 | 33.5 | 83.3 | 1 | assumed |
| 2 | Decontamination and police raids: response_cleanup | 27.0 | 67.4 | 168.5 | 1 | assumed |
| 3 | Disruption of trains and offices: business_interruption | 27.0 | 67.4 | 168.5 | 0.5 | assumed |
| 4 | Lawyers and courts: legal_admin | 0.5 | 1.6 | 5.5 | 1 | calculated |
| 5 | Court damages against the cult: death_injury_compensation (beside the loss, not added) | 21.7 | 55.0 | 55.0 | 0 | adopted |

### 1. Medical care

1,038 patients who were critical, severe or moderately ill at about 500,000 yen and 4,472 others at 50,000 yen, doubled for long-term care. Unit costs are assumed. Low and high are the standard range for our own assumptions (0.4 and 2.5 times).

| | Formula | Gives | Stored, JPY of 1995 |
|---|---|---|---|
| low | `((patients_severe * cost_severe + (patients_all - patients_severe) * cost_mild) * long_term_factor) * range_allowance_low` | 594,080,000 | 594,000,000 |
| central | `(patients_severe * cost_severe + (patients_all - patients_severe) * cost_mild) * long_term_factor` | 1,485,200,000 | 1,490,000,000 |
| high | `((patients_severe * cost_severe + (patients_all - patients_severe) * cost_mild) * long_term_factor) * range_allowance_high` | 3,713,000,000 | 3,710,000,000 |

To 2025 US dollars: divide by 94.06 JPY for a dollar, then multiply by 2.1127 (US consumer prices).

### 2. Decontamination and police raids

Decontamination, police raids on cult sites and later demolition of its chemical plant. No total was found; our allowance is 3B yen, about two months of work by some thousand police and the cleaning. Low and high are the standard range for our own assumptions (0.4 and 2.5 times).

| | Formula | Gives | Stored, JPY of 1995 |
|---|---|---|---|
| low | `(response) * range_allowance_low` | 1,200,000,000 | 1,200,000,000 |
| central | `response` | 3,000,000,000 | 3,000,000,000 |
| high | `(response) * range_allowance_high` | 7,500,000,000 | 7,500,000,000 |

To 2025 US dollars: divide by 94.06 JPY for a dollar, then multiply by 2.1127 (US consumer prices).

### 3. Disruption of trains and offices

One day of disruption on three subway lines and in offices nearby: 1.5 million passengers lose an hour of work worth about 2,000 yen. All three numbers are our assumption. Low and high are the standard range for our own assumptions (0.4 and 2.5 times).

| | Formula | Gives | Stored, JPY of 1995 |
|---|---|---|---|
| low | `(passengers * hours_lost * hour_value) * range_allowance_low` | 1,200,000,000 | 1,200,000,000 |
| central | `passengers * hours_lost * hour_value` | 3,000,000,000 | 3,000,000,000 |
| high | `(passengers * hours_lost * hour_value) * range_allowance_high` | 7,500,000,000 | 7,500,000,000 |

To 2025 US dollars: divide by 94.06 JPY for a dollar, then multiply by 2.1127 (US consumer prices).

### 4. Lawyers and courts

3 percent (1 to 10) of the court damages.

| | Formula | Gives | Stored, JPY of 2008 |
|---|---|---|---|
| low | `damages * legal_other_low` | 38,000,000 | 38,000,000 |
| central | `damages * legal_other_central` | 114,000,000 | 114,000,000 |
| high | `damages * legal_other_high` | 380,000,000 | 380,000,000 |

To 2025 US dollars: divide by 103.4 JPY for a dollar, then multiply by 1.4953 (US consumer prices).

### 5. Court damages against the cult

Court damages against the cult for all its crimes, mostly to subway victims. About 40 percent was paid by 2008, which is the low value.

| | Formula | Gives | Stored, JPY of 2008 |
|---|---|---|---|
| low | `damages * paid_share` | 1,520,000,000 | 1,500,000,000 |
| central | `damages` | 3,800,000,000 | 3,800,000,000 |
| high | `damages` | 3,800,000,000 | 3,800,000,000 |

To 2025 US dollars: divide by 103.4 JPY for a dollar, then multiply by 1.4953 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `patients_severe` | 1,038 | people | [US Department of Health and Human Services, case study](https://chemm.hhs.gov/practice/case-studies/tokyo-subway-sarin) “17 critical patients, 37 severe patients, and 984 moderately ill people” |
| `patients_all` | 5,510 | people | [US Department of Health and Human Services, case study](https://chemm.hhs.gov/practice/case-studies/tokyo-subway-sarin) “Approximately 278 hospitals received 5,510 patients” The basis rounds the others to 4,500. |
| `cost_severe` | 500,000 | JPY of 1995 a person | **Our judgement.** Assumed. |
| `cost_mild` | 50,000 | JPY of 1995 a person | **Our judgement.** Assumed. |
| `long_term_factor` | 2 | times | **Our judgement.** Doubled for long-term care. Assumed. |
| `damages` | 3,800,000,000 | JPY | [Religion News Blog, 2008](https://www.religionnewsblog.com/21650/aum-compensation-unresolved) “with courts ordering it to pay a total of 3.8 billion yen in damages” All crimes of the cult, about 1,200 claimants. |
| `paid_share` | 0.4 | share of the damages | [Religion News Blog, 2008](https://www.religionnewsblog.com/21650/aum-compensation-unresolved) About 40 percent was paid by 2008. |
| `response` | 3,000,000,000 | JPY of 1995 | **Our judgement.** Allowance. The size of two months of work by some thousand police at about 20,000 yen a day, with the cleaning of trains and stations and the demolition of the plant. |
| `passengers` | 1,500,000 | people | **Our judgement.** Allowance. Half of a working day on three of the busiest lines, which carry about three million people a day. |
| `hours_lost` | 1 | hour a person | **Our judgement.** Assumed. |
| `hour_value` | 2,000 | JPY of 1995 | **Our judgement.** About the average pay for an hour of work in Japan at the time. Assumed. |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01, `range_allowance_high` = 2.5, `range_allowance_low` = 0.4.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Medical care | Long-term care doubles the first cost. | Assumed. | No long-term care. | −$16.8M |
| Decontamination and police raids | The demolition of the chemical plant of the cult counts as response. | The plant made the poison and had to be taken down safely. | Leave it out. | not worked out |

## Lives and injuries

Deaths: 13 / 14 / 14 (low / central / high). 13 at the time; a 14th victim died in March 2020 (Japan's Public Security Intelligence Agency).

Serious injuries: 54 / 1025 / 1025 (low / central / high). 17 critical, 37 severe and 984 moderate cases, most of them admitted for at least a night, less 13 deaths (US health department). Low: critical and severe only. About 4,500 others were not admitted.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

No study of the total cost was found in English or Japanese. About $150M at the central value, mostly our assumptions.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Court-ordered damages against Aum, all crimes](https://www.religionnewsblog.com/21650/aum-compensation-unresolved) | settlement_compensation | JPY 3,800,000,000 (2008) | All Aum crimes, about 1,200 claimants, including deaths. Not a measure of the attack's cost. About 40% was paid by 2008. |
