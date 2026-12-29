# Sasser worm

`sasser-worm-2004` · cyber · started 2004-05-01 · confidence low

A worm written by a German teenager crashed Windows PCs at banks, railways, airlines, coastguards and the European Commission.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $9M | $450M | $3.6B |
| Loss to society | $9M | $450M | $3.6B |
| Loss to those harmed, lives and injuries priced | $9M | $450M | $3.6B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Cleaning infected computers: response_cleanup | 9.0 | 450.0 | 3,600.0 | 1 | calculated |
| 2 | Stopped work at airlines and others: business_interruption | not measured | not measured | not measured | not known |  |

### 1. Cleaning infected computers

Reports of infected PCs run from hundreds of thousands to 18 million, so the count is assumed. In 2025 dollars, a machine that may be in an office or a home costs $30, $225 or $360 (average of the office and home prices in the worm cost schedule: office price measured at four universities after the Blaster worm, home price from Consumer Reports). Low: 300,000 at $30. Central: 2 million at $225. High: 10 million at $360.

| | Formula | Gives | Stored, USD of 2025 |
|---|---|---|---|
| low | `n_low * machine_office_or_home_pc_low` | 9,000,000 | 9,000,000 |
| central | `n_central * machine_office_or_home_pc_central` | 450,000,000 | 450,000,000 |
| high | `n_high * machine_office_or_home_pc_high` | 3,600,000,000 | 3,600,000,000 |

To 2025 US dollars: multiply by 1.0000 (US consumer prices).

### 2. Stopped work at airlines and others

Delta Air Lines lost systems for about seven hours and cancelled 40 flights; trains in New South Wales, 400 Taiwan post offices and UK Coastguard maps were also hit. None published a loss.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `n_low` | 300,000 | computers | **Our judgement.** Assumed. Reports run from hundreds of thousands to 18 million (InfoWorld; Sydney Morning Herald). |
| `n_central` | 2,000,000 | computers | **Our judgement.** Assumed. |
| `n_high` | 10,000,000 | computers | **Our judgement.** Assumed. |

Standard values from `data/cost_model.toml`: `machine_office_or_home_pc_central` = 225, `machine_office_or_home_pc_high` = 360, `machine_office_or_home_pc_low` = 30.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Cleaning infected computers | 2 million machines is assumed. | Reported counts differ by two orders of magnitude. | Use 300,000. | −$382M |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in the sources read.

Serious injuries: 0 / 0 / 0 (low / central / high). No serious injuries reported in the sources read.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Proven damages in court were about 130,000 euros, which illustrates how far court records and vendor estimates can sit apart.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Verisk PCS internal research (repeated by Johansmeyer 2026)](https://www.verisk.com/4a25ed/siteassets/media/pcs/pcs-cyber-catastrophe-notpetyas-tail.pdf) | total_economic | USD 500,000,000 (2004) | Single figure with no method given. |
| [Damage claims filed with German police, via BBC](http://news.bbc.co.uk/2/hi/technology/3640506.stm) | other | USD 157,000 (2004) | Only the 143 victims who filed claims. A floor on a self-selected sample, not an estimate of the total. |
