# Bishopsgate bombing, City of London

`bishopsgate-bombing-1993` · terrorism_cbrn · started 1993-04-24 · confidence medium

An IRA truck bomb damaged office towers in London's financial district on a Saturday morning.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $1.21B | $1.86B | $2.84B |
| Loss to society | $1.19B | $1.76B | $2.6B |
| Loss to those harmed, lives and injuries priced | $1.21B | $1.86B | $2.93B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Insured property damage: property_damage | 1,169.9 | 1,657.9 | 2,339.7 | 1 | adjusted |
| 2 | Relocation and lost trade: business_interruption | 36.8 | 187.2 | 467.9 | 0.5 | calculated |
| 3 | Emergency response and clean-up: response_cleanup | 4.4 | 11.0 | 27.6 | 1 | assumed |

### 1. Insured property damage

Swiss Re's $1.39 billion in 2021 dollars is $743M or £496M in 1993. It is insured loss and may include some lost business. Low is the £350M that repairs are said to have cost in the end. High is the top of the £500M to £700M that a loss assessor expected that week. Early press figures of £1 billion were soon cut to about £400M by insurers. Insured claims stand for the damage; nothing was taken off for age because claims were settled on the insured basis.

| | Formula | Gives | Stored, GBP of 1993 |
|---|---|---|---|
| low | `repair_final` | 350,000,000 | 350,000,000 |
| central | `swiss_re * cpi(2021, 1993) * fx("GBP", 1993)` | 495,507,752 | 496,000,000 |
| high | `surveyor_high` | 700,000,000 | 700,000,000 |

To 2025 US dollars: divide by 0.6668 GBP for a dollar, then multiply by 2.2286 (US consumer prices).

### 2. Relocation and lost trade

Two parts. About 1.5 million square feet of offices could not be used, on average for a year (assumed), at a rent of £30: £45M. About 10,000 people worked there and lost five working days each: £11M. Low counts the lost days only, because insurance may have paid for the rest and Swiss Re would then already include it. High is the standard range for an allowance. Firms moved to spare offices and went on working, so the share is 0.5.

| | Formula | Gives | Stored, GBP of 1993 |
|---|---|---|---|
| low | `office_space / space_each * work_days * worker_day` | 11,000,000 | 11,000,000 |
| central | `trade_sum` | 56,000,000 | 56,000,000 |
| high | `trade_sum * range_allowance_high` | 140,000,000 | 140,000,000 |

To 2025 US dollars: divide by 0.6668 GBP for a dollar, then multiply by 2.2286 (US consumer prices).

### 3. Emergency response and clean-up

Emergency response and clean-up of the streets. Allowance: 1,000 contractors for a week and 500 police, fire and city staff for a month, at £150 a day. No figure was found. The repair of buildings is counted under property. Low and high are the standard range for an allowance.

| | Formula | Gives | Stored, GBP of 1993 |
|---|---|---|---|
| low | `response_sum * range_allowance_low` | 1,320,000 | 1,320,000 |
| central | `response_sum` | 3,300,000 | 3,300,000 |
| high | `response_sum * range_allowance_high` | 8,250,000 | 8,250,000 |

