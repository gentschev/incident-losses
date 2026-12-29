# US Office of Personnel Management breach

`opm-breach-2015` · cyber · started 2015-06 · confidence medium

Spies stole background-check files and personnel records on about 22 million people. The start date used here is the public disclosure; the intrusion began earlier.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $463M | $540M | $976M |
| Loss to society | $463M | $540M | $976M |
| Loss to those harmed, lives and injuries priced | $463M | $540M | $976M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Identity protection for affected people: response_cleanup | 462.8 | 539.8 | 975.7 | 1 | adopted |

### 1. Identity protection for affected people

Low: paid by November 2018. Central: obligated by then. High: contract ceilings reported by CISA.

| | Formula | Gives | Stored, USD of 2018 |
|---|---|---|---|
| low | `paid` | 361,000,000 | 361,000,000 |
| central | `obligated` | 421,000,000 | 421,000,000 |
| high | `ceilings` | 761,000,000 | 761,000,000 |

To 2025 US dollars: multiply by 1.2821 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `paid` | 361,000,000 | USD | [US Government Accountability Office, GAO-19-230](https://www.gao.gov/assets/gao-19-230.pdf) “OPM paid out approximately $361 million” Paid by November 2018. |
| `obligated` | 421,000,000 | USD | [US Government Accountability Office, GAO-19-230](https://www.gao.gov/assets/gao-19-230.pdf) Obligated by November 2018. |
| `ceilings` | 761,000,000 | USD | [US Cybersecurity and Infrastructure Security Agency (CISA), cost of cyber incidents review](https://www.cisa.gov/sites/default/files/publications/CISA-OCE_Cost_of_Cyber_Incidents_Study-FINAL_508.pdf) “brings the total direct cost of the OPM breach to approximately $761 million to date” Adds contract ceilings, not payments. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Identity protection for affected people | Money obligated is the central case. | Ceilings are not what was paid. | Use money paid. | −$76.9M |
| the whole record | The intelligence loss is left out. | It is probably the larger harm and is not priced. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in the sources read.

Serious injuries: 0 / 0 / 0 (low / central / high). No serious injuries reported in the sources read.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

GAO found 61 insurance claims paid for a total of $112,000, so measurable identity theft was tiny next to the cost of the monitoring. The intelligence loss is probably the larger harm and is not priced.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [US Cybersecurity and Infrastructure Security Agency (CISA), cost of cyber incidents review](https://www.cisa.gov/sites/default/files/publications/CISA-OCE_Cost_of_Cyber_Incidents_Study-FINAL_508.pdf) | response_cleanup | USD 761,000,000 (2019) | Adds the ceilings of credit monitoring contracts, not what was paid. |
| [US Government Accountability Office, GAO-19-230](https://www.gao.gov/assets/gao-19-230.pdf) | response_cleanup | USD 361,000,000 (2018) | Actual payments up to November 2018 for identity theft services. OPM had obligated about $421 million. |
