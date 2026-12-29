# SolarWinds Orion supply-chain attack

`solarwinds-orion-2020` · cyber · started 2020-03 · confidence low

Russian intelligence hid a back door in an update of network software installed by up to 18,000 organisations, then broke further into about 100 to 150 of them, including US federal agencies.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $254M | $573M | $2.75B |
| Loss to society | $254M | $573M | $2.75B |
| Loss to those harmed, lives and injuries priced | $254M | $573M | $2.75B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | SolarWinds' own incident costs: response_cleanup | 50.0 | 62.5 | 78.2 | 1 | adopted |
| 2 | Checking for the back door: response_cleanup | 85.5 | 213.9 | 534.7 | 1 | assumed |
| 3 | Cleaning organisations broken into: response_cleanup | 118.8 | 297.0 | 2,138.6 | 1 | assumed |

### 1. SolarWinds' own incident costs

SolarWinds' own incident costs, $3.5 million in 2020 and $49.1 million in 2021. Low and high are the standard range for booked costs (0.8 and 1.25 times).

| | Formula | Gives | Stored, USD of 2021 |
|---|---|---|---|
| low | `(cost_2020 + cost_2021) * range_reported_low` | 42,080,000 | 42,100,000 |
| central | `cost_2020 + cost_2021` | 52,600,000 | 52,600,000 |
| high | `(cost_2020 + cost_2021) * range_reported_high` | 65,750,000 | 65,800,000 |

To 2025 US dollars: multiply by 1.1881 (US consumer prices).

### 2. Checking for the back door

18,000 organisations that had to check for the back door, at an assumed $10,000 each, about a week of an outside specialist. Low and high are the standard range for an amount that rests on our own assumption (0.4 and 2.5 times).

| | Formula | Gives | Stored, USD of 2021 |
|---|---|---|---|
| low | `(orgs * check_central) * range_allowance_low` | 72,000,000 | 72,000,000 |
| central | `orgs * check_central` | 180,000,000 | 180,000,000 |
| high | `(orgs * check_central) * range_allowance_high` | 450,000,000 | 450,000,000 |

To 2025 US dollars: multiply by 1.1881 (US consumer prices).

### 3. Cleaning organisations broken into

100 to 150 organisations were broken into; central takes the middle, 125, at an assumed $2 million each: ten specialists for 20 weeks. Low is the standard for an amount that rests on our own assumption, 0.4 times. High uses 150 organisations and a survey of 2021 in which affected companies put their cost at $12 million on average. Insured losses of $16 to 90 million in all support the lower half.

| | Formula | Gives | Stored, USD of 2021 |
|---|---|---|---|
| low | `mean(broken_low, broken_high) * deep_central * range_allowance_low` | 100,000,000 | 100,000,000 |
| central | `mean(broken_low, broken_high) * deep_central` | 250,000,000 | 250,000,000 |
| high | `broken_high * survey_cost` | 1,800,000,000 | 1,800,000,000 |

To 2025 US dollars: multiply by 1.1881 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `cost_2020` | 3,500,000 | USD | [SolarWinds 10-K, fiscal 2020](https://www.sec.gov/Archives/edgar/data/1739942/000173994221000043/swi-20201231.htm) Incident costs in 2020. |
| `cost_2021` | 49,100,000 | USD | SolarWinds 10-K, fiscal 2021 (no link kept) Incident costs in 2021. No page kept. |
| `orgs` | 18,000 | organisations | [SolarWinds 10-K, fiscal 2020](https://www.sec.gov/Archives/edgar/data/1739942/000173994221000043/swi-20201231.htm) “fewer than 18,000” Customers that could have installed the affected version. |
| `check_central` | 10,000 | USD | **Our judgement.** Allowance. A week of an outside specialist at $250 an hour, or three weeks of own staff. CISA told US agencies to disconnect the product and to look for the back door. |
| `deep_central` | 2,000,000 | USD | **Our judgement.** Allowance. Putting spies out of a network: about ten specialists for 20 weeks at $250 an hour. |
| `broken_low` | 100 | organisations | As in the record summary (about 100 to 150) (no link kept) |
| `broken_high` | 150 | organisations | As in the record summary (about 100 to 150) (no link kept) |
| `survey_cost` | 12,000,000 | USD a company | [Survey of 2021, cited by the Consortium for Information and Software Quality, 2022](https://contextqa.com/wp-assets/a3700920bfd19e70-CPSQ-Report-Nov-22-2.pdf) “the SolarWinds attack cost affected companies an average of $12 million” Companies asked for their own guess. Lost revenue is inside. |

Standard values from `data/cost_model.toml`: `range_allowance_high` = 2.5, `range_allowance_low` = 0.4, `range_reported_high` = 1.25, `range_reported_low` = 0.8.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Checking for the back door | All 18,000 possible installers bear a check cost. | The US agency for cybersecurity told government users to disconnect the product and look for traces, and other users had the same reason to check. | Count only the organisations broken into. *Disputed:* A reviewer would set a common rule, because general patching is left out for Heartbleed but checking is counted here. | −$214M |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in the sources read.

Serious injuries: 0 / 0 / 0 (low / central / high). No serious injuries reported in the sources read.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The value of the stolen information is not priced. The spread between $90 million and $100 billion is the widest in this file.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [BitSight and Kovrr, insured loss](https://www.bitsight.com/blog/the-financial-impact-of-solarwinds-a-cyber-catastrophe-but-insurance-disaster-avoided) | insured | USD 90,000,000 (2021) | Insured response costs only. Government agencies do not buy cyber insurance, so public costs are outside it. |
| [Unnamed experts, via Roll Call](https://rollcall.com/2021/01/11/cleaning-up-solarwinds-hack-may-cost-as-much-as-100-billion/) | total_economic | USD 100,000,000,000 (2021) | Speculation a month after discovery with no calculation. It assumed all 18,000 organisations would rebuild from scratch. It never happened. |
| [CyberCube baseline, US insured loss](https://insights.cybcube.com/hubfs/REPORTS%20and%20RESOURCES%20and%20CASE%20STUDIES/REPORTS%20-%20ARTICLES%20-%20PDFs/Three%20Degrees%20of%20Separation%20Counterfactual%20Analysis%20report.pdf) | insured | USD 15,900,000 (2024) | Modelled US standalone cyber insurance claims for the event as it happened. The same report puts a destructive version aimed at all users at $10.0 billion. |
