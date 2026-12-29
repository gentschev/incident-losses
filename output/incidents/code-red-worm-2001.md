# Code Red worm

`code-red-worm-2001` · cyber · started 2001-07-19 · confidence low

A worm infected about 359,000 web servers running Microsoft software in 14 hours, defaced pages and tried to flood the White House website.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $25M | $265M | $742M |
| Loss to society | $25M | $265M | $742M |
| Loss to those harmed, lives and injuries priced | $25M | $265M | $742M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Cleaning infected servers: response_cleanup | 25.0 | 265.0 | 742.0 | 1 | calculated |

### 1. Cleaning infected servers

The Center for Applied Internet Data Analysis (CAIDA) measured more than 359,000 infected servers in the first wave. In 2025 dollars, a server costs $70, $530 or $1,060 (one hour, one day or two days of a systems administrator at $66 an hour with benefits, US Bureau of Labor Statistics, May 2024; the hours are assumed). Low: 359,000 at $70. Central: 500,000 across variants at $530. High: 700,000 at $1,060.

| | Formula | Gives | Stored, USD of 2025 |
|---|---|---|---|
| low | `n_low * machine_server_low` | 25,130,000 | 25,000,000 |
| central | `n_central * machine_server_central` | 265,000,000 | 265,000,000 |
| high | `n_high * machine_server_high` | 742,000,000 | 742,000,000 |

To 2025 US dollars: multiply by 1.0000 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `n_low` | 359,000 | servers | [Center for Applied Internet Data Analysis](https://www.caida.org/archive/code-red/coderedv2_analysis/) “more than 359,000 computers were infected with the Code-Red (CRv2) worm in less than 14 hours” First wave. |
| `n_central` | 500,000 | servers | **Our judgement.** Across variants. No further reason on record. |
| `n_high` | 700,000 | servers | **Our judgement.** No reason on record. |

Standard values from `data/cost_model.toml`: `machine_server_central` = 530, `machine_server_high` = 1060, `machine_server_low` = 70.

## Judgement calls

None recorded beyond the general rules.

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in the sources read.

Serious injuries: 0 / 0 / 0 (low / central / high). No serious injuries reported in the sources read.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

CEI and mi2g imply about $7,000 per infected server, which is 30 to 200 times the measured cleanup costs from later worms. Wired (January 2002) reported experts calling these totals "pure guesswork".

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [mi2g, as tabulated by the Congressional Research Service (CRS)](https://www.everycrsreport.com/files/20040401_RL32331_4fd3e8be4b806f3b09cbd898fa5e80cc2d94c94d.pdf) | total_economic | USD 2,620,000,000 (2001) | mi2g was a London vendor of security services. Its model is proprietary and unpublished; it says it includes help desk time, overtime, lost business, lost bandwidth and lost productivity. The table averages its upper and lower figures. No independent check exists. |
| [Computer Economics (CEI), as tabulated by the Congressional Research Service (CRS)](https://www.everycrsreport.com/files/20040401_RL32331_4fd3e8be4b806f3b09cbd898fa5e80cc2d94c94d.pdf) | total_economic | USD 2,750,000,000 (2001) | Computer Economics is a consultancy. It extrapolates from a small set of client data and judgement to a worldwide total covering cleanup and lost productivity. Method unpublished. |
