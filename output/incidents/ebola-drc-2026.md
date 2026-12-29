# Ebola epidemic (Bundibugyo virus), DR Congo and Uganda

`ebola-drc-2026` · biological · started 2026-05 · confidence medium

The largest Ebola outbreak in Congo's history, from a strain with no licensed vaccine, spreading in a conflict zone and still active in December 2026.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $1.08B | $1.45B | $3.74B |
| Loss to society | $1.08B | $1.45B | $3.74B |
| Loss to those harmed, lives and injuries priced | $16B | $40.8B | $180B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Output below the earlier forecast: output_loss | 283.2 | 472.7 | 2,290.8 | 1 | calculated |
| 2 | Health response: response_cleanup | 792.6 | 976.3 | 1,449.9 | 1 | calculated |

### 1. Output below the earlier forecast

The International Monetary Fund cut its forecast for the growth of Congo in 2026 from 5.6 to 5.2 percent between July and December 2026. On an economy of $122.3B (the Fund, October 2026) that is $0.49B. The whole economy is used, mining included. The forecast for mining hardly changed (6.7 to 6.6 percent) and the cut came from the rest of the economy (5.2 to 4.7 percent), so leaving mining out would give nearly the same amount. Nothing is counted for 2027, because the forecast for the whole economy was raised from 5.5 to 5.6 percent. The Fund also names the conflict in the east and the war in the Middle East as causes. Low is the standard range. High is the United Nations figure for the whole continent. This is a shortfall against a path without the epidemic. It is not a loss traced to victims.

| | Formula | Gives | Stored, USD of 2026 |
|---|---|---|---|
| low | `(growth_2026_before - growth_2026_after) * economy_2026 * range_estimate_low` | 293,474,400 | 293,000,000 |
| central | `(growth_2026_before - growth_2026_after) * economy_2026` | 489,124,000 | 489,000,000 |
| high | `continent_loss` | 2,370,000,000 | 2,370,000,000 |

To 2025 US dollars: multiply by 0.9666 (US consumer prices).

### 2. Health response

Money for the response: $820M traced by Africa CDC and $1.2B that had been paid or was being paid. Central is the middle and low is the first figure. High is the standard range on the second, because spending has gone on since November.

| | Formula | Gives | Stored, USD of 2026 |
|---|---|---|---|
| low | `response_traced` | 820,000,000 | 820,000,000 |
| central | `mean(response_traced, response_in_process)` | 1,010,000,000 | 1,010,000,000 |
| high | `response_in_process * range_reported_high` | 1,500,000,000 | 1,500,000,000 |

To 2025 US dollars: multiply by 0.9666 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `continent_loss` | 2,370,000,000 | USD | [UN Development Programme, June 2026](https://www.undp.org/sites/g/files/zskgke326/files/2026-06/ebola-june29_version.pdf) “Total continental real GDP drops by USD 2.37 billion” A forecast made at about 1,000 cases, on the assumption that the virus is contained. Congo in this model: $61.80B of output falls to $60.78B. |
| `growth_2026_before` | 0.056 | a year | [International Monetary Fund, programme review, December 2026](https://www.miragenews.com/imf-approves-more-congo-funding-to-address-1797790/) “Real GDP \| 5.7 \| 5.6 \| 5.2 \| 5.5 \| 5.6” The path: forecast of July 2026 (country report 26/246). |
| `growth_2026_after` | 0.052 | a year | [International Monetary Fund, programme review, December 2026](https://www.miragenews.com/imf-approves-more-congo-funding-to-address-1797790/) “Real GDP \| 5.7 \| 5.6 \| 5.2 \| 5.5 \| 5.6” Forecast of December 2026. |
| `economy_2026` | 122,281,000,000 | USD | [International Monetary Fund, October 2026, via Worldometer](https://www.worldometers.info/gdp/democratic-republic-of-the-congo-gdp) “2026 \| $122,281,000,000 \| 5.2%” Output of Congo at current prices. $92.9B in 2025. |
| `response_traced` | 820,000,000 | USD | [Africa CDC, via Africa Business Insight, November 2026](https://africabusinessinsight.com/drc-faces-us771m-imf-decision-as-ebola-costs-soar/) “Africa CDC could account for about $820 million, including funds already spent” |
| `response_in_process` | 1,200,000,000 | USD | [Africa CDC, via Africa Business Insight, November 2026](https://africabusinessinsight.com/drc-faces-us771m-imf-decision-as-ebola-costs-soar/) “approximately $1.2 billion had either been disbursed or was being disbursed” |

Standard values from `data/cost_model.toml`: `range_estimate_low` = 0.6, `range_reported_high` = 1.25.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Output below the earlier forecast | The loss is the cut in the growth forecast between July and December 2026, for one year. | It is the only published path. The forecast of July was made after the outbreak began in May, so it may already contain part of the loss. | Add the cut in growth outside mining for 2027, 0.9 points on seven tenths of the economy. | +$745M |
| Output below the earlier forecast | The whole cut in the forecast is counted, although the conflict and the war in the Middle East caused part. | No source separates the causes. |  |  |
| Output below the earlier forecast | The model of the UN Development Programme is used as the high value only. | It covers the whole continent and was a forecast. | Use it as the central value. | +$1.82B |
| Health response | Money traced is used and not the $2.9B pledged. | Much of the pledged money is not new. | Use what was paid or being paid. | +$184M |

## Lives and injuries

Deaths: 6847 / 7500 / 12000 (low / central / high). 6,847 confirmed deaths among 13,668 confirmed cases in all countries at 19 December 2026 (South African communicable disease institute). Central and high are our allowance for unrecorded community deaths, which WHO says are occurring.

Serious injuries: 3876 / 3876 / not known (low / central / high). Recovered patients; many have lasting illness.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Ongoing: figures will rise. WHO on 18 December 2026 reported sustained transmission in several provinces.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [UN Development Programme, June 2026 model](https://www.undp.org/sites/g/files/zskgke326/files/2026-06/ebola-june29_version.pdf) | gdp_output | USD 2,370,000,000 (2026) | Forecast made when there were about 1,000 cases. Continental output loss from trade friction, assuming the virus is contained. Congo alone just over $1B in the contained case; up to $3.6B if shocks intensify. No deaths priced. |
| [Africa CDC response needs, via Africa Business Insight](https://africabusinessinsight.com/drc-faces-us771m-imf-decision-as-ebola-costs-soar/) | response_cleanup | USD 1,200,000,000 (2026) | Money disbursed or being disbursed by mid-November 2026; about $820M could be accounted for. The six-month plan asks for $1.3B and pledges total $2.9B, much of it not new. |
