# Blaster (MSBlast) worm

`blaster-worm-2003` · cyber · started 2003-08-11 · confidence low

A worm that attacked unpatched Windows PCs through a flaw patched a month earlier. Microsoft's cleanup tool later removed it from at least eight million machines.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $240M | $1.28B | $3.6B |
| Loss to society | $240M | $1.28B | $3.6B |
| Loss to those harmed, lives and injuries priced | $240M | $1.28B | $3.6B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Cleaning infected computers: response_cleanup | 240.0 | 1,280.0 | 3,600.0 | 1 | calculated |

### 1. Cleaning infected computers

Microsoft's free tool cleaned at least 8 million machines, and Microsoft thought 16 million more likely (CNET, April 2004). Microsoft described the machines still infected by then as home systems, so the central case uses the home price of the worm cost schedule: $160, from the $5.2 billion US households paid in 2004 and 2005 to repair or replace infected computers (Consumer Reports, 2006). Low: 8 million at $30. High: 16 million at $225, the average of the central home and office prices. The owners' own time is not included. Many of the 8 million may have cost nothing to clean, so the class above $1 billion depends on the home price.

| | Formula | Gives | Stored, USD of 2025 |
|---|---|---|---|
| low | `n_low * machine_office_or_home_pc_low` | 240,000,000 | 240,000,000 |
| central | `n_low * machine_home_pc_central` | 1,280,000,000 | 1,280,000,000 |
| high | `n_high * machine_office_or_home_pc_central` | 3,600,000,000 | 3,600,000,000 |

To 2025 US dollars: multiply by 1.0000 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `n_low` | 8,000,000 | computers | [CNET News, April 2004, on Microsoft](https://www.cnet.com/news/msblast-epidemic-far-larger-than-believed) “the 8 million figure may provide a more solid indication of the minimum number of systems hit” Machines cleaned by the removal tool. |
| `n_high` | 16,000,000 | computers | [CNET News, April 2004, on Microsoft](https://www.cnet.com/news/msblast-epidemic-far-larger-than-believed) “Microsoft believes the total number of users infected by the worm is likely closer to the higher, 16 million” May include machines counted twice. |

Standard values from `data/cost_model.toml`: `machine_home_pc_central` = 160, `machine_office_or_home_pc_central` = 225, `machine_office_or_home_pc_low` = 30.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Cleaning infected computers | 8 million machines are used centrally, not 16 million. | The larger count may include repeats. The 8 million is the firmer minimum. | Use 16 million at the home price. | +$1.28B |
| Cleaning infected computers | The home price is used centrally. | Microsoft described the machines still infected by then as home systems. | Use the office or home average. | +$520M |
| the whole record | The owners' own time is left out. | It belongs in time loss. Many of the 8 million may have cost nothing to clean, so the class above $1 billion depends on the home price. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in the sources read.

Serious injuries: 0 / 0 / 0 (low / central / high). No serious injuries reported in the sources read.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

No credible external world total found. The machine count is documented, the price per home machine is not measured for this worm. The total is close to $1 billion.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Survey of 19 US research universities (Chronicle of Higher Education)](https://www.chronicle.com/article/colleges-brace-for-the-next-worm/) | response_cleanup | USD 5,692,001 (2003) | Measured staff cost at 19 universities only, $299,579 on average over five weeks, about $5.7 million in total. This is a sample and not a world total. It is the best cost-per-machine evidence found for any worm of this era. |
| [Consumer Reports State of the Net survey, via New York Times syndication](https://www.starnewsonline.com/story/news/2006/08/10/viruses-spyware-cost-the-us-consumer-billions/30271100007) | response_cleanup | USD 5,200,000,000 (2005) | All viruses, not this worm. What US households paid over two years to repair or replace infected computers, projected from a survey of about 2,000 online households. Used for the home price per infection. |
