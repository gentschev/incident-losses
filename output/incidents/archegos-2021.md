# Archegos Capital Management default

`archegos-2021` · financial_market · started 2021-03-26 · confidence high

A family office with hidden, highly leveraged share positions defaulted, and its banks lost money selling the shares.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $11.9B | $12.5B | $12.5B |
| Loss to society | $0 | $0 | $0 |
| Loss to those harmed, lives and injuries priced | $11.9B | $12.5B | $12.5B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Losses of the five banks: victim_financial_loss | 11,881.1 | 12,475.2 | 12,475.2 | 0 | calculated |

### 1. Losses of the five banks

Sum of the five banks in a chart of the European Securities and Markets Authority: $5.5B, $2.9B, $0.9B, $0.9B and $0.3B. The other side of the trades gained it, so it is a transfer. The family office's own loss was mostly paper gains and is not counted.

| | Formula | Gives | Stored, USD of 2021 |
|---|---|---|---|
| low | `reported_minimum` | 10,000,000,000 | 10,000,000,000 |
| central | `credit_suisse + nomura + morgan_stanley + ubs + mitsubishi` | 10,500,000,000 | 10,500,000,000 |
| high | `credit_suisse + nomura + morgan_stanley + ubs + mitsubishi` | 10,500,000,000 | 10,500,000,000 |

To 2025 US dollars: multiply by 1.1881 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `reported_minimum` | 10,000,000,000 | USD | [European Securities and Markets Authority, 2022, chart 1](https://www.esma.europa.eu/sites/default/files/library/esma50-165-2096_leverage_and_derivatives_the_case_of_archegos.pdf) “More than USD 10bn in losses” |
| `credit_suisse` | 5,500,000,000 | USD | [European Securities and Markets Authority, 2022, chart 1](https://www.esma.europa.eu/sites/default/files/library/esma50-165-2096_leverage_and_derivatives_the_case_of_archegos.pdf) “Reported losses in USD bn as of April 2021” Bar CS: 5.5. |
| `nomura` | 2,900,000,000 | USD | [European Securities and Markets Authority, 2022, chart 1](https://www.esma.europa.eu/sites/default/files/library/esma50-165-2096_leverage_and_derivatives_the_case_of_archegos.pdf) “Reported losses in USD bn as of April 2021” Bar Nomura: 2.9. |
| `morgan_stanley` | 900,000,000 | USD | [European Securities and Markets Authority, 2022, chart 1](https://www.esma.europa.eu/sites/default/files/library/esma50-165-2096_leverage_and_derivatives_the_case_of_archegos.pdf) “Reported losses in USD bn as of April 2021” Bar MS: 0.9. |
| `ubs` | 900,000,000 | USD | [European Securities and Markets Authority, 2022, chart 1](https://www.esma.europa.eu/sites/default/files/library/esma50-165-2096_leverage_and_derivatives_the_case_of_archegos.pdf) “Reported losses in USD bn as of April 2021” Bar UBS: 0.9. |
| `mitsubishi` | 300,000,000 | USD | [European Securities and Markets Authority, 2022, chart 1](https://www.esma.europa.eu/sites/default/files/library/esma50-165-2096_leverage_and_derivatives_the_case_of_archegos.pdf) “Reported losses in USD bn as of April 2021” Bar Mitsu: 0.3. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Losses of the five banks | Only the losses of the banks count. | The own loss of the family office was mostly paper gains. |  |  |
| Losses of the five banks | None of it is a loss to society. | The other side of the trades gained it. |  |  |
| the whole record | The fall of more than $100B in the shares it held is left out. | It is a change in prices and not a loss of anything real. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No direct deaths in the sources read. Suicides linked to the losses were not researched.

Serious injuries: 0 / 0 / 0 (low / central / high). 0 because the kind of event rules it out: a money loss with no physical harm.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The fall of more than $100 billion in the shares the fund held is a revaluation and is excluded.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [European Securities and Markets Authority](https://www.esma.europa.eu/sites/default/files/library/esma50-165-2096_leverage_and_derivatives_the_case_of_archegos.pdf) | victim_financial_loss | USD 10,000,000,000 (2021) | Direct losses reported by banks, from company disclosures. |
| [Credit Suisse special committee report](https://www.sec.gov/Archives/edgar/data/1159510/000137036821000064/a210729-ex992.htm) | victim_financial_loss | USD 5,500,000,000 (2021) | Credit Suisse only; inside the total above. |
