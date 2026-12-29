# Paris attacks, November 2015

`paris-attacks-2015` · terrorism_cbrn · started 2015-11-13 · confidence medium

Coordinated shootings and suicide bombings killed 130 people at a concert hall, cafés and a stadium.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $814M | $2.04B | $3.59B |
| Loss to society | $480M | $1.15B | $2.08B |
| Loss to those harmed, lives and injuries priced | $1.1B | $2.83B | $6.27B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Lost tourism: output_loss | 668.2 | 1,781.7 | 3,029.0 | 0.5 | adjusted |
| 2 | Hospital and psychological care: health_care | 11.7 | 29.3 | 73.3 | 1 | calculated |
| 3 | Police operation and investigation: response_cleanup | 59.4 | 148.5 | 371.2 | 1 | assumed |
| 4 | Lawyers and administration: legal_admin | 74.7 | 81.8 | 117.9 | 1 | calculated |
| 5 | Payments to victims: death_injury_compensation (beside the loss, not added) | 362.3 | 362.3 | 362.3 | 0 | adopted |

### 1. Lost tourism

Tourism: at least 2B euros of lost spending from 2015 to 2017 (Schmude and co-authors) times 60 percent value added. Low is the 750M euros counted for Paris in 2016. High is the standard range for estimates (1.7 times), since the study says at least 2B. The Nice attack, strikes and floods of 2016 are in the figure too. Half to society: many trips went elsewhere.

| | Formula | Gives | Stored, EUR of 2016 |
|---|---|---|---|
| low | `spending_paris_2016 * tourism_value_added` | 450,000,000 | 450,000,000 |
| central | `spending_lost * tourism_value_added` | 1,200,000,000 | 1,200,000,000 |
| high | `spending_lost * tourism_value_added * range_estimate_high` | 2,040,000,000 | 2,040,000,000 |

To 2025 US dollars: divide by 0.9034 EUR for a dollar, then multiply by 1.3414 (US consumer prices).

### 2. Hospital and psychological care

337 people admitted to hospital (Raux 2019) at about 45,000 euros, plus psychological care for 1,528 at 3,000 euros (count of the French guarantee fund). Unit costs are assumed. Low and high are the standard range for our own assumptions (0.4 and 2.5 times).

| | Formula | Gives | Stored, EUR of 2016 |
|---|---|---|---|
| low | `(admitted * cost_admitted + psychological * cost_psychological) * range_allowance_low` | 7,899,600 | 7,900,000 |
| central | `admitted * cost_admitted + psychological * cost_psychological` | 19,749,000 | 19,700,000 |
| high | `(admitted * cost_admitted + psychological * cost_psychological) * range_allowance_high` | 49,372,500 | 49,400,000 |

To 2025 US dollars: divide by 0.9034 EUR for a dollar, then multiply by 1.3414 (US consumer prices).

### 3. Police operation and investigation

Police operation and investigation. No total was found; our allowance is 100M euros, somewhat less than the extra policing after the London bombings of 2005. The state of emergency and the military patrols are not in it: they are policy. Low and high are the standard range for our own assumptions (0.4 and 2.5 times).

| | Formula | Gives | Stored, EUR of 2016 |
|---|---|---|---|
| low | `(police) * range_allowance_low` | 40,000,000 | 40,000,000 |
| central | `police` | 100,000,000 | 100,000,000 |
| high | `(police) * range_allowance_high` | 250,000,000 | 250,000,000 |

To 2025 US dollars: divide by 0.9034 EUR for a dollar, then multiply by 1.3414 (US consumer prices).

### 4. Lawyers and administration

The criminal trial of 2021 and 2022: 50M euros of legal aid for the lawyers of 1,800 victims and of the accused (Le Monde). Plus 3 percent (1 to 10) of the 255M euros paid by the guarantee fund, for administration. High adds the 7.5M euros of the courtroom built for the trial.

| | Formula | Gives | Stored, EUR of 2020 |
|---|---|---|---|
| low | `legal_aid + fund_payments * legal_other_low` | 52,550,000 | 52,600,000 |
| central | `legal_aid + fund_payments * legal_other_central` | 57,650,000 | 57,600,000 |
| high | `legal_aid + courtroom + fund_payments * legal_other_high` | 83,000,000 | 83,000,000 |

To 2025 US dollars: divide by 0.8755 EUR for a dollar, then multiply by 1.2439 (US consumer prices).

### 5. Payments to victims

Paid by the French guarantee fund for victims, for deaths, injuries and relatives.

| | Formula | Gives | Stored, EUR of 2020 |
|---|---|---|---|
| low | `fund_payments` | 255,000,000 | 255,000,000 |
| central | `fund_payments` | 255,000,000 | 255,000,000 |
| high | `fund_payments` | 255,000,000 | 255,000,000 |

