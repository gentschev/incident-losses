# Ever Given blocks the Suez Canal

`ever-given-2021` · transport · started 2021-03-23 · confidence low

A container ship grounded and closed the canal for six days.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $218M | $383M | $1.01B |
| Loss to society | $194M | $343M | $908M |
| Loss to those harmed, lives and injuries priced | $218M | $388M | $1.03B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Cost of goods arriving late: other_loss | 118.2 | 197.2 | 493.1 | 1 | calculated |
| 2 | Ship running costs: business_interruption | 33.3 | 55.4 | 94.1 | 1 | calculated |
| 3 | Refloating and bank repair: response_cleanup | 23.8 | 59.4 | 268.5 | 1 | assumed |
| 4 | Extra fuel burned: environmental_damage | 18.4 | 30.8 | 52.3 | 1 | calculated |
| 5 | Canal fees lost: business_interruption | 24.2 | 40.4 | 106.9 | 0 | calculated |

### 1. Cost of goods arriving late

Cost of holding goods that arrived late. A study of 69 Maersk ships (Tran and others, 2025) finds $76.29 million on goods worth $26.5 billion, 0.29 percent. About $58 billion of goods was held up for six days (Lloyd's List, $9.6 billion a day), which gives $166 million. Low is the standard for an estimate, 0.6 times. High is 2.5 times, the standard for our own assumptions, because full ports and stopped factories in the weeks after are not in the study.

| | Formula | Gives | Stored, USD of 2021 |
|---|---|---|---|
| low | `maersk_holding / maersk_goods * goods_per_day * days_closed * range_estimate_low` | 99,493,675 | 99,500,000 |
| central | `maersk_holding / maersk_goods * goods_per_day * days_closed` | 165,822,792 | 166,000,000 |
| high | `maersk_holding / maersk_goods * goods_per_day * days_closed * range_allowance_high` | 414,556,981 | 415,000,000 |

To 2025 US dollars: multiply by 1.1881 (US consumer prices).

### 2. Ship running costs

Running cost of waiting and diverted ships: $8.04 million for 69 Maersk ships in the same study, scaled to about 400 ships. Low and high are the standard range for an estimate (0.6 and 1.7 times).

| | Formula | Gives | Stored, USD of 2021 |
|---|---|---|---|
| low | `(maersk_running / maersk_ships * ships_affected) * range_estimate_low` | 27,965,217 | 28,000,000 |
| central | `maersk_running / maersk_ships * ships_affected` | 46,608,696 | 46,600,000 |
| high | `(maersk_running / maersk_ships * ships_affected) * range_estimate_high` | 79,234,783 | 79,200,000 |

To 2025 US dollars: multiply by 1.1881 (US consumer prices).

### 3. Refloating and bank repair

Tugs, dredging, salvage firm and repair of the bank. The settlement is secret, and central is our allowance of $50 million. Low is the standard for an assumption, 0.4 times. High is what remains of the $916 million that the canal authority first asked for: less $300 million for a bonus, $300 million for reputation and $90 million for lost fees.

| | Formula | Gives | Stored, USD of 2021 |
|---|---|---|---|
| low | `salvage_central * range_allowance_low` | 20,000,000 | 20,000,000 |
| central | `salvage_central` | 50,000,000 | 50,000,000 |
| high | `authority_claim - bonus_claimed - reputation_claimed - fees_per_day * days_closed` | 226,000,000 | 226,000,000 |

To 2025 US dollars: multiply by 1.1881 (US consumer prices).

### 4. Extra fuel burned

Extra fuel burned: $4.46 million for the 69 Maersk ships, scaled to about 400 ships. Low and high are the standard range for an estimate (0.6 and 1.7 times).

| | Formula | Gives | Stored, USD of 2021 |
|---|---|---|---|
| low | `(maersk_fuel / maersk_ships * ships_affected) * range_estimate_low` | 15,513,043 | 15,500,000 |
| central | `maersk_fuel / maersk_ships * ships_affected` | 25,855,072 | 25,900,000 |
| high | `(maersk_fuel / maersk_ships * ships_affected) * range_estimate_high` | 43,953,623 | 44,000,000 |

To 2025 US dollars: multiply by 1.1881 (US consumer prices).

### 5. Canal fees lost

Canal fees lost for good. Maersk's diverted ships cost the canal $5.86 million, scaled to about 400 ships. The ships that went round saved the fee. Low is the standard for an estimate, 0.6 times. High is all fees for six days at $15 million a day.

| | Formula | Gives | Stored, USD of 2021 |
|---|---|---|---|
| low | `maersk_canal_fees / maersk_ships * ships_affected * range_estimate_low` | 20,382,609 | 20,400,000 |
| central | `maersk_canal_fees / maersk_ships * ships_affected` | 33,971,014 | 34,000,000 |
| high | `fees_per_day * days_closed` | 90,000,000 | 90,000,000 |

To 2025 US dollars: multiply by 1.1881 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `maersk_holding` | 76,290,000 | USD | [Tran and others 2025, Maersk ships](https://doi.org/10.1016/j.ijpe.2024.109464) Cost of holding late goods, 69 ships. |
| `maersk_goods` | 26,500,000,000 | USD | [Tran and others 2025, Maersk ships](https://doi.org/10.1016/j.ijpe.2024.109464) Value of goods on those ships. |
| `goods_per_day` | 9,600,000,000 | USD a day | [BBC (Lloyd's List data), 2021](https://www.bbc.co.uk/news/business-56533250) “holding up an estimated $9.6bn (£7bn) of goods each day” Value of goods delayed. Not a loss. |
| `days_closed` | 6 | days | **Our judgement.** The canal was closed for six days. |
| `maersk_running` | 8,040,000 | USD | [Tran and others 2025, Maersk ships](https://doi.org/10.1016/j.ijpe.2024.109464) Running cost of waiting and diverted ships, 69 ships. |
| `maersk_ships` | 69 | ships | [Tran and others 2025, Maersk ships](https://doi.org/10.1016/j.ijpe.2024.109464) Ships in the study. |
| `ships_affected` | 400 | ships | **Our judgement.** About 400 queued ships. Press counts seen are 369 to 422. |
| `salvage_central` | 50,000,000 | USD | **Our judgement.** Allowance. Six days of about 15 tugs and two dredgers, a salvage firm, and repair of the bank. About a quarter of what the canal authority asked for apart from bonus, reputation and fees. The settlement is secret. |
| `maersk_fuel` | 4,460,000 | USD | [Tran and others 2025, Maersk ships](https://doi.org/10.1016/j.ijpe.2024.109464) Extra fuel burned, 69 ships. |
| `maersk_canal_fees` | 5,860,000 | USD | [Tran and others 2025, Maersk ships](https://doi.org/10.1016/j.ijpe.2024.109464) Canal fees lost to Maersk diversions. |
| `fees_per_day` | 15,000,000 | USD a day | **Our judgement.** Canal fees a day, as given in the basis. No link found. |
| `authority_claim` | 916,000,000 | USD | [BBC, July 2021](https://www.bbc.com/news/world-middle-east-57746424) “The SCA initially asked for $916m compensation, including $300m for a salvage bonus and $300m for loss of reputation” The insurer called it largely unsupported. |
| `bonus_claimed` | 300,000,000 | USD | [BBC, July 2021](https://www.bbc.com/news/world-middle-east-57746424) “The SCA initially asked for $916m compensation, including $300m for a salvage bonus and $300m for loss of reputation” Salvage bonus. |
| `reputation_claimed` | 300,000,000 | USD | [BBC, July 2021](https://www.bbc.com/news/world-middle-east-57746424) “The SCA initially asked for $916m compensation, including $300m for a salvage bonus and $300m for loss of reputation” Loss of reputation. |

Standard values from `data/cost_model.toml`: `range_allowance_high` = 2.5, `range_allowance_low` = 0.4, `range_estimate_high` = 1.7, `range_estimate_low` = 0.6.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Cost of goods arriving late | Only the holding cost of the delayed goods counts, not their value. | Most ships waited and passed later. | Model estimates of trade or output loss, up to $137bn. | not worked out |
| Ship running costs | A sample of one carrier is scaled by number of ships. | No study of all ships was found. |  |  |

## Lives and injuries

Deaths: 0 / 1 / 1 (low / central / high). One employee of the canal authority died during the salvage (Africanews, July 2021, citing the authority). Low is 0 because no second source was opened.

Serious injuries: 0 / not known / not known (low / central / high). No source read reports injured people. One canal worker died in the salvage work according to the canal authority.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Headline $9.6B a day is the value of goods delayed, not a loss. Most ships waited and passed later. Knock-on effects in ports and factories were not measured, so the high case is wide.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [BBC (Lloyd's List data)](https://www.bbc.co.uk/news/business-56533250) | other | USD 9,600,000,000 (2021) | Value of goods delayed. Not a loss. |
| [BBC (Allianz)](https://www.bbc.co.uk/news/business-56559073) | gdp_output | USD 8,000,000,000 (2021) | Forecast of trade effect per week. |
| [Qu et al. (agent-based model)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11253719/) | total_economic | USD 136,900,000,000 (2021) | Model puts 75% on India; implausible for a six-day closure. |
| [Gokan et al. IDE-JETRO](https://doi.org/10.20561/0002000862) | gdp_output | USD 79,600,000,000 (2021) | A ONE-YEAR blockage scenario, not the six-day event. |
| [Tran et al. (Maersk)](https://doi.org/10.1016/j.ijpe.2024.109464) | business_interruption | USD 88,790,000 (2021) | Maersk ships only, 69 vessels. |
| [Suez Canal Authority claim (Forbes ME)](https://www.forbesmiddleeast.com/industry/transport/ever-given-the-giant-ship-that-blocked-suez-canal-to-be-freed-on-july-7-after-owners-and-waterway-authority-reach-deal) | settlement_compensation | USD 550,000,000 (2021) | Claim (from $916M); settlement undisclosed. |
