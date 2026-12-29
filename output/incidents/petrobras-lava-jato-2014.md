# Petrobras bribery scheme (Lava Jato)

`petrobras-lava-jato-2014` · misconduct_legal · started 2004 · confidence medium

Contractors overcharged Brazil's state oil company and paid part of the money to executives and politicians.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $48.7M | $3.67B | $13.9B |
| Loss to society | $48.7M | $146M | $487M |
| Loss to those harmed, lives and injuries priced | $48.7M | $3.67B | $13.9B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Overcharging less money returned: victim_financial_loss | 0.0 | 3,525.6 | 13,408.8 | 0 | calculated |
| 2 | Lawyers and investigations: legal_admin | 48.7 | 146.2 | 487.2 | 1 | assumed |

### 1. Overcharging less money returned

Overcharging of 12.3 billion reais by 24 firms (audit court, 2020) less 8.05 billion returned by 2025, taken as 6.2 billion in 2014 money. High: the court's wider estimate of 29.4 billion less the same. Low: the company's own 6.2 billion, all returned.

| | Formula | Gives | Stored, BRL of 2014 |
|---|---|---|---|
| low | `zero_low` | 0 | 0 |
| central | `overcharge - returned / prices_2014_2025` | 6,107,692,308 | 6,100,000,000 |
| high | `overcharge_wide - returned / prices_2014_2025` | 23,258,250,563 | 23,200,000,000 |

To 2025 US dollars: divide by 2.353 BRL for a dollar, then multiply by 1.3599 (US consumer prices).

### 2. Lawyers and investigations

Assumption, not measured: lawyers, investigations and administration at 1%, 3% and 10% of the fine and class action. The penalty itself is a transfer and is not counted.

| | Formula | Gives | Stored, USD of 2018 |
|---|---|---|---|
| low | `legal_other_low * (class_action + fine)` | 38,030,000 | 38,000,000 |
| central | `legal_other_central * (class_action + fine)` | 114,090,000 | 114,000,000 |
| high | `legal_other_high * (class_action + fine)` | 380,300,000 | 380,000,000 |

To 2025 US dollars: multiply by 1.2821 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `overcharge` | 12,300,000,000 | BRL | [Brazilian Federal Court of Accounts, 2020, 24 firms](https://portal.tcu.gov.br/imprensa/noticias/tcu-aponta-que-cartel-causou-prejuizos-de-r-18-bilhoes-a-petrobras) “causaram prejuízo à Petrobras de R$ 12,3 bilhões” Tenders of 2004 to 2012. |
| `overcharge_wide` | 29,450,558,255 | BRL | [Brazilian Federal Court of Accounts, ruling 1568/2020](https://pesquisa.apps.tcu.gov.br/doc/acordao-completo/1568/2020/Plen%C3%A1rio) “o valor total de R$ 29.450.558.255,26” 17 percent of all contracts with every firm that paid bribes. |
| `returned` | 8,050,000,000 | BRL | [Petrobras sustainability report 2025](https://issuu.com/estantepetrobras/docs/sustainability_report_2025/90) “we recovered the approximate amount of BRL 8.05 billion” In money of each year. |
| `prices_2014_2025` | 1.3 | times | **Our judgement.** Brings money returned over several years to 2014 prices. Our figure, from the working papers. The basis gives only the result, 6.2 billion. |
| `zero_low` | 0 | BRL | **Our judgement.** The company's own estimate of the overcharge is 6.194 billion reais, almost exactly what was returned in 2014 money. Nothing is left. |
| `own_estimate` | 6,194,000,000 | BRL | [Petrobras annual accounts](https://www.sec.gov/Archives/edgar/data/1119639/000156459018006021/pbr-6k_20180316.htm) “recognized in 2014 a write-off in the amount of R$6,194 million” Used only for an alternative. |
| `class_action` | 2,950,000,000 | USD | [Petrobras, 2018](https://www.sec.gov/Archives/edgar/data/1119639/000130901418000011/htm_11841.htm) “Petrobras has agreed to pay US$ 2.95 billion to resolve claims” |
| `fine` | 853,000,000 | USD | [BBC News, 2018](https://www.bbc.com/news/business-45670510) “Petrobras hit with $853m corruption fine” |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Overcharging less money returned | The audit court's estimate for 24 firms is the central amount. | Estimates run from 6 to 42 billion reais. This one covers the firms in the cartel and leaves out later contract changes. | Use the company's own estimate, before returns. *Disputed:* A reviewer would say that the choice of estimate decides the result and that no source settles it. | +$54.3M |
| Overcharging less money returned | Money returned is taken off after bringing it to 2014 prices. | It was returned by the firms that overcharged, over several years of high inflation. | Take it off at face value. | −$1.07B |
| the whole record | Lost jobs and output in Brazilian construction are left out. | They are debated and followed from the enforcement of the law. |  |  |
| the whole record | The fine and the class action are not counted. | They are transfers. The class action was paid by the company to its own past shareholders. |  |  |
| the whole record | The overlap with the Odebrecht record is left in both records. | Do not add the two records without a deduction. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No direct deaths in the sources read. Suicides linked to the losses were not researched.

Serious injuries: 0 / 0 / 0 (low / central / high). Zero by type of event: a loss of money with no accident or violence. Illness from stress was not researched.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Estimates of the overcharge run from 6 to 42 billion reais. Lost jobs and output in Brazilian construction after the arrests are debated and are not included; they would be a consequence of enforcement. Overlaps with the Odebrecht record.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Petrobras annual accounts](https://www.sec.gov/Archives/edgar/data/1119639/000156459018006021/pbr-6k_20180316.htm) | victim_financial_loss | BRL 6,194,000,000 (2014) | Company's estimate of overpayments that it had booked as assets. |
| [Petrobras (US class action)](https://www.sec.gov/Archives/edgar/data/1119639/000130901418000011/htm_11841.htm) | settlement_compensation | USD 2,950,000,000 (2018) | Paid by the company to its own past shareholders. A transfer. |
| [BBC News](https://www.bbc.com/news/business-45670510) | fine_penalty | USD 853,000,000 (2018) | Fine. A transfer. |
| [Brazilian Federal Court of Accounts (24 firms)](https://portal.tcu.gov.br/imprensa/noticias/tcu-aponta-que-cartel-causou-prejuizos-de-r-18-bilhoes-a-petrobras) | victim_financial_loss | BRL 12,300,000,000 (2014) | Overcharging in tenders from 2004 to 2012, without later contract changes. |
| [Brazilian Federal Court of Accounts (wider estimate)](https://pesquisa.apps.tcu.gov.br/doc/acordao-completo/1568/2020/Plen%C3%A1rio) | victim_financial_loss | BRL 29,450,558,255 (2014) | 17% of all contracts with every firm that paid bribes, with later contract changes. |
| [Petrobras sustainability report 2025](https://issuu.com/estantepetrobras/docs/sustainability_report_2025/90) | settlement_compensation | BRL 8,050,000,000 (2025) | Returned to the company through settlements by the end of 2025, in money of each year. |
