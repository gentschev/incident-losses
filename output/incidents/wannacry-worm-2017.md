# WannaCry ransomware worm

`wannacry-worm-2017` · cyber · started 2017-05-12 · confidence low

Ransomware built on a stolen US spy tool spread to at least 230,000 computers in 150 countries within a day, hitting a third of English hospital trusts, before a researcher triggered its off switch.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $164M | $288M | $654M |
| Loss to society | $164M | $288M | $654M |
| Loss to those harmed, lives and injuries priced | $164M | $288M | $654M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | English health service lost care: health_care | 10.0 | 32.1 | 54.6 | 1 | adopted |
| 2 | English health service IT costs: response_cleanup | 74.0 | 123.4 | 209.6 | 1 | adopted |
| 3 | Encrypted computers elsewhere: response_cleanup | 80.0 | 132.0 | 390.0 | 1 | calculated |
| 4 | Interruption outside health service: business_interruption | not measured | not measured | not measured | not known |  |

### 1. English health service lost care

NHS lost output. Department of Health figure for central; low is the £5.9 million found by Ghafur and others (2019) for hospital activity. High is the standard for an estimate, 1.7 times.

| | Formula | Gives | Stored, GBP of 2017 |
|---|---|---|---|
| low | `study_activity` | 5,900,000 | 5,900,000 |
| central | `dh_lost_output` | 19,000,000 | 19,000,000 |
| high | `dh_lost_output * range_estimate_high` | 32,300,000 | 32,300,000 |

To 2025 US dollars: divide by 0.777 GBP for a dollar, then multiply by 1.3134 (US consumer prices).

### 2. English health service IT costs

NHS IT costs, Department of Health. £72 million of the £73 million is a model of the work after the attack and not a count. Low and high are the standard range for an estimate (0.6 and 1.7 times).

| | Formula | Gives | Stored, GBP of 2017 |
|---|---|---|---|
| low | `(dh_it) * range_estimate_low` | 43,800,000 | 43,800,000 |
| central | `dh_it` | 73,000,000 | 73,000,000 |
| high | `(dh_it) * range_estimate_high` | 124,100,000 | 124,000,000 |

To 2025 US dollars: divide by 0.777 GBP for a dollar, then multiply by 1.3134 (US consumer prices).

### 3. Encrypted computers elsewhere

Rest of the world. At least 230,000 computers encrypted; 300,000 in the central and high cases. Price of a wiped or encrypted PC in the worm cost schedule: $350, $440 or $1,300 in 2025 dollars (Lloyd's Bashe scenario report, 2019, $350 per device).

| | Formula | Gives | Stored, USD of 2025 |
|---|---|---|---|
| low | `pcs_low * machine_wiped_pc_low` | 80,500,000 | 80,000,000 |
| central | `pcs * machine_wiped_pc_central` | 132,000,000 | 132,000,000 |
| high | `pcs * machine_wiped_pc_high` | 390,000,000 | 390,000,000 |

To 2025 US dollars: multiply by 1.0000 (US consumer prices).

### 4. Interruption outside health service

Car plants, telecoms companies and other firms outside the English health service that stopped for a day or more. No total exists. Insured losses of $50 to 60 million (Verisk) point to a few hundred million at most. The GovAI figure of $1 billion scales up one estimate for English hospitals.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `study_activity` | 5,900,000 | GBP | Ghafur and others 2019 (no link kept) Lost hospital activity. No page kept. |
| `dh_lost_output` | 19,000,000 | GBP | [UK Department of Health and Social Care](https://assets.publishing.service.gov.uk/media/5bbe1250ed915d732b99254c/securing-cyber-resilience-in-health-and-care-september-2018-update.pdf) “approximately £19m of lost output” |
| `dh_it` | 73,000,000 | GBP | [UK Department of Health and Social Care, 2018](https://assets.publishing.service.gov.uk/media/5bbe1250ed915d732b99254c/securing-cyber-resilience-in-health-and-care-september-2018-update.pdf) IT work, £72 million of it modelled. |
| `pcs_low` | 230,000 | computers | Press counts of the outbreak (no link kept) At least 230,000 computers encrypted. |
| `pcs` | 300,000 | computers | **Our judgement.** Rounded up from the 230,000 of the first count, because later press reports speak of about 300,000. |

Standard values from `data/cost_model.toml`: `machine_wiped_pc_central` = 440, `machine_wiped_pc_high` = 1300, `machine_wiped_pc_low` = 350, `range_estimate_high` = 1.7, `range_estimate_low` = 0.6.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Encrypted computers elsewhere | 300,000 computers are used centrally, not the 230,000 minimum. | Later press reports speak of about 300,000. | Use 230,000. | −$30.8M |
| Interruption outside health service | Left unmeasured, so the total is a lower bound. | No total exists. The GovAI figure scales up one estimate for English hospitals. | *Disputed:* A reviewer would not treat the GovAI figure as independent, because it was cross-checked against the same health service costs we use. | not worked out |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths attributed in the UK government review. More than 19,000 appointments were cancelled.

Serious injuries: 0 / 0 / 0 (low / central / high). No serious injuries reported in the sources read.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The $4 billion figure repeated in most lists is the first Cyence forecast from the weekend of the attack. Our total leaves out interruption outside the English health service because nobody measured it, so it is a lower bound. GovAI (2026) gives $1 billion with low confidence; insured losses were $50 to 60 million.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Centre for the Governance of AI (GovAI), Halstead and Righetti 2026](https://cdn.governance.ai/Report_Assessing_the_Risk_of_AI_Enabled_Computer_Worms.pdf) | total_economic | USD 1,000,000,000 (2026) | Best estimate about $1 billion, credible range $1 billion to $4 billion. Built from cost per infected machine and cross-checked with UK health service costs and other methods. The authors say they have low confidence in it. |
| [Cyence, via CSO](https://www.csoonline.com/article/561675/this-is-how-much-the-wannacry-ransomware-attack-will-cost.html) | business_interruption | USD 8,000,000,000 (2017) | A forecast made five days into the event, doubled from $4 billion two days earlier. Never updated. The $4 billion version is the one usually quoted as the outcome. |
| [UK Department of Health and Social Care](https://assets.publishing.service.gov.uk/media/5bbe1250ed915d732b99254c/securing-cyber-resilience-in-health-and-care-september-2018-update.pdf) | other | GBP 92,000,000 (2017) | National Health Service in England only: £19 million of lost care and £73 million of IT work, of which £72 million is modelled and not measured. |
| [Verisk PCS, insured loss](https://www.verisk.com/4a25ed/siteassets/media/pcs/pcs-cyber-catastrophe-notpetyas-tail.pdf) | insured | USD 50,000,000 to 60,000,000 (2017) | Insured losses worldwide. The gap to billions in claimed economic loss would need insurance to cover about 1 percent of losses. |
