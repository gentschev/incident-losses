# Colonial Pipeline ransomware

`colonial-pipeline-2021` · cyber · started 2021-05-07 · confidence low

Ransomware on office systems led the operator to shut the main fuel pipeline to the US East Coast for six days. Panic buying emptied many filling stations.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $10.8M | $16.4M | $28.4M |
| Loss to society | $4.17M | $6.95M | $11.6M |
| Loss to those harmed, lives and injuries priced | $10.8M | $16.4M | $28.4M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Ransom less money seized: victim_financial_loss | 2.5 | 2.5 | 5.2 | 0 | calculated |
| 2 | Pipeline fees lost at margin: business_interruption | 8.3 | 13.9 | 23.2 | 0.5 | calculated |
| 3 | Operator's own response: response_cleanup | not measured | not measured | not measured | not known |  |
| 4 | Higher pump prices: victim_financial_loss | not measured | not measured | not measured | 0 |  |
| 5 | Queues and longer trips: time_loss (beside the loss, not added) | not measured | not measured | not measured | not known |  |

### 1. Ransom less money seized

Ransom of about $4.4 million less the $2.3 million seized.

| | Formula | Gives | Stored, USD of 2021 |
|---|---|---|---|
| low | `ransom - seized` | 2,100,000 | 2,100,000 |
| central | `ransom - seized` | 2,100,000 | 2,100,000 |
| high | `ransom` | 4,400,000 | 4,400,000 |

To 2025 US dollars: multiply by 1.1881 (US consumer prices).

### 2. Pipeline fees lost at margin

About 15 million barrels not moved (2.5 million a day for six days, US Energy Information Administration) at an assumed fee of $1.30 a barrel, $19.5 million. Margin 60 percent, the default for oil. Low takes off 40 percent, the standard for an estimate, for catch-up in later weeks. High counts all fees as lost, with no cost saved. Trucks, ships and stocks replaced part, so the share is 0.5.

| | Formula | Gives | Stored, USD of 2021 |
|---|---|---|---|
| low | `barrels_day * days_shut * fee * margin_mining * range_estimate_low` | 7,020,000 | 7,020,000 |
| central | `barrels_day * days_shut * fee * margin_mining` | 11,700,000 | 11,700,000 |
| high | `barrels_day * days_shut * fee` | 19,500,000 | 19,500,000 |

To 2025 US dollars: multiply by 1.1881 (US consumer prices).

### 3. Operator's own response

The operator's own investigation and restoration. It published no figure.

### 4. Higher pump prices

Motorists paid about 4 cents a gallon more in affected areas (Tsvetanov and Slaria, 2021). The money went to sellers. The gallons affected were not compiled.

### 5. Queues and longer trips

Queues, longer trips and longer trucking. No source gives an amount; the earlier $60 million was a judgement.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `seized` | 2,300,000 | USD | [US Department of Justice, ransom recovered](https://www.justice.gov/archives/opa/pr/department-justice-seizes-23-million-cryptocurrency-paid-ransomware-extortionists-darkside) “it has seized 63.7 bitcoins currently valued at approximately $2.3 million” |
| `ransom` | 4,400,000 | USD | [US Department of Justice](https://www.justice.gov/archives/opa/pr/department-justice-seizes-23-million-cryptocurrency-paid-ransomware-extortionists-darkside) 75 bitcoin, about $4.4 million when paid. |
| `barrels_day` | 2,500,000 | barrels a day | US Energy Information Administration (no link kept) Pipeline volume. No page kept. |
| `days_shut` | 6 | days | US Energy Information Administration (no link kept) Days shut. |
| `fee` | 1.3 | USD a barrel | **Our judgement.** Allowance. Fee for moving a barrel over the length of the line, about 3 cents a gallon. |

Standard values from `data/cost_model.toml`: `margin_mining` = 0.6, `range_estimate_low` = 0.6.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Pipeline fees lost at margin | Half is a loss to society. | Trucks, ships and stocks replaced part. | *Disputed:* A reviewer would set one rule for money seized, frozen or returned, and for higher prices paid by buyers. | not worked out |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in the sources read.

Serious injuries: 0 / 0 / 0 (low / central / high). No serious injuries reported in the sources read.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The political effect was far larger than the economic loss.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Bellamkonda 2024, IAEME journal](https://iaeme.com/MasterAdmin/Journal_uploads/IJRCAIT/VOLUME_7_ISSUE_2/IJRCAIT_07_02_110.pdf) | total_economic | USD 2,100,000,000 (2021) | No method, and the sourcing could not be traced. Published in a journal with little evident review. We do not trust it. |
| [US Department of Justice, ransom recovered](https://www.justice.gov/archives/opa/pr/department-justice-seizes-23-million-cryptocurrency-paid-ransomware-extortionists-darkside) | other | USD 2,300,000 (2021) | Part of the 75 bitcoin ransom (about $4.4 million when paid) that was seized back. |
