# Dutch childcare benefits scandal

`dutch-childcare-benefits-2013` · software_it · started 2013 · confidence medium

Tax authorities wrongly treated tens of thousands of parents as fraudsters, helped by a self-learning risk classifier.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $2.42B | $2.83B | $6.42B |
| Loss to society | at least $2.42B | at least $2.49B | at least $4.08B |
| Loss to those harmed, lives and injuries priced | $2.42B | $2.83B | $6.42B |

The loss to society is a minimum. For a part of the loss nobody knows how much of it others gained, and that part is left out of it.

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Running the recovery operation: legal_admin | 1,934.2 | 1,934.2 | 2,807.0 | 1 | calculated |
| 2 | Help from towns and lawyers: response_cleanup | 489.0 | 557.5 | 1,271.5 | 1 | calculated |
| 3 | Follow-on money damage to parents: victim_financial_loss | 0.0 | 339.3 | 2,339.7 | not known | calculated |
| 4 | Lost jobs, homes and relationships: other_loss | not measured | not measured | not measured | not known |  |
| 5 | Payments for distress: death_injury_compensation (beside the loss, not added) | 922.0 | 1,747.9 | 3,443.3 | 0 | calculated |

### 1. Running the recovery operation

Running cost of the recovery operation at the Ministry of Finance: 46, 135, 245, 337, 477 and 453 million euros for 2020 to 2025, 1,693 million together (23rd progress report to parliament, September 2026, table 6.5.1, row 5b). High adds the budget for 2026 to 2030. The price year is the middle of the spending.

| | Formula | Gives | Stored, EUR of 2023 |
|---|---|---|---|
| low | `ministry_to_2025` | 1,693,000,000 | 1,693,000,000 |
| central | `ministry_to_2025` | 1,693,000,000 | 1,693,000,000 |
| high | `ministry_to_2031` | 2,457,000,000 | 2,457,000,000 |

To 2025 US dollars: divide by 0.9248 EUR for a dollar, then multiply by 1.0566 (US consumer prices).

### 2. Help from towns and lawyers

Help from municipalities 428 million euros, legal aid 30 million, support for families whose children were removed 29 million and an expert panel 1 million, all to 2025 (same report). Low is the municipalities alone. High is the budget to 2030.

| | Formula | Gives | Stored, EUR of 2023 |
|---|---|---|---|
| low | `towns_to_2025` | 428,000,000 | 428,000,000 |
| central | `towns_to_2025 + legal_aid_to_2025 + removed_children_to_2025 + experts_to_2025` | 488,000,000 | 488,000,000 |
| high | `towns_all + legal_aid_all + removed_children_all + experts_to_2025` | 1,114,000,000 | 1,113,000,000 |

To 2025 US dollars: divide by 0.9248 EUR for a dollar, then multiply by 1.0566 (US consumer prices).

### 3. Follow-on money damage to parents

Follow-on money damage to parents. 44,045 recognised parents times about 27,000 euros reclaimed on average (Motivaction survey of 1,085 parents, 2021, self-reported) times the 25 percent the law adds for material damage. The reclaimed benefit itself was repaid with interest, so it is not a remaining loss. High is the budget for extra damage payments, which also covers distress. Low is zero because the 25 percent is a legal rule and was not measured.

| | Formula | Gives | Stored, EUR of 2023 |
|---|---|---|---|
| low | `none_measured` | 0 | 0 |
| central | `parents * reclaimed_each * material_share` | 297,303,750 | 297,000,000 |
| high | `extra_damage_budget` | 2,048,000,000 | 2,048,000,000 |

To 2025 US dollars: divide by 0.9248 EUR for a dollar, then multiply by 1.0566 (US consumer prices).

### 4. Lost jobs, homes and relationships

Lost jobs, lost income, forced house sales and break-ups. No source gives an amount. Statistics Netherlands ended its study of the effects on children in October 2025 because it found no reliable date for when the harm began.

### 5. Payments for distress

Payments for distress, recorded beside the loss. 3,014 million euros was paid to victims from 2020 to 2025. Central takes off about 1,189 million of refunded benefit (44,045 parents times 27,000 euros) and 297 million for material damage. Low is the children's scheme alone. High is everything paid.

