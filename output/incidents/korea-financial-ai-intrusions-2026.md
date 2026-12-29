# AI-agent-assisted intrusions at Korean financial firms

`korea-financial-ai-intrusions-2026` · ai_automation · started 2026-09-30 · confidence low

Forty incidents at 37 firms were reported in five weeks; about 473,000 records exposed and about KRW1bn stolen.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $679,537 | $679,537 | $679,537 |
| Loss to society | $0 | $0 | $0 |
| Loss to those harmed, lives and injuries priced | $679,537 | $679,537 | $679,537 |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Money stolen from financial firms: victim_financial_loss | 0.7 | 0.7 | 0.7 | 0 | adopted |
| 2 | Investigation, repair and notices: response_cleanup | not measured | not measured | not measured | not known |  |

### 1. Money stolen from financial firms

Amount stolen according to the Financial Services Commission.

| | Formula | Gives | Stored, KRW of 2026 |
|---|---|---|---|
| low | `stolen` | 1,000,000,000 | 1,000,000,000 |
| central | `stolen` | 1,000,000,000 | 1,000,000,000 |
| high | `stolen` | 1,000,000,000 | 1,000,000,000 |

To 2025 US dollars: divide by 1,422 KRW for a dollar, then multiply by 0.9666 (US consumer prices).

### 2. Investigation, repair and notices

Investigation and repair at 37 firms and notices for about 473,000 records. No figure was found; the earlier 30 billion won was our allowance.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `stolen` | 1,000,000,000 | KRW | [Financial Services Commission](https://fsc.go.kr/comm/getFile?fileNo=1&fileTy=ATTACH&srvcId=BBSTY1&upperNo=88092) “loss of funds amounting to a total of about KRW1 billion” About 1 billion won, at smaller firms. Not all 40 incidents are shown to be AI. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Money stolen from financial firms | The whole reported theft is used, although not every incident is shown to have used AI. | No reason on record. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in sources opened.

Serious injuries: 0 / 0 / 0 (low / central / high). None reported in sources opened.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Financial Services Commission](https://fsc.go.kr/comm/getFile?fileNo=1&fileTy=ATTACH&srvcId=BBSTY1&upperNo=88092) | victim_financial_loss | KRW 1,000,000,000 (2026) | Funds stolen at smaller firms; excludes response cost; not all 40 incidents shown to be AI |
