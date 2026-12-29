# Silicon Valley Bank, Signature Bank and First Republic failures

`us-regional-banks-2023` · financial_market · started 2023-03-10 · confidence high

Three large US banks failed after depositors withdrew money at record speed once losses on long-dated bonds became known.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $33.3B | $37.5B | $39.8B |
| Loss to society | $0 | $0 | $0 |
| Loss to those harmed, lives and injuries priced | $33.3B | $37.5B | $39.8B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Loss of the deposit insurance fund: victim_financial_loss | 33,282.4 | 37,508.7 | 39,833.2 | 0 | calculated |
| 2 | Bondholders of the failed banks: victim_financial_loss | not measured | not measured | not measured | 0 |  |

### 1. Loss of the deposit insurance fund

Loss to the deposit insurance fund of the Federal Deposit Insurance Corporation. High: $22.1B plus $15.6B. Central: the same, with the $18.9B for uninsured deposits replaced by the later $16.7B. Low: first estimates of $18.5B plus $13B. Most of it is the fall in value of bonds after interest rates rose, so it is a transfer.

| | Formula | Gives | Stored, USD of 2023 |
|---|---|---|---|
| low | `first_two_banks + first_republic` | 31,500,000,000 | 31,500,000,000 |
| central | `svb_signature - uninsured_2024 + uninsured_later + first_republic_final` | 35,500,000,000 | 35,500,000,000 |
| high | `svb_signature + first_republic_final` | 37,700,000,000 | 37,700,000,000 |

To 2025 US dollars: multiply by 1.0566 (US consumer prices).

### 2. Bondholders of the failed banks

Holders of the bonds of the three failed bank groups lost most of their money. No total was compiled. Share prices are never counted.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `svb_signature` | 22,100,000,000 | USD | [Federal Deposit Insurance Corporation, annual report 2024](https://www.fdic.gov/financial-reports/2024-annual-report-full-report.pdf) “Of the estimated total cost of $22.1 billion” Silicon Valley Bank $19.4B and Signature $2.7B, at 30 September 2024. |
| `uninsured_2024` | 18,900,000,000 | USD | [Federal Deposit Insurance Corporation, annual report 2024](https://www.fdic.gov/financial-reports/2024-annual-report-full-report.pdf) “approximately $18.9 billion is attributable to the protection of uninsured deposits” Part of the $22.1B. |
| `uninsured_later` | 16,700,000,000 | USD | [FDIC, page on the special assessment](https://www.fdic.gov/deposit/insurance/assessments/specialassessment-psrd.html) “that must be recovered through the special assessment is approximately $16.7 billion” A later and lower estimate of the same part. |
| `first_republic_final` | 15,600,000,000 | USD | [Federal Deposit Insurance Corporation, annual report 2024](https://www.fdic.gov/financial-reports/2024-annual-report-full-report.pdf) “$15.6 billion” |
| `first_two_banks` | 18,500,000,000 | USD | [Chairman of the FDIC, testimony to the Senate, 18 May 2023](https://www.banking.senate.gov/imo/media/doc/Gruenberg%20Testimony%205-18-23.pdf) “Of that estimated total cost of $18.5 billion” First estimate. |
| `first_republic` | 13,000,000,000 | USD | [Chairman of the FDIC, testimony to the Senate, 18 May 2023](https://www.banking.senate.gov/imo/media/doc/Gruenberg%20Testimony%205-18-23.pdf) “an additional $13 billion in loss from the subsequent closure of First Republic Bank” First estimate. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Loss of the deposit insurance fund | The later estimate for uninsured deposits replaces the one in the annual report. | It is the latest figure. | Use the annual report as it stands. | +$2.32B |
| Loss of the deposit insurance fund | None of it is a loss to society. | Most of it is the fall in value of bonds after interest rates rose. It is a transfer. |  |  |
| Bondholders of the failed banks | Not measured. | No total was compiled. |  |  |
| the whole record | Losses of shareholders are left out. | Share prices are never counted. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No direct deaths in the sources read. Suicides linked to the losses were not researched.

Serious injuries: 0 / 0 / 0 (low / central / high). 0 because the kind of event rules it out: a money loss with no physical harm.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Most of the underlying loss is a fall in bond values caused by higher interest rates, which is a revaluation. Laeven and Valencia do not count the episode as systemic, so there is no output loss for it.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [FDIC 2024 Annual Report (Silicon Valley Bank and Signature)](https://www.fdic.gov/financial-reports/2024-annual-report-full-report.pdf) | victim_financial_loss | USD 22,100,000,000 (2023) | Loss to the deposit insurance fund on two banks as of 30 September 2024. Most is charged to other banks through a special assessment. |
| [FDIC 2024 Annual Report (First Republic)](https://www.fdic.gov/financial-reports/2024-annual-report-full-report.pdf) | victim_financial_loss | USD 15,600,000,000 (2023) | Final estimated loss to the fund on First Republic. |
| [FDIC chairman's Senate testimony, May 2023](https://www.banking.senate.gov/imo/media/doc/Gruenberg%20Testimony%205-18-23.pdf) | victim_financial_loss | USD 18,500,000,000 (2023) | First estimate for Silicon Valley Bank and Signature only. |
| [FDIC special assessment page](https://www.fdic.gov/deposit/insurance/assessments/specialassessment-psrd.html) | victim_financial_loss | USD 16,700,000,000 (2023) | Later, lower estimate of the part caused by covering uninsured deposits. Compare with $18.9 billion in the 2024 report. |
