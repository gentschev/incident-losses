# SoBig worm (variants A to F)

`sobig-worm-2003` · cyber · started 2003-01 · confidence low

A family of e-mail worms that turned infected PCs into spam senders. The F variant in August 2003 made up about one in 17 e-mails at its peak.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $30M | $900M | $3.6B |
| Loss to society | $30M | $900M | $3.6B |
| Loss to those harmed, lives and injuries priced | $30M | $900M | $3.6B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Cleaning infected computers: response_cleanup | 30.0 | 900.0 | 3,600.0 | 1 | calculated |
| 2 | Time lost to clogged mail: business_interruption | not measured | not measured | not measured | not known |  |

### 1. Cleaning infected computers

Machines cleaned: 1, 4 and 10 million. The count is assumed and poorly known; one press source cited by GovAI says tens of millions. In 2025 dollars, a machine that may be in an office or a home costs $30, $225 or $360 (average of the office and home prices in the worm cost schedule: office price measured at four universities after the Blaster worm, home price from Consumer Reports).

| | Formula | Gives | Stored, USD of 2025 |
|---|---|---|---|
| low | `n_low * machine_office_or_home_pc_low` | 30,000,000 | 30,000,000 |
| central | `n_central * machine_office_or_home_pc_central` | 900,000,000 | 900,000,000 |
| high | `n_high * machine_office_or_home_pc_high` | 3,600,000,000 | 3,600,000,000 |

To 2025 US dollars: multiply by 1.0000 (US consumer prices).

### 2. Time lost to clogged mail

Time lost to clogged mail systems and unwanted messages. No measured figure exists; the earlier $200 million was an assumption.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `n_low` | 1,000,000 | computers | **Our judgement.** Assumed; the count is poorly known. |
| `n_central` | 4,000,000 | computers | **Our judgement.** Assumed. |
| `n_high` | 10,000,000 | computers | **Our judgement.** Assumed. One press source cited by GovAI says tens of millions. |

Standard values from `data/cost_model.toml`: `machine_office_or_home_pc_central` = 225, `machine_office_or_home_pc_high` = 360, `machine_office_or_home_pc_low` = 30.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Cleaning infected computers | 4 million machines is assumed. | No measured count exists. | Use 1 million. | −$675M |
| Time lost to clogged mail | Left unmeasured. | No measured figure exists; the earlier $200 million was an assumption. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in the sources read.

Serious injuries: 0 / 0 / 0 (low / central / high). No serious injuries reported in the sources read.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The two vendor estimates for the same worm differ by a factor of 28, the clearest sign that these totals are not measurements. The $37 billion figure should not be used in a loss distribution. Our own total is close to $1 billion and rests on an assumed four million machines.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [mi2g, as tabulated by the Congressional Research Service (CRS)](https://www.everycrsreport.com/files/20040401_RL32331_4fd3e8be4b806f3b09cbd898fa5e80cc2d94c94d.pdf) | total_economic | USD 30,910,000,000 (2003) | mi2g was a London vendor of security services. Its model is proprietary and unpublished; it says it includes help desk time, overtime, lost business, lost bandwidth and lost productivity. The table averages its upper and lower figures. No independent check exists. |
| [Computer Economics (CEI), as tabulated by the Congressional Research Service (CRS)](https://www.everycrsreport.com/files/20040401_RL32331_4fd3e8be4b806f3b09cbd898fa5e80cc2d94c94d.pdf) | total_economic | USD 1,100,000,000 (2003) | Computer Economics is a consultancy. It extrapolates from a small set of client data and judgement to a worldwide total covering cleanup and lost productivity. Method unpublished. |
| [Johansmeyer 2026, selected value from published claims](https://strategiccompetition.org/index.php/josc/article/download/22/3/93) | total_economic | USD 37,000,000,000 (2003) | Repeats the higher cluster of media and vendor claims, driven by mi2g. $73 billion after inflation, which makes it the largest cyber event in that list. |
