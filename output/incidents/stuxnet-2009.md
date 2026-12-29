# Stuxnet attack on the Natanz enrichment plant

`stuxnet-2009` · cyber · started 2009-06 · confidence low

Malware attributed to the United States and Israel changed the speed of uranium centrifuges while showing operators normal readings. About 1,000 of roughly 9,000 centrifuges were destroyed.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $13.4M | $58.5M | $189M |
| Loss to society | $13.4M | $58.5M | $189M |
| Loss to those harmed, lives and injuries priced | $13.4M | $58.5M | $189M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Destroyed centrifuges: property_damage | 7.4 | 29.5 | 147.6 | 1 | assumed |
| 2 | Cleaning infected computers: response_cleanup | 6.0 | 29.0 | 41.3 | 1 | calculated |

### 1. Destroyed centrifuges

About 1,000 first-generation centrifuges destroyed (Institute for Science and International Security, from inspectors' counts). No published unit cost was found; $5,000, $20,000 and $100,000 each are assumptions, the high case including replacement work.

| | Formula | Gives | Stored, USD of 2010 |
|---|---|---|---|
| low | `centrifuges * unit_low` | 5,000,000 | 5,000,000 |
| central | `centrifuges * unit_central` | 20,000,000 | 20,000,000 |
| high | `centrifuges * unit_high` | 100,000,000 | 100,000,000 |

To 2025 US dollars: multiply by 1.4764 (US consumer prices).

### 2. Cleaning infected computers

About 100,000 computers infected by September 2010 (Symantec dossier, 2011). In 2025 dollars, an office PC costs $60, $290 or $413 (staff time per machine measured at four universities after the Blaster worm, Chronicle of Higher Education, March 2004, moved to 2025 dollars).

| | Formula | Gives | Stored, USD of 2025 |
|---|---|---|---|
| low | `pcs * machine_office_pc_low` | 6,000,000 | 6,000,000 |
| central | `pcs * machine_office_pc_central` | 29,000,000 | 29,000,000 |
| high | `pcs * machine_office_pc_high` | 41,300,000 | 41,300,000 |

To 2025 US dollars: multiply by 1.0000 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `centrifuges` | 1,000 | centrifuges | [Institute for Science and International Security](https://isis-online.org/isis-reports/did-stuxnet-take-out-1000-centrifuges-at-the-natanz-enrichment-plant/) “Iran decommissioned and replaced about 1,000 IR-1 centrifuges” From inspectors' counts. |
| `unit_low` | 5,000 | USD | **Our judgement.** Assumed. No published unit cost was found. |
| `unit_central` | 20,000 | USD | **Our judgement.** Assumed. |
| `unit_high` | 100,000 | USD | **Our judgement.** Assumed, including replacement work. |
| `pcs` | 100,000 | computers | Symantec, W32.Stuxnet Dossier, 2011 (no link kept) About 100,000 infected by September 2010. No page kept. |

Standard values from `data/cost_model.toml`: `machine_office_pc_central` = 290, `machine_office_pc_high` = 413, `machine_office_pc_low` = 60.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Destroyed centrifuges | Lost enrichment output is not counted. | Output of enriched uranium did not fall. |  |  |
| Cleaning infected computers | Every infected computer is priced as an office PC. | No reason on record. | Use the price of a PC that may be at home or in an office. | −$6.5M |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in the sources read.

Serious injuries: 0 / 0 / 0 (low / central / high). No serious injuries reported in the sources read.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The attacker's spending was probably more than ten times the physical damage. Strategic effects are not priced.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Johansmeyer 2024, as reviewed by GovAI 2026](https://cdn.governance.ai/Report_Assessing_the_Risk_of_AI_Enabled_Computer_Worms.pdf) | total_economic | USD 2,900,000,000 (2010) | GovAI could not find any source for this figure and does not believe the damage exceeded $800 million. |
| [Former CIA head, via Modderkolk 2024, cited by GovAI 2026](https://cdn.governance.ai/Report_Assessing_the_Risk_of_AI_Enabled_Computer_Worms.pdf) | other | USD 1,000,000,000 to 2,000,000,000 (2010) | What the operation cost the attackers, including mock centrifuges and human intelligence. It is not damage. |
