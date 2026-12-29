# Shamoon attack on Saudi Aramco

`shamoon-saudi-aramco-2012` · cyber · started 2012-08-15 · confidence low

Wiper malware destroyed data on about 35,000 office computers at the Saudi state oil company. Oil production continued, but office work ran on paper for weeks and full recovery took about five months.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $15.8M | $22.4M | $59.5M |
| Loss to society | $15.8M | $22.4M | $59.5M |
| Loss to those harmed, lives and injuries priced | $15.8M | $22.4M | $59.5M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Wiped computers: response_cleanup | 12.3 | 15.4 | 45.5 | 1 | calculated |
| 2 | Replacement hard drives: property_damage | 3.5 | 7.0 | 14.0 | 1 | assumed |
| 3 | Slowed office and tanker work: business_interruption | not measured | not measured | not measured | not known |  |

### 1. Wiped computers

35,000 computers wiped (CNN, 2015) at the wiped-PC price of the worm cost schedule: $350, $440 or $1,300 in 2025 dollars (Lloyd's Bashe scenario report, 2019, $350 per device).

| | Formula | Gives | Stored, USD of 2025 |
|---|---|---|---|
| low | `wiped * machine_wiped_pc_low` | 12,250,000 | 12,300,000 |
| central | `wiped * machine_wiped_pc_central` | 15,400,000 | 15,400,000 |
| high | `wiped * machine_wiped_pc_high` | 45,500,000 | 45,500,000 |

To 2025 US dollars: multiply by 1.0000 (US consumer prices).

### 2. Replacement hard drives

About 50,000 replacement drives bought at raised prices (Dark Reading). The price of $50, $100 or $200 each is assumed.

| | Formula | Gives | Stored, USD of 2012 |
|---|---|---|---|
| low | `drives * drive_low` | 2,500,000 | 2,500,000 |
| central | `drives * drive_central` | 5,000,000 | 5,000,000 |
| high | `drives * drive_high` | 10,000,000 | 10,000,000 |

To 2025 US dollars: multiply by 1.4022 (US consumer prices).

### 3. Slowed office and tanker work

Five months of slowed office work and tanker trucks turned away. Crude output was not affected. The company never published a cost and the earlier $30 million was an assumption.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `wiped` | 35,000 | computers | [CNN Money, 5 August 2015](https://money.cnn.com/2015/08/05/technology/aramco-hack/index.html) “35,000 computers were partially wiped or totally destroyed” |
| `drives` | 50,000 | drives | [Dark Reading, inside the aftermath of the Saudi Aramco breach](https://www.darkreading.com/cyberattacks-data-breaches/inside-the-aftermath-of-the-saudi-aramco-breach) “Aramco paid higher prices to get those 50,000 drives” |
| `drive_low` | 50 | USD | **Our judgement.** Assumed. |
| `drive_central` | 100 | USD | **Our judgement.** Assumed. |
| `drive_high` | 200 | USD | **Our judgement.** Assumed. |

Standard values from `data/cost_model.toml`: `machine_wiped_pc_central` = 440, `machine_wiped_pc_high` = 1300, `machine_wiped_pc_low` = 350.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Slowed office and tanker work | Left unmeasured. | The company never published a cost and the earlier $30 million was an assumption. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in the sources read.

Serious injuries: 0 / 0 / 0 (low / central / high). No serious injuries reported in the sources read.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The company has never published a cost.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Kshetri 2016, IEEE IT Professional (author copy)](https://libres.uncg.edu/ir/uncg/f/N_Kshetri_Cybersecurity_Strategies_2016.pdf) | total_economic | USD 15,000,000 (2012) | Stated as "over" $15 million without a breakdown. Looks like a partial figure, since replacing hardware alone would cost about that much. |
