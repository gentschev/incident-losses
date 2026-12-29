# ILOVEYOU (Love Bug) worm

`iloveyou-worm-2000` · cyber · started 2000-05-04 · confidence low

A worm sent as a love-letter attachment spread through Outlook address books within hours, overwrote some files and forced many organisations to shut e-mail down for a day or more.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $60M | $1.45B | $4.13B |
| Loss to society | $60M | $1.45B | $4.13B |
| Loss to those harmed, lives and injuries priced | $60M | $1.45B | $4.13B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Cleaning infected computers: response_cleanup | 60.0 | 1,450.0 | 4,130.0 | 1 | calculated |
| 2 | Work lost while e-mail was off: business_interruption | not measured | not measured | not measured | not known |  |

### 1. Cleaning infected computers

Machines cleaned: 1, 5 and 10 million. The count is assumed; 420,000 hosts were reported to the CERT Coordination Center by the evening of the first day, and the often repeated 45 to 50 million has no traceable source. Most were office PCs with Outlook, and an office PC costs $60, $290 or $413 (staff time per machine measured at four universities after the Blaster worm, Chronicle of Higher Education, March 2004, moved to 2025 dollars). Cross-check: 41 percent of large organisations lost servers, at $120,000 each including lost productivity (ICSA Labs survey, 2000). For the 17,153 US firms with 500 or more employees (US Census Bureau) that gives $0.84 billion of 2000, or $1.6 billion of 2025.

| | Formula | Gives | Stored, USD of 2025 |
|---|---|---|---|
| low | `n_low * machine_office_pc_low` | 60,000,000 | 60,000,000 |
| central | `n_central * machine_office_pc_central` | 1,450,000,000 | 1,450,000,000 |
| high | `n_high * machine_office_pc_high` | 4,130,000,000 | 4,130,000,000 |

To 2025 US dollars: multiply by 1.0000 (US consumer prices).

### 2. Work lost while e-mail was off

Work lost while e-mail was off. The US General Accounting Office found eight federal agencies without e-mail for more than a day, and the Labor Department used 2,800 staff and contractor hours on recovery. No measured total exists. The ICSA Labs average of $120,000 per organisation already includes some lost productivity.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `n_low` | 1,000,000 | computers | **Our judgement.** Assumed, about twice the 420,000 hosts reported to CERT by the evening of the first day (GAO testimony T-AIMD-00-181). |
| `n_central` | 5,000,000 | computers | **Our judgement.** Assumed. The often repeated 45 to 50 million has no traceable source. |
| `n_high` | 10,000,000 | computers | **Our judgement.** Assumed. |

Standard values from `data/cost_model.toml`: `machine_office_pc_central` = 290, `machine_office_pc_high` = 413, `machine_office_pc_low` = 60.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Cleaning infected computers | The machine count is assumed at 5 million. | Only a first-day count of hosts exists. The class above $1 billion depends on it. | Use 1 million. *Disputed:* A reviewer would note that pre-2005 worm costs could be too high by one or more orders of magnitude. | −$1.16B |
| Cleaning infected computers | All are priced as office PCs. | Most were office PCs with Outlook. | Use the office or home average. | −$325M |
| Work lost while e-mail was off | Left unmeasured. | No measured total exists. |  |  |
| the whole record | The mi2g and Computer Economics totals are not used. | They have no published method and are about ten times higher. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in the sources read.

Serious injuries: 0 / 0 / 0 (low / central / high). No serious injuries reported in the sources read.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The number of machines is assumed, so the class above $1 billion depends on it. A cross-check from the ICSA Labs survey of large organisations gives about $1.6 billion for large US firms alone. The mi2g and Computer Economics figures are about ten times higher and have no published method. GovAI (2026) says pre-2005 worm estimates could be too high by one or more orders of magnitude.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [mi2g, as tabulated by the Congressional Research Service (CRS)](https://www.everycrsreport.com/files/20040401_RL32331_4fd3e8be4b806f3b09cbd898fa5e80cc2d94c94d.pdf) | total_economic | USD 8,750,000,000 (2000) | mi2g was a London vendor of security services. Its model is proprietary and unpublished; it says it includes help desk time, overtime, lost business, lost bandwidth and lost productivity. The table averages its upper and lower figures. No independent check exists. |
| [Computer Economics (CEI), as tabulated by the Congressional Research Service (CRS)](https://www.everycrsreport.com/files/20040401_RL32331_4fd3e8be4b806f3b09cbd898fa5e80cc2d94c94d.pdf) | total_economic | USD 8,750,000,000 (2000) | Computer Economics is a consultancy. It extrapolates from a small set of client data and judgement to a worldwide total covering cleanup and lost productivity. Method unpublished. |
| [US General Accounting Office testimony, T-AIMD-00-181](https://www.gao.gov/assets/t-aimd-00-181.pdf) | total_economic | USD 100,000,000 to 10,000,000,000 (2000) | GAO reports the range in circulation and declines to endorse any of it. |
| [Johansmeyer 2026, selected value from published claims](https://strategiccompetition.org/index.php/josc/article/download/22/3/93) | total_economic | USD 15,000,000,000 (2000) | The paper picks from repeated media and vendor claims and says most have no published method. Its range for this event is $7.7 billion to $15.5 billion. |
| [ICSA Labs Virus Prevalence Survey 2000, via Network World and CNN](http://edition.cnn.com/2000/TECH/computing/10/31/virus.havock.idg/index.html) | other | USD 120,000 (2000) | Average per surveyed organisation that had a server shutdown, clean-up and lost productivity together. Sample of large organisations, answers self-reported. It is not a total. |
