# HIV in clotting factor, United States

`factor-viii-hiv-us-1981` · product_health · started 1981 · confidence low

Clotting factor pooled from paid donors infected about half of US haemophiliacs with HIV before heat treatment was required.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $2.51B | $5.35B | $8.26B |
| Loss to society | $2.51B | $5.35B | $8.26B |
| Loss to those harmed, lives and injuries priced | $11B | $31.7B | $129B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Lifetime treatment of HIV: health_care | 1,638.6 | 3,429.7 | 4,653.1 | 1 | calculated |
| 2 | Lost work while ill: output_loss | 720.0 | 1,538.3 | 3,008.5 | 1 | calculated |
| 3 | Lawyers and claims handling: legal_admin | 150.4 | 381.1 | 593.7 | 1 | calculated |
| 4 | Payments to infected people: death_injury_compensation (beside the loss, not added) | 2,848.0 | 2,848.0 | 2,848.0 | 0 | calculated |

### 1. Lifetime treatment of HIV

8,000 infected (Institute of Medicine) times a lifetime HIV treatment cost of $119,000 at 1992 prices (Hellinger), $136,000 at 1997 prices, = $1.09B. Plus $20,300 a year (Bozzette 2001) for ten more years for about 3,000 long survivors = $0.62B. Low counts 6,000 people and no extra years. High counts the 9,765 people that the CDC shares give, with 4,765 survivors. Clotting factor itself is left out: they needed it anyway.

| | Formula | Gives | Stored, USD of 1997 |
|---|---|---|---|
| low | `infected_low * care_each` | 816,787,260 | 817,000,000 |
| central | `infected * care_each + survivors * survivor_years * survivor_cost * cpi(1996, 1997)` | 1,712,287,506 | 1,710,000,000 |
| high | `infected_high * care_each + survivors_high * survivor_years * survivor_cost * cpi(1996, 1997)` | 2,319,230,680 | 2,320,000,000 |

To 2025 US dollars: multiply by 2.0057 (US consumer prices).

### 2. Lost work while ill

Lost work while ill. All infected people lose the last three years of illness (37 months, Hellinger), and about 3,000 long survivors lose half of ten more years, at the average US wage of $27,426 and with 70 percent of them working. The 70 percent and the half are assumed. Low counts 6,000 people and only the last three years. High counts 9,765 people and all of the ten years. Lost earnings after death are left out.

| | Formula | Gives | Stored, USD of 1997 |
|---|---|---|---|
| low | `infected_low * ill_work_each` | 359,006,340 | 359,000,000 |
| central | `infected * ill_work_each + survivors * survivor_years * wage_1997 * share_working * survivor_loss` | 766,648,120 | 767,000,000 |
| high | `infected_high * ill_work_each + survivors_high * survivor_years * wage_1997 * share_working` | 1,499,077,048 | 1,500,000,000 |

To 2025 US dollars: multiply by 2.0057 (US consumer prices).

### 3. Lawyers and claims handling

A quarter (10 to 33 percent) of the makers' $670M settlement plus 3 percent (1 to 10) of the $750M federal fund.

| | Formula | Gives | Stored, USD of 1997 |
|---|---|---|---|
| low | `legal_injury_low * makers_paid + legal_other_low * federal_fund` | 74,500,000 | 75,000,000 |
| central | `legal_injury_central * makers_paid + legal_other_central * federal_fund` | 190,000,000 | 190,000,000 |
| high | `legal_injury_high * makers_paid + legal_other_high * federal_fund` | 296,100,000 | 296,000,000 |

To 2025 US dollars: multiply by 2.0057 (US consumer prices).

### 4. Payments to infected people

$670M from four makers and $750M from the federal Ricky Ray fund, about $100,000 per person each.

| | Formula | Gives | Stored, USD of 1997 |
|---|---|---|---|
| low | `makers_paid + federal_fund` | 1,420,000,000 | 1,420,000,000 |
| central | `makers_paid + federal_fund` | 1,420,000,000 | 1,420,000,000 |
| high | `makers_paid + federal_fund` | 1,420,000,000 | 1,420,000,000 |