To 2025 US dollars: divide by 0.8755 EUR for a dollar, then multiply by 1.2439 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `spending_lost` | 2,000,000,000 | EUR | [Schmude and co-authors, German Journal of Economic Geography](https://www.degruyterbrill.com/document/doi/10.1515/zfw-2019-0015/html) “the shortfall of revenues in the tourism sector amounts to at least € 2 bn in the period 2015 to 2017” Also reflects the Nice attack, strikes and floods of 2016. |
| `spending_paris_2016` | 750,000,000 | EUR | [Paris region tourist board, as quoted by the Cambridge Centre for Risk Studies](https://www.jbs.cam.ac.uk/wp-content/uploads/2020/08/crs-risk-analysis-restrospective-of-paris-attacks.pdf) “Paris has seen a €750 million loss in tourism revenue over the last year” |
| `admitted` | 337 | people | [Raux and co-authors 2019](https://link.springer.com/article/10.1007/s00134-019-05724-9) “337 casualties were admitted to hospital” |
| `cost_admitted` | 45,000 | EUR of 2016 a person | **Our judgement.** Assumed. |
| `psychological` | 1,528 | people | [French guarantee fund for victims (FGTI), November 2025](https://www.fondsdegarantie.fr/sites/default/files/documents/2025-12/CPNOV25_Attentat13_11_VF.pdf) “1528 victimes blessées psychiques” People with psychological injury paid by the fund. |
| `cost_psychological` | 3,000 | EUR of 2016 a person | **Our judgement.** Assumed. |
| `fund_payments` | 255,000,000 | EUR | [French guarantee fund for victims (FGTI), November 2025](https://www.fondsdegarantie.fr/sites/default/files/documents/2025-12/CPNOV25_Attentat13_11_VF.pdf) “plus de 255 M€ ont été versés aux victimes” To 3,033 victims and relatives in ten years. |
| `police` | 100,000,000 | EUR of 2016 | **Our judgement.** Allowance. Raids, guards and an investigation of several years. The extra policing after the London bombings of 2005 cost about £84 million in six weeks; here the state of emergency and the patrols are left out, so we take less. |
| `legal_aid` | 50,000,000 | EUR | [Le Monde, June 2022](https://www.lemonde.fr/societe/article/2022/06/04/13-novembre-le-montant-des-frais-d-avocat-des-parties-civiles-fait-debat_6128921_3224.html) “La procédure aura coûté 50 millions d'euros en aide juridictionnelle” State aid for the lawyers of victims and accused in the trial of 2021 and 2022. |
| `courtroom` | 7,500,000 | EUR | [actu.fr, September 2021](https://actu.fr/ile-de-france/paris_75056/les-chiffres-clefs-du-proces-des-attentats-du-13-novembre-a-paris_44719210.html) “7,5 millions d'euros : c'est le prix des travaux” A courtroom built for this trial. Other trials used it later. |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01, `range_allowance_high` = 2.5, `range_allowance_low` = 0.4, `range_estimate_high` = 1.7, `tourism_value_added` = 0.6.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Lost tourism | The whole shortfall of 2015 to 2017 is put down to the attacks. | The study does not split it by cause. | Only what Paris lost in 2016. *Disputed:* A reviewer would also take off trips that went to other countries. The share for society now does this. | −$1.11B |
| Police operation and investigation | The state of emergency and the military patrols are not counted. | They are treated as policy, not as response. | Show them beside the loss. | not worked out |
| Hospital and psychological care | 337 people admitted to hospital count, not the 722 injured people and relatives that the fund paid. | The 722 include relatives. |  |  |
| Lawyers and administration | The legal aid for the criminal trial counts. | The cost is documented, and the investigation counts too. | Only the administration of the payments. | −$71M |

## Lives and injuries

Deaths: 130 / 130 / 132 (low / central / high). French guarantee fund for victims.

Serious injuries: 119 / 337 / 543 (low / central / high). 337 people admitted to hospital (Raux 2019). Low: absolute emergencies. High: all with physical injury. The 722 used before included relatives.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Schmude and co-authors, German Journal of Economic Geography](https://www.degruyterbrill.com/document/doi/10.1515/zfw-2019-0015/html) | business_interruption | EUR 2,000,000,000 (2017) | Tourism revenue shortfall in Paris, 2015-17. Also reflects the Nice attack, strikes and floods of 2016. |
| [Cambridge Centre for Risk Studies](https://www.jbs.cam.ac.uk/wp-content/uploads/2020/08/crs-risk-analysis-restrospective-of-paris-attacks.pdf) | gdp_output | USD 12,000,000,000 (2015) | Model run over five years with an assumed confidence shock; $22B worldwide. Its own review found markets recovered within days. |
| [French guarantee fund for victims (FGTI)](https://www.fondsdegarantie.fr/sites/default/files/documents/2025-12/CPNOV25_Attentat13_11_VF.pdf) | settlement_compensation | EUR 255,000,000 (2025) | Paid to 3,033 direct and indirect victims in ten years. Covers injury, grief and lost earnings. |
