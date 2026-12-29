# Asahi Group ransomware

`asahi-ransomware-2025` · cyber · started 2025-09-29 · confidence medium

Ransomware halted ordering and shipping at Japan's largest brewer. Sales in Japan fell about 20 percent in the last quarter and systems were not fully restored for months.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $249M | $355M | $433M |
| Loss to society | $147M | $204M | $244M |
| Loss to those harmed, lives and injuries priced | $249M | $355M | $433M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Lost margin from stopped sales: business_interruption | 135.0 | 201.8 | 252.6 | 0.25 | adopted |
| 2 | Extra costs of recovery: response_cleanup | 113.6 | 153.7 | 180.4 | 1 | adjusted |

### 1. Lost margin from stopped sales

Lost margin stated by the company: 2.0 billion yen, 18.2 billion yen and an expected 10 billion yen over three quarters. Low leaves out the expected part. High adds a quarter, the standard for reported amounts. Drinkers could buy rival beers at once, so the share is 0.25.

| | Formula | Gives | Stored, JPY of 2025 |
|---|---|---|---|
| low | `margin_q3 + margin_q4` | 20,200,000,000 | 20,200,000,000 |
| central | `margin_q3 + margin_q4 + margin_2026_expected` | 30,200,000,000 | 30,200,000,000 |
| high | `(margin_q3 + margin_q4 + margin_2026_expected) * range_reported_high` | 37,750,000,000 | 37,800,000,000 |

To 2025 US dollars: divide by 149.7 JPY for a dollar, then multiply by 1.0000 (US consumer prices).

### 2. Extra costs of recovery

Costs of 17.0 billion yen in 2025 (spoiled stock, repairs, cancelled advertising) and just under 10 billion expected in early 2026. Central adds the 6 billion of extra promotion in 2026 and leaves out about 3.5 billion of security spending, which is prevention. Low is the cost of 2025 alone. High counts all of it.

| | Formula | Gives | Stored, JPY of 2025 |
|---|---|---|---|
| low | `costs_2025` | 17,000,000,000 | 17,000,000,000 |
| central | `costs_2025 + promotion_2026` | 23,000,000,000 | 23,000,000,000 |
| high | `costs_2025 + expected_2026` | 27,000,000,000 | 27,000,000,000 |

To 2025 US dollars: divide by 149.7 JPY for a dollar, then multiply by 1.0000 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `margin_q3` | 2,000,000,000 | JPY | [Asahi Group, year-end questions and answers 2025](https://www.asahigroup-holdings.com/en/ir/event/presentation/2025/qa_yearend.html) “marginal profit declined by roughly JPY 2.0 billion in the third quarter” |
| `margin_q4` | 18,200,000,000 | JPY | [Asahi Group, year-end questions and answers 2025](https://www.asahigroup-holdings.com/en/ir/event/presentation/2025/qa_yearend.html) “and by JPY 18.2 billion in the fourth quarter” |
| `margin_2026_expected` | 10,000,000,000 | JPY | [Asahi Group, year-end questions and answers 2025](https://www.asahigroup-holdings.com/en/ir/event/presentation/2025/qa_yearend.html) “In the first quarter of 2026, we expect marginal profit to have declined by roughly JPY 10.0 billion due to lower sales” |
| `costs_2025` | 17,000,000,000 | JPY | [Asahi Group, year-end questions and answers 2025](https://www.asahigroup-holdings.com/en/ir/event/presentation/2025/qa_yearend.html) “expenses of JPY 17.0 billion ... due mainly to inventory disposal and valuation loss, system restoration” |
| `promotion_2026` | 6,000,000,000 | JPY | [Asahi Group, 2025 fourth quarter presentation](https://www.asahigroup-holdings.com/pdf/en/ir/event/presentation/2025_4q_presentation_summary_2.pdf) “approximate JPY 6.0 billion impact ... due to an increase in one-off advertising and promotion costs” |
| `security_2026` | 3,500,000,000 | JPY | [Asahi Group, 2025 fourth quarter presentation](https://www.asahigroup-holdings.com/pdf/en/ir/event/presentation/2025_4q_presentation_summary_2.pdf) “approximately JPY 3.5 billion impact from system-related expenses associated with initiatives to enhance information security” |
| `expected_2026` | 10,000,000,000 | JPY | [Asahi Group, 2025 fourth quarter presentation](https://www.asahigroup-holdings.com/pdf/en/ir/event/presentation/2025_4q_presentation_summary_2.pdf) “one-off costs and information security costs of close on JPY 10 billion” |

Standard values from `data/cost_model.toml`: `range_reported_high` = 1.25.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Extra costs of recovery | Security spending is taken out of the central case. | It is prevention and does not repair what the attack broke. | Count it. *Disputed:* A reviewer would use one rule for taking technology upgrades out of company costs. | +$23.4M |
| Lost margin from stopped sales | A quarter is a loss to society. | Drinkers could buy rival beers at once. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in the sources read.

Serious injuries: 0 / 0 / 0 (low / central / high). No serious injuries reported in the sources read.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Some demand probably moved to rival brewers (our inference), so the loss to the economy was smaller than the loss to Asahi.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Asahi Group Holdings, year-end questions and answers](https://www.asahigroup-holdings.com/en/ir/event/presentation/2025/qa_yearend.html) | total_economic | JPY 40,000,000,000 (2025) | Lost margin and extra costs in 2025 only. The company expected roughly ¥20 billion more in the first quarter of 2026. |