To 2025 US dollars: divide by 0.6668 GBP for a dollar, then multiply by 2.2286 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `swiss_re` | 1,394,000,000 | USD 2021 | [Swiss Re, via Insurance Information Institute table](https://www-legacy.iii.org/table-archive/21423) “Bomb explodes near NatWest tower in the financial district \| 1,394 \| 1” Insured property loss in 2021 dollars. |
| `repair_final` | 350,000,000 | GBP | [Wikipedia, 1993 Bishopsgate bombing](https://en.wikipedia.org/wiki/1993_Bishopsgate_bombing) “the total cost of reconstruction was £350 million” |
| `surveyor_high` | 700,000,000 | GBP | [Loss assessor at Cyril Sweett, in Building, 30 April 1993](https://www.building.co.uk/news/from-the-archives-aftermath-of-the-bishopsgate-bombing-1993/5135895.article) “I would imagine the cost will be £500-700m” |
| `office_space` | 1,500,000 | square feet | [Wikipedia, 1993 Bishopsgate bombing](https://en.wikipedia.org/wiki/1993_Bishopsgate_bombing) “1,500,000 sq ft (140,000 m2) of office space being affected” |
| `rent` | 30 | GBP a square foot and year | **Our judgement.** About the rent of good City offices in 1993, after the fall from the peak of 1989. |
| `years_out` | 1 | years | **Our judgement.** Assumed average. Light damage takes weeks to repair; the badly damaged NatWest Tower took much longer. |
| `space_each` | 150 | square feet a person | **Our judgement.** A usual office density at the time. |
| `work_days` | 5 | days | **Our judgement.** Assumed. The streets were closed and firms had to find desks elsewhere. Most were working within the week. |
| `worker_day` | 220 | GBP a day | **Our judgement.** About £50,000 of value added a year for a worker in the City, over 230 days. |
| `contractors` | 1,000 | people | [Building, 30 April 1993](https://www.building.co.uk/news/from-the-archives-aftermath-of-the-bishopsgate-bombing-1993/5135895.article) “Over the weekend about 1000 contractors descended on Bishopsgate” |
| `contractor_days` | 7 | days | **Our judgement.** Allowance. 500 tonnes of glass and rubble had been cleared by the Tuesday. |
| `responders` | 500 | people | **Our judgement.** Allowance. Police, fire brigade and Corporation staff at the cordon and on the inquiry. |
| `responder_days` | 30 | days | **Our judgement.** Allowance. The cordon was lifted in stages. |
| `day_cost` | 150 | GBP a day | **Our judgement.** Assumed cost of one person for a day. |
| `response_sum` | 3,300,000 | GBP | `(contractors * contractor_days + responders * responder_days) * day_cost`  |
| `trade_sum` | 56,000,000 | GBP | `office_space * rent * years_out + office_space / space_each * work_days * worker_day` Use of the offices lost during repair, and lost working days. |

Standard values from `data/cost_model.toml`: `range_allowance_high` = 2.5, `range_allowance_low` = 0.4.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Insured property damage | Insured claims stand for the damage, with nothing off for age. | Claims were settled on the insured basis. | Use the final cost of repairs, £350 million. | −$488M |
| Insured property damage | The first public figure of GBP 1 billion is not used. | First figures for both City bombs were at least double the final ones. |  |  |
| Relocation and lost trade | Half is a loss to society. | Firms moved to spare offices and went on working. |  |  |
| the whole record | The 1992 Baltic Exchange bomb is not included. | It is a separate event. |  |  |
| Relocation and lost trade | Offices are taken to be out of use for a year on average. | No source gives the time. Light damage takes weeks to repair, and the badly damaged NatWest Tower took much longer. | Assume half a year. | −$75.2M |

## Lives and injuries

Deaths: 1 / 1 / 1 (low / central / high). One man (Irish foreign ministry note).

Serious injuries: 0 / 5 / 51 (low / central / high). 51 injured, severity not given (44 in another count). Central assumes 10 percent in hospital, the share after the Oklahoma City bomb (82 of 850).

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

First public figures for both City bombs were at least double the final ones. The Baltic Exchange bomb of April 1992 (£800M claimed, about £350M final) is a sister event, listed in known_missing.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Swiss Re, via Insurance Information Institute table](https://www-legacy.iii.org/table-archive/21423) | insured | USD 1,394,000,000 (2021) | Insured property loss in 2021 dollars. |
| [Insurers' estimate, in an Irish government note of 26 April 1993](https://cain.ulster.ac.uk/nai/1993/nai_DFA-2021-47-56_1993-04-26.pdf) | insured | GBP 400,000,000 (1993) | Two days after the bomb. A loss assessor's first figure was £1B. The note adds that insurers may have wished to play the figure down; the year before they had doubled the Baltic Exchange bomb's cost. |
