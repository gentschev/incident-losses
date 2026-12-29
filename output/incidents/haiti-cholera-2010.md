# Cholera epidemic, Haiti

`haiti-cholera-2010` · biological · started 2010-10 · confidence low

UN peacekeepers from Nepal introduced cholera through untreated sewage from their base into the Artibonite river system.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $233M | $413M | $764M |
| Loss to society | $233M | $413M | $764M |
| Loss to those harmed, lives and injuries priced | $75.7B | $227B | $1.65T |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Treatment of patients: health_care | 201.3 | 334.5 | 568.4 | 1 | calculated |
| 2 | Lost work of patients and relatives: output_loss | 31.3 | 78.1 | 195.8 | 1 | assumed |
| 3 | Lost trade in food and lost visitors: business_interruption | not measured | not measured | not measured | 0.5 |  |

### 1. Treatment of patients

About 820,000 people fell ill. Médecins Sans Frontières treated nearly 200,000 of them for about $60M, which is $300 a patient, and that cost is used for all. Many others were treated in public centres with less staff, or at home, so the cost may be lower; low and high are the standard range.

| | Formula | Gives | Stored, USD of 2014 |
|---|---|---|---|
| low | `cases * msf_cost / msf_patients * range_estimate_low` | 147,600,000 | 148,000,000 |
| central | `cases * msf_cost / msf_patients` | 246,000,000 | 246,000,000 |
| high | `cases * msf_cost / msf_patients * range_estimate_high` | 418,200,000 | 418,000,000 |

To 2025 US dollars: multiply by 1.3599 (US consumer prices).

### 2. Lost work of patients and relatives

Lost work of 820,000 patients and one relative each, seven days at $5 a day. The days and the income are our assumptions, so low and high are the wide standard range. Lost trade in fish and food, and visitors who stayed away, are not included, because no figure was found.

| | Formula | Gives | Stored, USD of 2014 |
|---|---|---|---|
| low | `cases * people_per_case * days_lost * income_per_day * range_allowance_low` | 22,960,000 | 23,000,000 |
| central | `cases * people_per_case * days_lost * income_per_day` | 57,400,000 | 57,400,000 |
| high | `cases * people_per_case * days_lost * income_per_day * range_allowance_high` | 143,500,000 | 144,000,000 |

To 2025 US dollars: multiply by 1.3599 (US consumer prices).

### 3. Lost trade in food and lost visitors

No figure was found.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `cases` | 820,000 | people | [Lemay-Hébert and Freedman, International Journal of Transitional Justice, 2021](https://doi.org/10.1093/ijtj/ijab020) “Over 820,000 people have been infected and 9,792 people have died” |
| `msf_cost` | 60,000,000 | USD | [Médecins Sans Frontières, 2013](https://www.msf.org/haiti-deplorable-conditions-cholera-patients) “MSF has treated nearly 200,000 patients at a total cost of approximately $60 million” October 2010 to early 2013. |
| `msf_patients` | 200,000 | people | [Médecins Sans Frontières, 2013](https://www.msf.org/haiti-deplorable-conditions-cholera-patients) “MSF has treated nearly 200,000 patients at a total cost of approximately $60 million” |
| `days_lost` | 7 | days | **Our judgement.** About three days in a treatment centre and some days to recover. |
| `people_per_case` | 2 | people | **Our judgement.** The patient and one relative who cares for the patient. |
| `income_per_day` | 5 | USD a day | **Our judgement.** Output per worker in Haiti was about $2,000 a year, and most people live on less. |

Standard values from `data/cost_model.toml`: `range_allowance_high` = 2.5, `range_allowance_low` = 0.4, `range_estimate_high` = 1.7, `range_estimate_low` = 0.6.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Treatment of patients | The cost per patient of one large aid group is used for all cases. | It is the only published cost with a number of patients. It treated a quarter of all cases. |  |  |
| the whole record | The $400M plan of the United Nations is not used. | It asks for money for sanitation and support. It does not measure a loss. |  |  |

## Lives and injuries

Deaths: 9792 / 10000 / 30000 (low / central / high). 9,792 reported deaths to 2018; Lemay-Hebert and Freedman say the true toll could be three times as high.

Serious injuries: 329697 / 440000 / 820000 (low / central / high). 329,697 people in hospital in the first two years, out of 604,634 cases (Barzilay and co-authors, New England Journal of Medicine, 2013). Central applies the same share, 55 percent, to all 820,000 cases, less deaths. High is all cases.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The UN claimed immunity from suit, so there is no court valuation of the harm.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [UN 'New Approach' plan, as described by Bartels and co-authors](https://pmc.ncbi.nlm.nih.gov/articles/PMC9105971/) | settlement_compensation | USD 400,000,000 (2016) | A funding request for sanitation and victim support, not a measure of loss. About $20.7M (5.2%) had been raised by June 2020. |
| [World Bank, health cost of eliminating cholera in 16 communes](https://www.worldbank.org/content/dam/Worldbank/document/book_haiti_6oct_print.pdf) | mitigation_post | USD 82,000,000 (2014) | Three-year health spending needed to eliminate the disease; a further $228M for water and sanitation. |
