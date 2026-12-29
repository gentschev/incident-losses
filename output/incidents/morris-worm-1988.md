# Morris worm

`morris-worm-1988` · cyber · started 1988-11-02 · confidence medium

A self-copying program written by a graduate student overloaded several thousand of the roughly 60,000 computers on the early internet. Most sites cleared it within two days and no files were destroyed.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $70,000 | $3.2M | $27.2M |
| Loss to society | $70,000 | $3.2M | $27.2M |
| Loss to those harmed, lives and injuries priced | $70,000 | $3.2M | $27.2M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Cleaning infected computers: response_cleanup | 0.1 | 3.2 | 27.2 | 1 | calculated |

### 1. Cleaning infected computers

Up to 6,000 machines infected (US General Accounting Office, 1989); the Harvard researcher it quotes said 1,000 to 3,000. These were shared computers run by administrators, so a server costs $70, $530 or $1,060 (one hour, one day or two days of a systems administrator at $66 an hour with benefits, US Bureau of Labor Statistics, May 2024; the hours are assumed). Low: 1,000 machines at $70. Central: 6,000 at $530. High: the researcher's upper figure of $10 million in 1988. NASA Ames put its own cost at $72,500 and Lawrence Livermore at $100,000.

| | Formula | Gives | Stored, USD of 2025 |
|---|---|---|---|
| low | `n_low * machine_server_low` | 70,000 | 70,000 |
| central | `n_central * machine_server_central` | 3,180,000 | 3,200,000 |
| high | `researcher_high * cpi(1988, 2025)` | 27,223,782 | 27,200,000 |

To 2025 US dollars: multiply by 1.0000 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `n_low` | 1,000 | computers | [US General Accounting Office IMTEC-89-57, quoting a Harvard researcher](https://www.gao.gov/assets/imtec-89-57.pdf) Lower end of 1,000 to 3,000. |
| `n_central` | 6,000 | computers | [US General Accounting Office IMTEC-89-57](https://www.gao.gov/assets/imtec-89-57.pdf) “The virus reportedly infected up to 6,000 computers” Upper figure from press accounts. |
| `researcher_high` | 10,000,000 | USD | [US General Accounting Office, IMTEC-89-57, quoting a Harvard researcher](https://www.gao.gov/assets/imtec-89-57.pdf) “estimated dollar losses to be between $100,000 and $10 million” Upper figure of one researcher. |

Standard values from `data/cost_model.toml`: `machine_server_central` = 530, `machine_server_low` = 70.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Cleaning infected computers | Machines are priced as servers. | They were shared computers run by administrators. |  |  |
| Cleaning infected computers | 6,000 machines centrally, the upper count. | No reason on record. | Use 3,000. | −$1.61M |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in the sources read.

Serious injuries: 0 / 0 / 0 (low / central / high). No serious injuries reported in the sources read.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The author did not intend damage; the replication rate was a mistake.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [US General Accounting Office, IMTEC-89-57, quoting a Harvard researcher](https://www.gao.gov/assets/imtec-89-57.pdf) | total_economic | USD 100,000 to 10,000,000 (1988) | A single researcher's estimate of staff time and lost processing time across all sites. GAO itself gives no total. The 100-fold range shows how little was known. |
