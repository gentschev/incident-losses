# US mortgage and mortgage-bond settlements (class of cases)

`us-mortgage-settlements-2010` · misconduct_legal · started 2010 · confidence low

US and state authorities and investors made banks pay for selling bad mortgages and bonds built on them.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $3.21B | $9.64B | $32.1B |
| Loss to society | $3.21B | $9.64B | $32.1B |
| Loss to those harmed, lives and injuries priced | $3.21B | $9.64B | $32.1B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Legal cost of the settlements: legal_admin | 3,213.1 | 9,639.3 | 32,131.1 | 1 | assumed |

### 1. Legal cost of the settlements

Rule of this data set for fines and settlements: 3 percent (1 to 10 percent) of the $232.5B in two Good Jobs First groups of cases for lawyers, investigations and administration. The fine itself is a transfer and is not counted.

| | Formula | Gives | Stored, USD of 2013 |
|---|---|---|---|
| low | `(toxic_securities+mortgage_abuses)*legal_other_low` | 2,325,289,958 | 2,325,000,000 |
| central | `(toxic_securities+mortgage_abuses)*legal_other_central` | 6,975,869,873 | 6,975,000,000 |
| high | `(toxic_securities+mortgage_abuses)*legal_other_high` | 23,252,899,577 | 23,250,000,000 |

To 2025 US dollars: multiply by 1.3820 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `toxic_securities` | 148,424,000,000 | USD | [Good Jobs First, The High Cost of Misconduct, 2024](https://goodjobsfirst.org/wp-content/uploads/2024/04/The-High-Cost-of-Misconduct-Corporate-Penalties-Reach-the-Trillion-Dollar-Mark.pdf) “Toxic Securities $148,424,000,000” All penalties and settlements since 2000 for mortgage-backed and similar securities. |
| `mortgage_abuses` | 84,104,995,766 | USD | [Good Jobs First, The High Cost of Misconduct, 2024](https://goodjobsfirst.org/wp-content/uploads/2024/04/The-High-Cost-of-Misconduct-Corporate-Penalties-Reach-the-Trillion-Dollar-Mark.pdf) “Mortgage Abuses $84,104,995,766” Penalties for abuses in lending and foreclosure. Separate from the other figure. |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Legal cost of the settlements | Use the two groups in one tracker | They are separate groups in the same source and match the subject of the record. | Use the wider tallies of all bank penalties, $243 billion or $321 billion, which cover any conduct | not worked out |
| Legal cost of the settlements | Apply the usual 3 percent to very large settlements | It is the rule for all fines in the data set. No figure for the real legal cost of these cases was read. | Use the low rate, because legal cost does not grow in line with a settlement | −$6.43B |
| Legal cost of the settlements | Price the whole sum at 2013 | The settlements ran for many years. No reason on record for the year. | Spread the settlements over their own years | not worked out |
| the whole record | Count only the legal cost in this record | The harm to borrowers and bond buyers is in the global financial crisis record and must not be added twice. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No direct deaths in the sources read. Suicides linked to the losses were not researched.

Serious injuries: 0 / 0 / 0 (low / central / high). 0 because the kind of event rules it out: business misconduct with no physical harm.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The harm behind these cases is in the global financial crisis record. The settlements move money and must not be added to it. Only an assumed legal cost is counted here. This is a class of many cases, not one event.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Good Jobs First, Violation Tracker report (toxic securities)](https://goodjobsfirst.org/wp-content/uploads/2024/04/The-High-Cost-of-Misconduct-Corporate-Penalties-Reach-the-Trillion-Dollar-Mark.pdf) | fine_penalty | USD 148,400,000,000 (2015) | All penalties and settlements since 2000 for mortgage-backed and similar securities. |
| [Good Jobs First, Violation Tracker report (mortgage abuses)](https://goodjobsfirst.org/wp-content/uploads/2024/04/The-High-Cost-of-Misconduct-Corporate-Penalties-Reach-the-Trillion-Dollar-Mark.pdf) | fine_penalty | USD 84,100,000,000 (2013) | Penalties for abuses in lending and foreclosure. Separate from the figure above. |
| [US Department of Justice (Bank of America)](https://www.justice.gov/archives/opa/pr/bank-america-pay-1665-billion-historic-justice-department-settlement-financial-fraud-leading) | fine_penalty | USD 16,650,000,000 (2014) | Largest single settlement. Includes about $7 billion of help to borrowers, some of which the bank would have given anyway. |
| [Boston Consulting Group](https://web-assets.bcg.com/img-src/BCG-Staying-the-Course-in-Banking-Mar-2017_tcm9-146794.pdf) | fine_penalty | USD 321,000,000,000 (2016) | All penalties on banks worldwide since the crisis, for any conduct. |
| [MarketWatch](https://www.marketwatch.com/story/banks-have-been-fined-a-staggering-243-billion-since-the-financial-crisis-2018-02-20) | fine_penalty | USD 243,000,000,000 (2017) | Another tally of bank penalties; $76 billion for Bank of America. The three tallies overlap. |
