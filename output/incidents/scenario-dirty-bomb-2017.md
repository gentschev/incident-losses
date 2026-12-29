# Modelled: radiological dispersal device in New York City (Sandia, cited by GAO)

`scenario-dirty-bomb-2017` · terrorism_cbrn · started 2017 · confidence low

A dirty bomb using a large or a small radioactive source; loss comes from evacuation, relocation and clean-up.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $31.5B | $39.4B | $39.4B |
| Loss to society | $31.5B | $39.4B | $39.4B |
| Loss to those harmed, lives and injuries priced | $31.5B | $47B | $60.7B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | National output, evacuation and clean-up: output_loss | 31,521.8 | 39,402.3 | 39,402.3 | 1 | adopted |

### 1. National output, evacuation and clean-up

As published for national output; includes relocation of about 12,000-14,000 people and clean-up. No independent build-up.

| | Formula | Gives | Stored, USD of 2017 |
|---|---|---|---|
| low | `small_source` | 24,000,000,000 | 24,000,000,000 |
| central | `large_source` | 30,000,000,000 | 30,000,000,000 |
| high | `large_source` | 30,000,000,000 | 30,000,000,000 |

To 2025 US dollars: multiply by 1.3134 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `small_source` | 24,000,000,000 | USD | [US GAO-19-468, citing Sandia 2017 and 2018](https://www.gao.gov/assets/gao-19-468.pdf) “the socioeconomic impact on the national gross domestic product would be approximately $30 billion” |
| `large_source` | 30,000,000,000 | USD | [US GAO-19-468, citing Sandia 2017 and 2018](https://www.gao.gov/assets/gao-19-468.pdf) “the socioeconomic impact on the national gross domestic product would be approximately $30 billion” |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| National output, evacuation and clean-up | The published national output effect is adopted with no build-up of our own. | No independent build-up was made. One expert thought it understated. |  |  |
| National output, evacuation and clean-up | The large source is central and high, the small source is low. | These are the two cases the study models. |  |  |

## Lives and injuries

Deaths: 0 / 1500 / 1500 (low / central / high). No prompt radiation deaths. About 1,500 (large source) or 800 (small source) deaths from evacuation, scaled from Fukushima.

Serious injuries: not known (low / central / high). No count compiled.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Conditional on the event. No published probability was found.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [US GAO-19-468, citing Sandia 2017 and 2018](https://www.gao.gov/assets/gao-19-468.pdf) | gdp_output | USD 30,000,000,000 (2017) | Large source about $30B, small source about $24B: a source with far less material costs almost as much. No probability and no uncertainty range. One expert thought it understated. |
