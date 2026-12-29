# Cosmos 954 nuclear satellite crash

`cosmos-954-reentry-1978` · energy_nuclear · started 1978-01-24 · confidence high

A Soviet satellite with a nuclear reactor broke up over northern Canada. It fell on almost empty land, so the loss was the search and clean-up.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $36M | $71.4M | $72.7M |
| Loss to society | $36M | $71.4M | $72.7M |
| Loss to those harmed, lives and injuries priced | $36M | $71.4M | $72.7M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Search and clean-up: response_cleanup | 36.0 | 71.4 | 72.7 | 1 | calculated |

### 1. Search and clean-up

Canada spent about C$14.0M (C$12.05M in the first phase and C$1.92M in the second, Canadian Encyclopedia), and the United States about US$2M to 2.5M (Cohen, 1984). Central takes the middle of the US figure and high its upper end. Low counts only the extra costs, C$6.04M as claimed by Canada, and the lower US figure.

| | Formula | Gives | Stored, CAD of 1978 |
|---|---|---|---|
| low | `canada_claim + us_low * fx("CAD", 1978)` | 8,321,318 | 8,320,000 |
| central | `canada_phase_1 + canada_phase_2 + mean(us_low, us_high) * fx("CAD", 1978)` | 16,536,483 | 16,500,000 |
| high | `canada_phase_1 + canada_phase_2 + us_high * fx("CAD", 1978)` | 16,821,648 | 16,800,000 |

To 2025 US dollars: divide by 1.141 CAD for a dollar, then multiply by 4.9353 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `canada_phase_1` | 12,050,000 | CAD | Canadian Encyclopedia (no link kept) The page was not found again. Two law journals give nearly C$14 million for both phases. |
| `canada_phase_2` | 1,920,000 | CAD | Canadian Encyclopedia (no link kept) |
| `us_low` | 2,000,000 | USD | [Cohen, Yale Journal of International Law, 1984](https://digitalcommons.law.yale.edu/cgi/viewcontent.cgi?article=1316&context=yjil) “cost Canada nearly C$14 million, while the U.S. spent some U.S.$2-2.5 million” |
| `us_high` | 2,500,000 | USD | [Cohen, Yale Journal of International Law, 1984](https://digitalcommons.law.yale.edu/cgi/viewcontent.cgi?article=1316&context=yjil) “cost Canada nearly C$14 million, while the U.S. spent some U.S.$2-2.5 million” |
| `canada_claim` | 6,040,000 | CAD | [Cohen, Yale Journal of International Law, 1984](https://digitalcommons.law.yale.edu/cgi/viewcontent.cgi?article=1316&context=yjil) Extra costs that Canada claimed from the Soviet Union, C$6,041,174. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Search and clean-up | All costs count, also salaries that would have been paid anyway. | Staff and aircraft that would have been paid anyway were kept from other work. | Count only the extra costs that Canada claimed, plus the US share. | −$35.4M |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). None attributed

Serious injuries: 0 / 0 / 0 (low / central / high). None attributed

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

EVIDENCE ON WHY: luck of location. No mitigation affected where it fell. No prediction of loss over a city was found.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Schwartz and Berlin, McGill Law Journal](https://lawjournal.mcgill.ca/wp-content/uploads/pdf/14022-schwartz.pdf) | response_cleanup | CAD 14,000,000 (1978) | All Canadian costs, including salaries that would have been paid anyway. |
| [Schwartz and Berlin, McGill Law Journal](https://lawjournal.mcgill.ca/wp-content/uploads/pdf/14022-schwartz.pdf) | settlement_compensation | CAD 3,000,000 (1981) | Paid by the USSR in full settlement: half of the claim and about a fifth of the cost. |