To 2025 US dollars: multiply by 2.0057 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `infected` | 8,000 | people | [Institute of Medicine 1995, HIV and the Blood Supply](https://www.ncbi.nlm.nih.gov/books/n/nap4989/ddd00009) "More than half" of 16,000 people with haemophilia. Low is the 6,000 people of the class settlement, high the 9,765 that the CDC shares give. |
| `haemophilia_a` | 12,400 | people | [CDC, Morbidity and Mortality Weekly Report 1987](https://www.cdc.gov/mmwr/preview/mmwrhtml/00014715.htm) “There are an estimated 12,400 hemophilia A patients and 3,100 hemophilia B patients” |
| `haemophilia_b` | 3,100 | people | [CDC, Morbidity and Mortality Weekly Report 1987](https://www.cdc.gov/mmwr/preview/mmwrhtml/00014715.htm) |
| `infected_share_a` | 0.7 | share | [CDC, Morbidity and Mortality Weekly Report 1987](https://www.cdc.gov/mmwr/preview/mmwrhtml/00014715.htm) “approximately 70% of tested persons with hemophilia A (Factor VIII deficiency) and 35% with hemophilia B” |
| `infected_share_b` | 0.35 | share | [CDC, Morbidity and Mortality Weekly Report 1987](https://www.cdc.gov/mmwr/preview/mmwrhtml/00014715.htm) |
| `survivors` | 3,000 | people | **Our judgement.** Long survivors: about 8,000 infected less about 5,000 dead. |
| `survivor_years` | 10 | years | **Our judgement.** Assumed: from new drugs in 1996 to about 2006, when some 5,000 had died. |
| `makers_paid` | 670,000,000 | USD | [New York Times, 8 May 1997](https://www.nytimes.com/1997/05/08/business/4-drug-companies-ordered-to-pay-hemophiliacs.html?searchResultPosition=13) “will pay about $670 million” Four makers, $100,000 for each of about 6,000 people. |
| `federal_fund` | 750,000,000 | USD | [US House report on the Ricky Ray Fund](https://www.govinfo.gov/content/pkg/CRPT-105hrpt465/html/CRPT-105hrpt465-pt2.htm) “Authorization of the $750 million Federal fund” Amount authorised. |
| `infected_low` | 6,000 | people | [New York Times, 8 May 1997](https://www.nytimes.com/1997/05/08/business/4-drug-companies-ordered-to-pay-hemophiliacs.html?searchResultPosition=13) About 6,000 people in the class settlement. |
| `infected_high` | 9,765 | people | `haemophilia_a * infected_share_a + haemophilia_b * infected_share_b` From the CDC shares. |
| `survivors_high` | 4,765 | people | `infected_high - (infected - survivors)` The same number of dead. |
| `treatment_hiv` | 119,000 | USD of 1992 a person | [Hellinger, in Health Care Financing Review 1998](https://www.cms.gov/files/document/98springpg5pdf) “estimated by the author to be $119,000, using 1992 data” From infection to death. |
| `survivor_cost` | 20,300 | USD of 1996 a year | [Bozzette and co-authors 2001, New England Journal of Medicine](https://www.nejm.org/doi/full/10.1056/NEJM200103153441107) “the estimated annual expenditure declined from $20,300 per patient in 1996 to $18,300 in 1998” |
| `months_ill` | 37.4 | months | [Hellinger, in Health Care Financing Review 1998](https://www.cms.gov/files/document/98springpg5pdf) “HIV+ Without AIDS T-Cell < 200 \| 12.4” 12.4 months with a very weak immune system and 25 with AIDS. |
| `wage_1997` | 27,426 | USD a year | [Social Security Administration, average wage index](https://www.ssa.gov/oact/cola/AWI.html) “1997 \| 27,426.00” US average wage. |
| `share_working` | 0.7 | share | **Our judgement.** Share who would have worked. Mostly boys and young men, many still at school when infected. |
| `survivor_loss` | 0.5 | share | **Our judgement.** Part of their work that the long survivors lost. Assumed. |
| `care_each` | 136,131 | USD of 1997 a person | `treatment_hiv * cpi(1992, 1997)`  |
| `ill_work_each` | 59,834 | USD of 1997 a person | `months_ill / 12 * wage_1997 * share_working` Lost work in the last three years of illness. |

Standard values from `data/cost_model.toml`: `legal_injury_central` = 0.25, `legal_injury_high` = 0.33, `legal_injury_low` = 0.1, `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Lifetime treatment of HIV | 8,000 infected people, with extra years of care for long survivors. | It is the number of the Institute of Medicine. The study of the cost does not cover the long survival after new drugs came. | Use the number of infected people from the CDC shares. | +$1.22B |
| Lost work while ill | Long survivors lose half of their work for ten years. | No study of the lost work was found. The half is assumed. | Count only the last three years of illness. | −$578M |
| Lifetime treatment of HIV | Clotting factor itself is left out. | They needed it anyway. |  |  |
| Lost work while ill | Lost earnings after death are left out. | Deaths are counted separately. |  |  |

## Lives and injuries

Deaths: 4000 / 5000 / 8000 (low / central / high). About 5,000 haemophiliacs with HIV had died by 2006 (USA Today, reprinted by the Hemophilia Federation).

Serious injuries: 1000 / 3000 / 4765 (low / central / high). About 8,000 infected (6,000 to 9,765) less deaths.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Worldwide infections, including France, Japan and Italy, are not included.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [New York Times, class settlement](https://www.nytimes.com/1997/05/08/business/4-drug-companies-ordered-to-pay-hemophiliacs.html?searchResultPosition=13) | settlement_compensation | USD 670,000,000 (1997) | $100,000 for each of about 6,000 people, from four companies. Prices neither the disease nor the deaths in full. |
| [US House report on the Ricky Ray Fund](https://www.govinfo.gov/content/pkg/CRPT-105hrpt465/html/CRPT-105hrpt465-pt2.htm) | settlement_compensation | USD 750,000,000 (1998) | Federal 'compassionate payments' of $100,000 each. |
| [Hellinger, lifetime cost of treating HIV](https://pubmed.ncbi.nlm.nih.gov/8320787/) | health | USD 119,000 (1992) | One person from infection to death. |
