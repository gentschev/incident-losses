# JUUL and youth vaping

`juul-youth-vaping-2015` · product_health · started 2015-06 · confidence low

JUUL's high-nicotine e-cigarette and youth-oriented marketing drove a rapid rise in teenage nicotine use.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $232M | $567M | $787M |
| Loss to society | $232M | $567M | $787M |
| Loss to those harmed, lives and injuries priced | $232M | $567M | $787M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Treatment of nicotine dependence and disease: health_care | not measured | not measured | not measured | 1 |  |
| 2 | Lawyers and settlement handling: legal_admin | 232.4 | 567.4 | 787.2 | 1 | calculated |
| 3 | Settlements without the refund to consumers: death_injury_compensation (beside the loss, not added) | 2,356.2 | 2,884.5 | 2,884.5 | 0 | calculated |

### 1. Treatment of nicotine dependence and disease

Treatment of nicotine dependence and later disease. The long-term effect is unknown and no attributable cost exists.

### 2. Lawyers and settlement handling

Lawyers of the consumer class $95M (court orders, 30 percent of $300.5M plus expenses), a quarter (10 to 33 percent) of about $1.63B for injured users, schools and towns, and 3 percent (1 to 10) of $1.1B for states. The three groups do not overlap. Low uses the lower press figure for the main settlement.

| | Formula | Gives | Stored, USD of 2023 |
|---|---|---|---|
| low | `class_fees + class_expenses_juul + class_expenses_altria + legal_injury_low * other_suits_low + legal_other_low * states` | 219,706,250 | 220,000,000 |
| central | `class_fees + class_expenses_juul + class_expenses_altria + legal_injury_central * other_suits + legal_other_central * states` | 536,876,562 | 537,000,000 |
| high | `class_fees + class_expenses_juul + class_expenses_altria + legal_injury_high * other_suits + legal_other_high * states` | 744,634,062 | 745,000,000 |

To 2025 US dollars: multiply by 1.0566 (US consumer prices).

### 3. Settlements without the refund to consumers

About $1.7B from JUUL in the settlement of December 2022 (Wall Street Journal) and $235M from Altria in 2023, less $300.5M repaid to consumers for overpricing, plus $1.1B to states. For treatment and prevention of youth addiction, for personal harm and for penalties. Low uses the $1.2B that Bloomberg reported for the main settlement.

| | Formula | Gives | Stored, USD of 2023 |
|---|---|---|---|
| low | `other_suits_low + states` | 2,234,468,750 | 2,230,000,000 |
| central | `other_suits + states` | 2,734,468,750 | 2,730,000,000 |
| high | `other_suits + states` | 2,734,468,750 | 2,730,000,000 |

