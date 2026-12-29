# Michelangelo virus

`michelangelo-virus-1992` · cyber · started 1992-03-06 · confidence medium

The founder of an antivirus company was quoted saying up to 5 million PCs would lose their data on 6 March 1992. Roughly 10,000 or fewer were hit.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $700,000 | $4.4M | $26M |
| Loss to society | $700,000 | $4.4M | $26M |
| Loss to those harmed, lives and injuries priced | $700,000 | $4.4M | $26M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Computers with wiped disks: response_cleanup | 0.7 | 4.4 | 26.0 | 1 | calculated |

### 1. Computers with wiped disks

About 10,000 PCs hit (American Journalism Review; McAfee's later count), 2,000 to 20,000 as range. The virus overwrote the disk, so the price is that of a wiped PC in the worm cost schedule: $350, $440 or $1,300 in 2025 dollars (Lloyd's Bashe scenario report, 2019, $350 per device). Lost data are not priced.

| | Formula | Gives | Stored, USD of 2025 |
|---|---|---|---|
| low | `n_low * machine_wiped_pc_low` | 700,000 | 700,000 |
| central | `n_central * machine_wiped_pc_central` | 4,400,000 | 4,400,000 |
| high | `n_high * machine_wiped_pc_high` | 26,000,000 | 26,000,000 |

To 2025 US dollars: multiply by 1.0000 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `n_low` | 2,000 | computers | **Our judgement.** Low end of our range around the count. |
| `n_central` | 10,000 | computers | [American Journalism Review, quoting McAfee](https://ajrarchive.org/Article.asp?id=1673) “McAfee now estimates that only 10,000 systems were stricken worldwide on March 6” |
| `n_high` | 20,000 | computers | **Our judgement.** High end of our range around the count. |

Standard values from `data/cost_model.toml`: `machine_wiped_pc_central` = 440, `machine_wiped_pc_high` = 1300, `machine_wiped_pc_low` = 350.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Computers with wiped disks | Lost data are not priced. | No reason on record. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). None attributed

Serious injuries: 0 / 0 / 0 (low / central / high). None attributed

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

EVIDENCE ON WHY: overestimation. The infection base was never near 5 million: McAfee himself later put the number hit at 10,000 worldwide, and another researcher (Rutstein) had told reporters beforehand to expect no more than that. Publicity did lead some users to scan and clean, which explains a little. The forecast was 250 to 500 times the outcome.
