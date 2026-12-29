# SQL Slammer (Sapphire) worm

`sql-slammer-worm-2003` · cyber · started 2003-01-25 · confidence low

A tiny worm infected at least 75,000 database servers, most within ten minutes, and its traffic knocked out bank cash machines, an emergency call centre and some airline systems.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $5.25M | $53M | $212M |
| Loss to society | $5.25M | $53M | $212M |
| Loss to those harmed, lives and injuries priced | $5.25M | $53M | $212M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Restarting and patching servers: response_cleanup | 5.2 | 53.0 | 212.0 | 1 | calculated |
| 2 | Cancelled flights and failed machines: business_interruption | not measured | not measured | not measured | not known |  |

### 1. Restarting and patching servers

At least 75,000 hosts infected (Center for Applied Internet Data Analysis, CAIDA). The worm lived only in memory, so a restart and a patch removed it. In 2025 dollars, a server costs $70, $530 or $1,060 (one hour, one day or two days of a systems administrator at $66 an hour with benefits, US Bureau of Labor Statistics, May 2024; the hours are assumed). Low: 75,000 at $70. Central: 100,000 at $530. High: 200,000 at $1,060.

| | Formula | Gives | Stored, USD of 2025 |
|---|---|---|---|
| low | `n_low * machine_server_low` | 5,250,000 | 5,250,000 |
| central | `n_central * machine_server_central` | 53,000,000 | 53,000,000 |
| high | `n_high * machine_server_high` | 212,000,000 | 212,000,000 |

To 2025 US dollars: multiply by 1.0000 (US consumer prices).

### 2. Cancelled flights and failed machines

Cancelled flights, cash machine failures and slow networks for hours to a day or two over a weekend. No operator published a loss; the earlier $75 million was an assumption.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `n_central` | 100,000 | servers | **Our judgement.** CAIDA counted at least 75,000, perhaps considerably more. A third is added. |
| `n_high` | 200,000 | servers | **Our judgement.** Allowance. Twice the central case, for hosts behind firewalls that the scan could not see. |
| `n_low` | 75,000 | servers | Center for Applied Internet Data Analysis (CAIDA) (no link kept) At least 75,000 hosts. |

Standard values from `data/cost_model.toml`: `machine_server_central` = 530, `machine_server_high` = 1060, `machine_server_low` = 70.

## Judgement calls

None recorded beyond the general rules.

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in the sources read.

Serious injuries: 0 / 0 / 0 (low / central / high). No serious injuries reported in the sources read.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

No source gives a measured total. The commercial figures imply $14,000 or more per infected host.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [mi2g, as tabulated by the Congressional Research Service (CRS)](https://www.everycrsreport.com/files/20040401_RL32331_4fd3e8be4b806f3b09cbd898fa5e80cc2d94c94d.pdf) | total_economic | USD 1,050,000,000 (2003) | mi2g was a London vendor of security services. Its model is proprietary and unpublished; it says it includes help desk time, overtime, lost business, lost bandwidth and lost productivity. The table averages its upper and lower figures. No independent check exists. |
| [Computer Economics (CEI), as tabulated by the Congressional Research Service (CRS)](https://www.everycrsreport.com/files/20040401_RL32331_4fd3e8be4b806f3b09cbd898fa5e80cc2d94c94d.pdf) | total_economic | USD 1,250,000,000 (2003) | Computer Economics is a consultancy. It extrapolates from a small set of client data and judgement to a worldwide total covering cleanup and lost productivity. Method unpublished. |