To 2025 US dollars: multiply by 1.0566 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `class_fees` | 90,159,375 | USD | [US District Court, Northern District of California, order on fees](https://www.juulclassaction.com/Content/Documents/Order%20Granting%20Attorney%20Fees%20Altria.pdf) “The total fee is $90,159,375.00” 30 percent of the two consumer settlements. |
| `class_expenses_juul` | 4,100,000 | USD | [US District Court, Northern District of California, order on fees](https://juulclassaction.com/Content/Documents/Order%20Granting%20Attorneys%20Fees%20JLI%20Settlement.pdf) “Expenses of $4,100,000” |
| `class_expenses_altria` | 1,000,000 | USD | [US District Court, Northern District of California, order on fees](https://www.juulclassaction.com/Content/Documents/Order%20Granting%20Attorney%20Fees%20Altria.pdf) “Expenses of $1,000,000” |
| `altria_paid` | 235,000,000 | USD | [Lieff Cabraser, 15 March 2024](https://www.lieffcabraser.com/2024/03/final-approval-granted-to-235m-settlement-with-altria/) “a comprehensive $235 million settlement with Altria” A separate settlement of 2023, for the same groups. |
| `refund_juul` | 255,000,000 | USD | [US District Court, Northern District of California, order on fees](https://juulclassaction.com/Content/Documents/Order%20Granting%20Attorneys%20Fees%20JLI%20Settlement.pdf) “the $255 million Settlement Fund” Repaid to consumers for overpricing. |
| `refund_altria` | 45,531,250 | USD | [US District Court, Northern District of California, order on fees](https://www.juulclassaction.com/Content/Documents/Order%20Granting%20Attorney%20Fees%20Altria.pdf) “the $45,531,250.00 Altria Settlement” Repaid to consumers for overpricing. |
| `states` | 1,100,000,000 | USD | [Public Health Law Center](https://www.publichealthlawcenter.org/sites/default/files/resources/Juul-Litigation-FAQ.pdf) “amounting to over $1.1 billion” 48 states, territories and the District of Columbia. |
| `juul_paid` | 1,700,000,000 | USD | [Wall Street Journal, reported by Drugwatch, 15 December 2022](https://www.drugwatch.com/news/2022/12/15/juul-1-7-billion-vaping-settlement) The settlement of December 2022 with injured users, school districts, local governments, tribes and the consumer class. It does not cover Altria, which settled in 2023, or the states. |
| `juul_paid_low` | 1,200,000,000 | USD | [Bloomberg, reported by LinkedIn News, December 2022](https://www.linkedin.com/news/story/juul-settlement-worth-12b-report-5077449) “Juul has agreed to pay $1.2 billion to settle about 10,000 personal-injury, class action and school district claims” Another press figure for the same settlement. The company published none. |
| `other_suits` | 1,634,468,750 | USD | `juul_paid + altria_paid - refund_juul - refund_altria` Injured users, schools and towns. |
| `other_suits_low` | 1,134,468,750 | USD | `juul_paid_low + altria_paid - refund_juul - refund_altria`  |

Standard values from `data/cost_model.toml`: `legal_injury_central` = 0.25, `legal_injury_high` = 0.33, `legal_injury_low` = 0.1, `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Treatment of nicotine dependence and disease | Left without an amount. | The long-term effect is unknown and no attributable cost exists. | Use a share of the $1.3B a year of health spending by people who use only e-cigarettes, all brands. | not worked out |
| Settlements without the refund to consumers | The refund to consumers is taken off. | It repays overpricing and not harm to health. |  |  |
| Lawyers and settlement handling | The $1.7B is the central figure for the main settlement and the $1.2B only the low one. | The company published no figure. Later accounts mostly repeat $1.7B. | Use the lower press figure. | −$132M |

## Lives and injuries

Deaths: not known (low / central / high). No deaths counted. The 2019-20 vaping lung injury deaths were mostly tied to illicit cannabis cartridges, not to JUUL (general knowledge, not opened).

Serious injuries: not known (low / central / high). No count compiled.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Investors' losses on JUUL shares are market losses and are not recorded as harm.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Public Health Law Center](https://www.publichealthlawcenter.org/sites/default/files/resources/Juul-Litigation-FAQ.pdf) | settlement_compensation | USD 1,100,000,000 (2023) | State and territory settlements only. Private and school district cases add about $0.26B (JUUL class) and $0.235B (Altria), plus an undisclosed personal injury fund. |
| [Tobacco Control (UCSF), health spending by e-cigarette users](https://tobaccocontrol.bmj.com/content/32/6/723) | health | USD 15,100,000,000 (2018) | One year, adults, all brands. $13.8B of it is people who also use other tobacco, so it mostly measures smoking. The part for exclusive e-cigarette users is $1.3B. |
| [US District Court, order on fees](https://www.juulclassaction.com/Content/Documents/Order%20Granting%20Attorney%20Fees%20Altria.pdf) | other | USD 90,159,375 (2023) | Class lawyers' fees from the JUUL and Altria consumer settlements of $300.5M. |
