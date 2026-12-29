# Danske Bank Estonia money laundering

`danske-estonia-2007` · misconduct_legal · started 2018-09 · confidence low

A small branch moved about 200 billion euros for foreign customers, much of it suspicious.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $22.7M | $68M | $227M |
| Loss to society | $22.7M | $68M | $227M |
| Loss to those harmed, lives and injuries priced | $22.7M | $68M | $227M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Legal cost of the US forfeiture: legal_admin | 22.7 | 68.0 | 226.5 | 1 | assumed |

### 1. Legal cost of the US forfeiture

Rule of this data set for fines and settlements: 3 percent (1 to 10 percent) of the $2.1B US forfeiture for lawyers, investigations and administration. The fine itself is a transfer and is not counted.

| | Formula | Gives | Stored, USD of 2022 |
|---|---|---|---|
| low | `forfeiture*legal_other_low` | 20,590,000 | 20,590,000 |
| central | `forfeiture*legal_other_central` | 61,770,000 | 61,770,000 |
| high | `forfeiture*legal_other_high` | 205,900,000 | 205,900,000 |

To 2025 US dollars: multiply by 1.1001 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `forfeiture` | 2,059,000,000 | USD | [US Department of Justice, 2022](https://www.justice.gov/opa/pr/us-transfers-50m-forfeited-assets-republic-estonia-recognition-assistance-danske-bank) “Danske Bank agreed to forfeit $2.059 billion” |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| the whole record | Do not count the 200 billion euros that passed through the branch | It is a flow of payments. The victims' losses belong to the crimes behind the money and cannot be measured from the flow. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No direct deaths in the sources read. Suicides linked to the losses were not researched.

Serious injuries: 0 / 0 / 0 (low / central / high). 0 because the kind of event rules it out: business misconduct with no physical harm.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Laundering hides the proceeds of other crimes; their victims' losses belong to those crimes and cannot be measured from the flow. Reports that treat 200 billion euros as a loss are wrong. Dated by when it was found or collapsed; the conduct began in 2007.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Danske Bank](https://danskebank.com/-/media/danske-bank-com/file-cloud/2018/9/speech-from-conference-call-about-the-findings-of-the-estonia-investigations.pdf) | other | EUR 200,000,000,000 (2015) | All payments by 15,000 customers over nine years. The bank could not say how much was suspicious. A flow, not a loss. |
| [US Department of Justice](https://www.justice.gov/opa/pr/us-transfers-50m-forfeited-assets-republic-estonia-recognition-assistance-danske-bank) | fine_penalty | USD 2,059,000,000 (2022) | Forfeiture. A transfer. |
| [LexisNexis Risk Solutions](https://lexisnexisrisk.com/en-us/business-services/press-room/2023/crime-compliance-costs) | mitigation_pre | USD 206,000,000,000 (2023) | Yearly spending worldwide by all financial firms to prevent financial crime, scaled up from a survey of 1,181 staff. The publisher sells compliance software. It is not spending by Danske Bank. |