| | Formula | Gives | Stored, EUR of 2023 |
|---|---|---|---|
| low | `children_scheme` | 807,000,000 | 807,000,000 |
| central | `paid_to_victims - parents * reclaimed_each - parents * reclaimed_each * material_share` | 1,527,481,250 | 1,530,000,000 |
| high | `paid_to_victims` | 3,014,000,000 | 3,014,000,000 |

To 2025 US dollars: divide by 0.9248 EUR for a dollar, then multiply by 1.0566 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `ministry_to_2025` | 1,693,000,000 | EUR | [23rd progress report on benefits recovery, September 2026, table 6.5.1](https://www.eerstekamer.nl/nonav/overig/20260918/vgr_jan_juni_2026_23e_vgr/document) “Apparaat Financiën: 46, 135, 245, 337, 477, 453” Row 5b, sum of 2020 to 2025. The table is an image and the sum is ours. |
| `ministry_to_2031` | 2,457,000,000 | EUR | [23rd progress report on benefits recovery, September 2026, table 6.5.1](https://www.eerstekamer.nl/nonav/overig/20260918/vgr_jan_juni_2026_23e_vgr/document) “Apparaat Financiën, totaal 2.457” Row 5b, total with the budget to 2030. |
| `towns_to_2025` | 428,000,000 | EUR | [23rd progress report on benefits recovery, September 2026, table 6.5.1](https://www.eerstekamer.nl/nonav/overig/20260918/vgr_jan_juni_2026_23e_vgr/document) “Ondersteuning door gemeenten: 11, 14, 34, 47, 119, 203” Row 5a, sum of 2020 to 2025. |
| `towns_all` | 1,000,000,000 | EUR | [23rd progress report on benefits recovery, September 2026, table 6.5.1](https://www.eerstekamer.nl/nonav/overig/20260918/vgr_jan_juni_2026_23e_vgr/document) “Ondersteuning door gemeenten, totaal 1.000” |
| `legal_aid_to_2025` | 30,000,000 | EUR | [23rd progress report on benefits recovery, September 2026, table 6.5.1](https://www.eerstekamer.nl/nonav/overig/20260918/vgr_jan_juni_2026_23e_vgr/document) “Rechtsbijstand: 1, 3, 7, 19” |
| `legal_aid_all` | 80,000,000 | EUR | [23rd progress report on benefits recovery, September 2026, table 6.5.1](https://www.eerstekamer.nl/nonav/overig/20260918/vgr_jan_juni_2026_23e_vgr/document) “Rechtsbijstand, totaal 80” |
| `removed_children_to_2025` | 29,000,000 | EUR | [23rd progress report on benefits recovery, September 2026, table 6.5.1](https://www.eerstekamer.nl/nonav/overig/20260918/vgr_jan_juni_2026_23e_vgr/document) “Uithuisgeplaatste kinderen (JenV): 10, 1, 12, 6” Support for families whose children were removed. |
| `removed_children_all` | 33,000,000 | EUR | [23rd progress report on benefits recovery, September 2026, table 6.5.1](https://www.eerstekamer.nl/nonav/overig/20260918/vgr_jan_juni_2026_23e_vgr/document) “Uithuisgeplaatste kinderen (JenV), totaal 33” |
| `experts_to_2025` | 1,000,000 | EUR | [23rd progress report on benefits recovery, September 2026, table 6.5.1](https://www.eerstekamer.nl/nonav/overig/20260918/vgr_jan_juni_2026_23e_vgr/document) “Schade-expert pool: 1” |
| `children_scheme` | 807,000,000 | EUR | [23rd progress report on benefits recovery, September 2026, table 6.5.1](https://www.eerstekamer.nl/nonav/overig/20260918/vgr_jan_juni_2026_23e_vgr/document) “Kindregeling: 74, 494, 136, 103” 2022 to 2025. |
| `extra_damage_budget` | 2,048,000,000 | EUR | [23rd progress report on benefits recovery, September 2026, table 6.5.1](https://www.eerstekamer.nl/nonav/overig/20260918/vgr_jan_juni_2026_23e_vgr/document) “Aanvullende compensatie, totaal 2.048” To 2028. Also covers distress. |
| `paid_to_victims` | 3,014,000,000 | EUR | [23rd progress report on benefits recovery, September 2026, table 6.5.1](https://www.eerstekamer.nl/nonav/overig/20260918/vgr_jan_juni_2026_23e_vgr/document) Sum of 2020 to 2025 for five rows of the table: first payments and full assessments 2,006, children 807, other benefits 5, former partners 62 and extra damage 134. |
| `parents` | 44,045 | parents | [23rd progress report on benefits recovery, September 2026](https://www.eerstekamer.nl/nonav/overig/20260918/vgr_jan_juni_2026_23e_vgr/document) “is voor 44.045 ouders in de eerste toets of in de integrale beoordeling vastgesteld dat zij gedupeerde zijn” |
| `reclaimed_each` | 27,000 | EUR | [Motivaction survey of 1,085 parents, 2021](https://staten-generaal.nl/9370000/1/j4nvi0xeni9vr2l_j9vvkfvj6b325az/vloinnd3t2l1/f=/vloinnd3t2l1_opgemaakt.pdf) “Ouders geven aan dat er gemiddeld rond de 27. 000 euro is teruggevraagd” Reported by the parents themselves. |
| `material_share` | 0.25 | share of the benefit reclaimed | [Dutch benefits recovery office, how compensation is calculated](https://herstel.toeslagen.nl/herstelregelingen/compensatieberekening/) “Dit bedrag is 25% van de te compenseren kinderopvangtoeslag (d).” Fixed by law for direct financial damage. |
| `none_measured` | 0 | EUR | **Our judgement.** The 25 percent is a legal rule and was not measured, so the low case counts nothing. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Follow-on money damage to parents | The rule of 25 percent for material damage stands for the follow-on money damage. | No other amount exists. | Use the whole budget for extra damage payments. *Disputed:* A reviewer would say that the average of 27,000 euros comes from what parents remember and may be too high. | +$2B |
| Follow-on money damage to parents | The reclaimed benefit itself is not counted. | It was repaid with interest. | Count it as lost. | +$1.36B |
| Lost jobs, homes and relationships | The row is left blank. | No source gives an amount. Statistics Netherlands ended its study of the effects on children in October 2025. |  |  |
| Payments for distress | Recorded beside the loss. | Payments for distress are not a loss of money. | Count everything paid to victims. | +$3.1B |
| the whole record | Waived debts of 1.07 billion euros are left out. | They are transfers between the state, creditors and parents. |  |  |
| the whole record | All costs are counted although the risk model picked only about 5,500 of the parents. | The record covers the whole affair. Being picked does not show that the model caused the harm. | *Disputed:* A reviewer would say that this is a failure of law and administration and not of software. | not worked out |

## Lives and injuries

Deaths: not known (low / central / high). Deaths have been publicly linked or alleged; no count verified.

Serious injuries: not known (low / central / high). Not established.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Mostly a public administration failure. About 5,500 of the roughly 44,000 recognised parents had been picked by the risk model at some time, and being picked does not show that the model caused the harm. Wrongly reclaimed benefits were refunded with interest and are not counted. Payments for distress are recorded beside the loss, and lost jobs and homes are not measured. Waived debts of 1.07 billion euros are transfers. Child removals linked, causality unclear.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Dutch Court of Audit](https://www.rekenkamer.nl/actueel/nieuws/2024/05/15/helft-van-de-ouders-wacht-nog-maar-hersteloperatie-toeslagen-wel-op-gang) | total_economic | EUR 8,000,000,000 (2024) | Recovery operation total, of which about 5.2B compensation |
| [Answers to the Dutch House of Representatives](https://open.overheid.nl/documenten/cd002b5c-a3dd-4495-95b7-6ac25aeab950/file) | other | EUR 6,900,000,000 (2025) | Recovery operation cost through 2025 |
| [23rd progress report on benefits recovery, table 6.5.1, row 5b](https://www.eerstekamer.nl/nonav/overig/20260918/vgr_jan_juni_2026_23e_vgr/document) | response_cleanup | EUR 1,693,000,000 (2023) | Running cost at the Ministry of Finance, sum of 2020 to 2025 |
| [Motivaction survey of affected parents](https://staten-generaal.nl/9370000/1/j4nvi0xeni9vr2l_j9vvkfvj6b325az/vloinnd3t2l1/f=/vloinnd3t2l1_opgemaakt.pdf) | victim_financial_loss | EUR 27,000 (2021) | Average reclaimed per parent, self-reported, before refund; not a total |
