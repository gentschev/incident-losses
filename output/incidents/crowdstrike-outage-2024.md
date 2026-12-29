# CrowdStrike faulty update outage

`crowdstrike-outage-2024` · software_it · started 2024-07-19 · confidence low

A defective CrowdStrike sensor update crashed Windows machines worldwide, grounding flights and disrupting hospitals and banks.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $5.58B | $8.15B | $15.4B |
| Loss to society | $3.74B | $5.46B | $10.3B |
| Loss to those harmed, lives and injuries priced | $5.58B | $8.15B | $15.4B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Lost income of customers: business_interruption | 3,694.7 | 5,379.1 | 10,160.5 | 0.5 | calculated |
| 2 | Added spending on repair and care: response_cleanup | 1,888.4 | 2,771.0 | 5,234.2 | 1 | calculated |

### 1. Lost income of customers

Lost income. Parametrix, an insurer's model, gives $5.4 billion for the Fortune 500. The US brought in 68 percent of CrowdStrike's revenue, so central is $5.4 billion divided by 0.68, $7.9 billion. 66 percent of that is taken as lost income, the share in Delta's figures: $380 million of revenue less $50 million of fuel saved, against $170 million of added expense. Low is the Fortune 500 alone and high the $15 billion global forecast made five days after the event. Many rivals were down at the same time and much work was caught up later, so half is a loss to society.

| | Formula | Gives | Stored, USD of 2024 |
|---|---|---|---|
| low | `fortune_500 * ((delta_revenue - delta_fuel) / (delta_revenue - delta_fuel + delta_expense))` | 3,564,000,000 | 3,600,000,000 |
| central | `fortune_500 / us_share * ((delta_revenue - delta_fuel) / (delta_revenue - delta_fuel + delta_expense))` | 5,241,176,471 | 5,241,176,471 |
| high | `global_forecast * ((delta_revenue - delta_fuel) / (delta_revenue - delta_fuel + delta_expense))` | 9,900,000,000 | 9,900,000,000 |

To 2025 US dollars: multiply by 1.0263 (US consumer prices).

### 2. Added spending on repair and care

Added spending on repair work, overtime and stranded customers: the other 34 percent of the same totals. Central is $2.7 billion. No measured global figure exists. Later insured estimates fell, which suggests the $15 billion forecast was too high.

| | Formula | Gives | Stored, USD of 2024 |
|---|---|---|---|
| low | `fortune_500 * (1 - ((delta_revenue - delta_fuel) / (delta_revenue - delta_fuel + delta_expense)))` | 1,836,000,000 | 1,840,000,000 |
| central | `fortune_500 / us_share * (1 - ((delta_revenue - delta_fuel) / (delta_revenue - delta_fuel + delta_expense)))` | 2,700,000,000 | 2,700,000,000 |
| high | `global_forecast * (1 - ((delta_revenue - delta_fuel) / (delta_revenue - delta_fuel + delta_expense)))` | 5,100,000,000 | 5,100,000,000 |

To 2025 US dollars: multiply by 1.0263 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `fortune_500` | 5,400,000,000 | USD | [Parametrix, insurer's model](https://www.parametrixinsurance.com/in-the-news/crowdstrike-to-cost-fortune-500-5-4-billion-insured-loss-range-of-540-million-to-1-08-billion) “total direct financial loss facing the US Fortune 500 companies (excluding Microsoft) from the CrowdStrike outage on 19 July is $5.4 billion” |
| `us_share` | 0.68 | share of CrowdStrike revenue | [CrowdStrike annual report for the year to January 2024](https://www.sec.gov/Archives/edgar/data/1535527/000153552724000007/R62.htm) “United States: Percentage of Revenue \| 68.00%” |
| `global_forecast` | 15,000,000,000 | USD | [Parametrix, via Reuters](https://www.theglobeandmail.com/business/article-fortune-500-firms-to-see-us54-billion-in-crowdstrike-losses-insurer/) “financial losses globally from the outage could total around $15 billion” Said five days after the event and never updated. |
| `delta_revenue` | 380,000,000 | USD | [Delta Air Lines report to the US Securities and Exchange Commission, August 2024](https://www.sec.gov/Archives/edgar/data/27904/000168316824005369/delta_8k.htm) “the direct revenue impact of the incident is estimated to be $380 million” |
| `delta_expense` | 170,000,000 | USD | [Delta Air Lines report to the US Securities and Exchange Commission, August 2024](https://www.sec.gov/Archives/edgar/data/27904/000168316824005369/delta_8k.htm) “subsequent operational recovery is estimated at $170 million” |
| `delta_fuel` | 50,000,000 | USD | [Delta Air Lines report to the US Securities and Exchange Commission, August 2024](https://www.sec.gov/Archives/edgar/data/27904/000168316824005369/delta_8k.htm) “Fuel expense is estimated to be $50 million lower as a result of the 7,000 flight cancellations” |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Lost income of customers | The model figure for the Fortune 500 is scaled up by the US share of CrowdStrike's sales. | No measured global figure exists. | Use the $15 billion that the same firm said at the time. *Disputed:* A reviewer would say that this treats Fortune 500 firms as if they were all US customers of CrowdStrike, so smaller US firms are left out. | +$4.78B |
| Lost income of customers | 66 percent of the total is lost income. | That is the share in the figures of Delta, the only large firm that published both parts. | Take all of it as lost income. *Disputed:* A reviewer would say that one airline does not stand for banks, hospitals and shops. | +$2.77B |
| Lost income of customers | Half of the lost income is a loss to society. | Many rivals were down at the same time and much work was caught up later. |  |  |
| Lost income of customers | No margin is applied. | The Parametrix figure is a financial loss and not lost sales. |  |  |
| the whole record | The $500 million that Delta claims is not added. | Delta is one of the Fortune 500. |  |  |
| Added spending on repair and care | Payments by insurers are not taken off. | They move the loss and do not make it smaller. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in sources opened.

Serious injuries: 0 / 0 / 0 (low / central / high). None reported in sources opened.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The global total is a model figure for the Fortune 500 scaled up by CrowdStrike's sales outside the US. Delta is already inside the Fortune 500 total; do not add. Insured estimates were revised down after the event.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Parametrix](https://www.parametrixinsurance.com/in-the-news/crowdstrike-to-cost-fortune-500-5-4-billion-insured-loss-range-of-540-million-to-1-08-billion) | business_interruption | USD 5,400,000,000 (2024) | US Fortune 500 excluding Microsoft; direct financial loss |
| [Parametrix via Reuters](https://www.theglobeandmail.com/business/article-fortune-500-firms-to-see-us54-billion-in-crowdstrike-losses-insurer/) | total_economic | USD 15,000,000,000 (2024) | Global; day-5 spoken forecast, never updated |
| [CyberCube](https://insights.cybcube.com/en/crowdout-preliminary-estimate) | insured | USD 400,000,000 to 1,500,000,000 (2024) | Global insured |
| [Delta 8-K](https://www.sec.gov/Archives/edgar/data/27904/000168316824005369/delta_8k.htm) | other | USD 500,000,000 (2024) | Delta claimed damages; one company inside the Fortune 500 total |
