# Bangladesh Bank heist

`bangladesh-bank-heist-2016` · cyber · started 2016-02-04 · confidence high

North Korean hackers used the central bank's payment credentials to order nearly $1 billion in transfers from its New York Fed account. $101 million left the account and $81 million was not stopped.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $88.5M | $89.1M | $109M |
| Loss to society | $0 | $0 | $0 |
| Loss to those harmed, lives and injuries priced | $88.5M | $89.1M | $109M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Money stolen and not recovered: victim_financial_loss | 88.5 | 89.1 | 108.7 | 0 | adopted |

### 1. Money stolen and not recovered

$81.0 million stolen less about $15 million recovered. High ignores the recovery.

| | Formula | Gives | Stored, USD of 2016 |
|---|---|---|---|
| low | `stolen - recovered` | 66,001,662 | 66,000,000 |
| central | `still_missing` | 66,400,000 | 66,400,000 |
| high | `stolen` | 81,001,662 | 81,000,000 |

To 2025 US dollars: multiply by 1.3414 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `stolen` | 81,001,662 | USD | [New York Supreme Court decision, Bangladesh Bank v. RCBC](https://www.nycourts.gov/Reporter/pdfs/2022/2022_31167.pdf) “four orders totaling $81,001,662.12” Before any recovery. |
| `recovered` | 15,000,000 | USD | [Observer (Bangladesh)](https://observerbd.com/news/587169) About $15 million recovered from a casino operator. |
| `still_missing` | 66,400,000 | USD | [Observer (Bangladesh), amount still missing](https://observerbd.com/news/587169) “about $66.4 million remains unrecovered” |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Money stolen and not recovered | Only the $81 million that was not stopped counts, not the $951 million ordered. | Most of the orders were not carried out and one paid order was sent back. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in the sources read.

Serious injuries: 0 / 0 / 0 (low / central / high). No serious injuries reported in the sources read.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Theft counted at face value to the victim.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [New York Supreme Court decision, Bangladesh Bank v. RCBC](https://www.nycourts.gov/Reporter/pdfs/2022/2022_31167.pdf) | victim_financial_loss | USD 81,001,662 (2016) | Money that reached the thieves' accounts in the Philippines, before any recovery. |
| [US Department of Justice indictment (attempted amount)](https://www.justice.gov/opa/press-release/file/1367701/dl) | other | USD 951,000,000 (2016) | Attempted and not realised. Most of the orders were not carried out. One $20 million order was paid to a bank in Sri Lanka, which flagged it and sent the money back. |
| [Observer (Bangladesh), amount still missing](https://observerbd.com/news/587169) | victim_financial_loss | USD 66,400,000 (2016) | After $15 million was recovered from a casino operator in the Philippines. |
