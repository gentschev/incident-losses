# Northeast blackout

`northeast-blackout-1965` · power_infrastructure · started 1965-11-09 · confidence low

A relay setting triggered a cascade affecting 30 million people.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $511M | $1.02B | $2.04B |
| Loss to society | $511M | $1.02B | $2.04B |
| Loss to those harmed, lives and injuries priced | $511M | $1.02B | $2.04B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Lost output: output_loss | 510.9 | 1,021.8 | 2,043.6 | 1 | adopted |

### 1. Lost output

Only published figure, in a Congressional Research Service report of 1979. It does not say how it was made. Low is half and high is double, our range.

| | Formula | Gives | Stored, USD of 1965 |
|---|---|---|---|
| low | `published * half` | 50,000,000 | 50,000,000 |
| central | `published` | 100,000,000 | 100,000,000 |
| high | `published * double` | 200,000,000 | 200,000,000 |

To 2025 US dollars: multiply by 10.2178 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `published` | 100,000,000 | USD | [CRS committee print](https://www.govinfo.gov/content/pkg/CPRT-95HPRT28784/pdf/CPRT-95HPRT28784.pdf) “These are estimated at $100 million, but the method used to compute the estimate and the items included are unknown” No method given. |
| `half` | 0.5 | factor | **Our judgement.** Low is half, our range. |
| `double` | 2 | factor | **Our judgement.** High is double, our range. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Lost output | The only published figure is used. | No other was found. The source says its method is unknown. |  |  |
| the whole record | The range is half to double. | It is our range; no data set it. |  |  |

## Lives and injuries

Deaths: not known (low / central / high). not sourced

Serious injuries: not known (low / central / high). not sourced

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [CRS committee print](https://www.govinfo.gov/content/pkg/CPRT-95HPRT28784/pdf/CPRT-95HPRT28784.pdf) | total_economic | USD 100,000,000 (1965) | No method. |
