# Hyundai and Kia Theta II engine failures

`hyundai-kia-theta-engine-2015` · product_health · started 2015-09 · confidence medium

Engines in more than 4 million cars could seize or catch fire. Provisions were raised five times over seven years as failure rates beat each forecast.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $6.4B | $8B | $10B |
| Loss to society | $6.4B | $8B | $10B |
| Loss to those harmed, lives and injuries priced | $6.4B | $8B | $10B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Repairs and longer warranties: response_cleanup | 6,397.4 | 7,999.4 | 10,001.9 | 1 | calculated |

### 1. Repairs and longer warranties

Money that Hyundai and Kia set aside for engine repairs, warning sensors and longer warranties, added year by year from 2015 to 2022: 0.16, 0.39, 0.46, 0.83, 2.84 and 2.90 trillion won (table by Samsung Securities, October 2022). The 0.07 trillion paid to settle lawsuits is left out, and penalties are not in the table. The price year is the middle of the provisions, weighted by size. Low and high are the standard range for amounts booked by those who bore the cost. Additions after 2022 are not included.

| | Formula | Gives | Stored, KRW of 2020 |
|---|---|---|---|
| low | `range_reported_low * (provision_2015 + provision_2017 + provision_2018 + provision_2019 + provision_2020 + provision_2022)` | 6,072,320,000,000 | 6,070,000,000,000 |
| central | `provision_2015 + provision_2017 + provision_2018 + provision_2019 + provision_2020 + provision_2022` | 7,590,400,000,000 | 7,590,000,000,000 |
| high | `range_reported_high * (provision_2015 + provision_2017 + provision_2018 + provision_2019 + provision_2020 + provision_2022)` | 9,488,000,000,000 | 9,490,000,000,000 |

To 2025 US dollars: divide by 1,180 KRW for a dollar, then multiply by 1.2439 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `provision_2015` | 160,000,000,000 | KRW | [Samsung Securities, table of engine recalls, October 2022](https://www.samsungpop.com/common.do?cmd=down&contentType=application%2Fpdf&fileName=2020%2F2022101815010862K_02_04.pdf&inlineYn=Y&saveKey=research.pdf) “충당금 \| 1,600억원 추정” Hyundai 160 billion, marked as an estimate in the table. Nothing for Kia. |
| `provision_2017` | 390,000,000,000 | KRW | [Samsung Securities, table of engine recalls, October 2022](https://www.samsungpop.com/common.do?cmd=down&contentType=application%2Fpdf&fileName=2020%2F2022101815010862K_02_04.pdf&inlineYn=Y&saveKey=research.pdf) Hyundai 220 billion and Kia 170 billion. |
| `provision_2018` | 460,000,000,000 | KRW | [Samsung Securities, table of engine recalls, October 2022](https://www.samsungpop.com/common.do?cmd=down&contentType=application%2Fpdf&fileName=2020%2F2022101815010862K_02_04.pdf&inlineYn=Y&saveKey=research.pdf) Hyundai 150 billion for engines and 150 billion for a warning sensor. Kia 60 billion and 100 billion. |
| `provision_2019` | 834,000,000,000 | KRW | [Samsung Securities, table of engine recalls, October 2022](https://www.samsungpop.com/common.do?cmd=down&contentType=application%2Fpdf&fileName=2020%2F2022101815010862K_02_04.pdf&inlineYn=Y&saveKey=research.pdf) Hyundai 554 billion and Kia 280 billion. The 66 billion that the two paid to settle lawsuits is left out. |
| `provision_2020` | 2,842,000,000,000 | KRW | [Samsung Securities, table of engine recalls, October 2022](https://www.samsungpop.com/common.do?cmd=down&contentType=application%2Fpdf&fileName=2020%2F2022101815010862K_02_04.pdf&inlineYn=Y&saveKey=research.pdf) “충당금 \| 1조 7,758억원” Hyundai 1,775.8 billion and Kia 1,066.2 billion. |
| `provision_2022` | 2,904,400,000,000 | KRW | [Samsung Securities, table of engine recalls, October 2022](https://www.samsungpop.com/common.do?cmd=down&contentType=application%2Fpdf&fileName=2020%2F2022101815010862K_02_04.pdf&inlineYn=Y&saveKey=research.pdf) “충당금 \| 1조 3,602억원” Hyundai 1,360.2 billion and Kia 1,544.2 billion. |
| `settlements` | 66,000,000,000 | KRW | [Samsung Securities, table of engine recalls, October 2022](https://www.samsungpop.com/common.do?cmd=down&contentType=application%2Fpdf&fileName=2020%2F2022101815010862K_02_04.pdf&inlineYn=Y&saveKey=research.pdf) “화해보상금 \| 460억원” Hyundai 46 billion and Kia 20 billion in 2019. Used only for an alternative. |
| `cumulative_bell` | 8,000,000,000,000 | KRW | [The Bell, 31 October 2022](https://www.thebell.co.kr/front/newsview.asp?key=202210311526424160106878) About 8 trillion in all. The Bell has 2.1 trillion for Hyundai in 2020, where the table has 1.8 trillion. Used only for an alternative. |

Standard values from `data/cost_model.toml`: `range_reported_high` = 1.25, `range_reported_low` = 0.8.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Repairs and longer warranties | Money set aside stands for money spent. | The makers publish provisions and not the cost of repairs done. | Use the total of about 8 trillion won given by The Bell, a Korean business newspaper. *Disputed:* A reviewer would say that a provision is a forecast. It was raised five times after 2015, so it may also be too low. | +$432M |
| Repairs and longer warranties | All of it counts as a loss to society. | Repairs and new engines use up labour and materials. |  |  |
| Repairs and longer warranties | The money paid to settle lawsuits is left out. | It is a different kind of cost, and it went to owners as compensation. | Add it. | +$69.6M |

## Lives and injuries

Deaths: not known (low / central / high). not sourced

Serious injuries: not known (low / central / high). not sourced

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Samsung Securities](https://www.samsungpop.com/common.do?cmd=down&contentType=application%2Fpdf&fileName=2020%2F2022101815010862K_02_04.pdf&inlineYn=Y&saveKey=research.pdf) | response_cleanup | KRW 7,660,000,000,000 (2020) | Sum of provisions 2015-2022: Hyundai 4.42 trillion won, Kia 3.24 trillion won. Includes some settlement money |
