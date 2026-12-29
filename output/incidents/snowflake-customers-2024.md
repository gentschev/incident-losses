# Snowflake customer data thefts

`snowflake-customers-2024` · cyber · started 2024-04 · confidence low

Attackers used old stolen passwords to log in to the cloud databases of about 165 companies, including AT&T and Ticketmaster, where a second login step was not switched on.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $11.8M | $87.2M | $342M |
| Loss to society | $9.75M | $84.7M | $339M |
| Loss to those harmed, lives and injuries priced | $11.8M | $87.2M | $342M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Investigation, notices and legal work: response_cleanup | 9.7 | 84.7 | 338.7 | 1 | assumed |
| 2 | Ransoms paid: victim_financial_loss | 2.1 | 2.6 | 3.2 | 0 | adopted |

### 1. Investigation, notices and legal work

165 companies at an assumed $500,000 each (high: $2 million) for investigation, notices and legal work. Low is the only published figure, the $9.5 million of losses in the court documents, which covers part of the victims.

| | Formula | Gives | Stored, USD of 2024 |
|---|---|---|---|
| low | `court_losses` | 9,500,000 | 9,500,000 |
| central | `companies * cost_central` | 82,500,000 | 82,500,000 |
| high | `companies * cost_high` | 330,000,000 | 330,000,000 |

To 2025 US dollars: multiply by 1.0263 (US consumer prices).

### 2. Ransoms paid

Ransoms of about $2.5 million, from the court documents. Low and high are the standard range for booked costs (0.8 and 1.25 times).

| | Formula | Gives | Stored, USD of 2024 |
|---|---|---|---|
| low | `ransoms * range_reported_low` | 2,000,000 | 2,000,000 |
| central | `ransoms` | 2,500,000 | 2,500,000 |
| high | `ransoms * range_reported_high` | 3,125,000 | 3,120,000 |

To 2025 US dollars: multiply by 1.0263 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `court_losses` | 9,500,000 | USD | [US court documents, via The Record](https://therecord.media/guilty-plea-snowflake-hack-connor-riley-moucka) “Court documents said victim companies suffered about $9.5 million in losses related to the breaches” A legal minimum covering part of the victims. |
| `companies` | 165 | companies | Mandiant count of companies notified, as in the record summary (no link kept) About 165 companies. |
| `cost_high` | 2,000,000 | USD a company | **Our judgement.** Allowance. Four times the central case. Part of the companies had tens of millions of customers to inform. |
| `ransoms` | 2,500,000 | USD | [US court documents, via The Record](https://therecord.media/guilty-plea-snowflake-hack-connor-riley-moucka) About $2.5 million, from the court documents. |
| `cost_central` | 500,000 | USD a company | **Our judgement.** Allowance. Investigation, notices and legal work at a large company whose cloud database was copied, with no systems down. Well below the $29 million that Maximus booked after the MOVEit theft and the $138 million of Capital One, because most of the 165 companies published nothing. High uses $2 million. |

Standard values from `data/cost_model.toml`: `range_reported_high` = 1.25, `range_reported_low` = 0.8.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Investigation, notices and legal work | Cost is an assumed amount per company. | Only a court minimum of $9.5 million is published. | Use the court figure. | −$74.9M |
| the whole record | Harm to the people whose records were taken is left out. | It is not measured. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in the sources read.

Serious injuries: 0 / 0 / 0 (low / central / high). No serious injuries reported in the sources read.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Harm to the hundreds of millions of people whose records were taken is not measured.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [US court documents, via The Record](https://therecord.media/guilty-plea-snowflake-hack-connor-riley-moucka) | other | USD 9,500,000 (2024) | Losses accepted in the plea. A legal minimum covering part of the victims. |
| [AT&T class settlement, via BankInfoSecurity](https://www.bankinfosecurity.com/judge-advances-177-million-att-data-breach-settlement-a-28781) | settlement_compensation | USD 28,000,000 (2025) | Only $28 million of the $177 million usually quoted relates to this event; $149 million is for an earlier leak. |
