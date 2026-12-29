# Foot-and-mouth epidemic, South Africa

`foot-and-mouth-south-africa-2025` · biological · started 2025 · confidence low

Foot-and-mouth disease spread out of its endemic zone into feedlots and dairies, with 24,698 cases reported in 2025 and spread through 2026.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $205M | $430M | $836M |
| Loss to society | $129M | $253M | $483M |
| Loss to those harmed, lives and injuries priced | $205M | $430M | $836M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Lost sales of cattle, beef and milk: business_interruption | 151.3 | 353.9 | 707.8 | 0.5 | calculated |
| 2 | Vaccine and movement control: response_cleanup | 53.5 | 75.6 | 128.6 | 1 | adopted |
| 3 | Dearer beef for shoppers: victim_financial_loss | not measured | not measured | not measured | 0 |  |

### 1. Lost sales of cattle, beef and milk

Bureau for Food and Agricultural Policy: R13.1bn of lost sales from 2025 to 2030 in its worst case, of which R11.3bn is farm output and R1.8bn exports. Central gives half of it to the time up to the end of 2026. Low is what was already lost by January 2026: R1.8bn of beef exports and R1bn of dairy. High is the whole projection. Lost sales are counted in full because the animals still had to be fed. Share 0.5: other farms sold part of the beef and milk.

| | Formula | Gives | Stored, ZAR of 2026 |
|---|---|---|---|
| low | `beef_exports_lost + dairy_lost` | 2,800,000,000 | 2,800,000,000 |
| central | `projection_five_years * share_to_2026` | 6,550,000,000 | 6,550,000,000 |
| high | `projection_five_years` | 13,100,000,000 | 13,100,000,000 |

To 2025 US dollars: divide by 17.89 ZAR for a dollar, then multiply by 0.9666 (US consumer prices).

### 2. Vaccine and movement control

The government set aside R1.4bn for vaccination, and by December 2026 the money was used up and more was asked for. Low is the 22 million doses given by November 2026 at R45, the price of the first supplies. High is the standard range. Movement control and the time of vets are not included, because no figure was found.

| | Formula | Gives | Stored, ZAR of 2026 |
|---|---|---|---|
| low | `doses * price_per_dose` | 990,000,000 | 990,000,000 |
| central | `vaccine_budget` | 1,400,000,000 | 1,400,000,000 |
| high | `vaccine_budget * range_estimate_high` | 2,380,000,000 | 2,380,000,000 |

To 2025 US dollars: divide by 17.89 ZAR for a dollar, then multiply by 0.9666 (US consumer prices).

### 3. Dearer beef for shoppers

Shoppers paid more for beef, whose price rose 23 percent in 2025. How much was due to the disease was not measured.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `projection_five_years` | 13,100,000,000 | ZAR | [Bureau for Food and Agricultural Policy, March 2026](https://static.pmg.org.za/RNW205-2026-03-26-BFAP_Study.pdf) “the total losses sum to R13.1 billion over the next five years under a high burden scenario” R11.3bn of farm output and R1.8bn of exports. The worst of three scenarios, to 2030. |
| `share_to_2026` | 0.5 | share | **Our judgement.** The projection runs from 2025 to 2030. The first two years had most outbreaks and closed export markets, so half of the loss is given to them. |
| `beef_exports_lost` | 1,800,000,000 | ZAR | [Bureau for Food and Agricultural Policy, 2026](https://static.pmg.org.za/RNW205-2026-03-26-BFAP_Study.pdf) Exports lost in 2025 and 2026. |
| `dairy_lost` | 1,000,000,000 | ZAR | [Bureau for Food and Agricultural Policy, 2026](https://static.pmg.org.za/RNW205-2026-03-26-BFAP_Study.pdf) Over R1bn to January 2026. |
| `vaccine_budget` | 1,400,000,000 | ZAR | [Jacaranda FM on the national budget](https://www.jacarandafm.com/news/news/govt-r14bn-foot-and-mouth-disease-vaccination) Set aside by the government for vaccination. |
| `doses` | 22,000,000 | doses | [Daily Investor, November 2026](https://dailyinvestor.com/south-africa/168692/foot-and-mouth-disease-will-cost-south-africa-r13-1-billion-because-the-government-has-not-finished-a-vaccine-plant-it-started-building-in-2014) “with 22 million doses procured and distributed” To 15 November 2026. |
| `price_per_dose` | 45 | ZAR a dose | [Wisevoter, 3 December 2026](https://wisevoter.com/world/za/2026/12/03/sa-seeks-fmd-vaccine-funding-r1-3-billion) First supplies. Later ones cost R70 to R75. |

Standard values from `data/cost_model.toml`: `range_estimate_high` = 1.7.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Lost sales of cattle, beef and milk | About half of a five-year projection stands for losses to the end of 2026. | The record covers the loss so far, and the projection runs to 2030. | Count the whole projection. | +$354M |
| Lost sales of cattle, beef and milk | Lost sales are counted in full and not as a margin. | Herds under quarantine still had to be fed, so few costs were saved. | Take 40 percent as margin. | −$212M |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No human deaths.

Serious injuries: 0 / 0 / 0 (low / central / high). None.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

About $0.5B at the central value (R17.9 to the dollar). Higher beef prices paid by shoppers are listed as not measured.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Bureau for Food and Agricultural Policy (BFAP)](https://static.pmg.org.za/RNW205-2026-03-26-BFAP_Study.pdf) | total_economic | ZAR 13,100,000,000 (2026) | Five-year projection to 2030 in the worst of three scenarios: R11.3B of farm output value (gross revenue) and R1.8B of exports. The two overlap. Excludes pork, wildlife and downstream firms. The authors expect the final number to be higher. |
| [Minister of Agriculture, reply to Parliament](https://pmg.org.za/committee-question/42596/) | total_economic | ZAR 1,480,000,000 (2026) | Mostly export revenue since 2019 plus small dairy and pig items. Assumes only 10,000 dairy animals affected, where BFAP counted over 210,000 in January 2026. Too low. |
