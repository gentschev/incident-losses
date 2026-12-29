# Luckin Coffee

`luckin-coffee-2019` · fraud · started 2020-04 · confidence medium

A listed coffee chain invented more than $300 million of sales.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $408M | $422M | $755M |
| Loss to society | $144M | $144M | $180M |
| Loss to those harmed, lives and injuries priced | $408M | $422M | $755M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Buyers of January 2020 securities: victim_financial_loss | 263.7 | 277.4 | 574.7 | 0 | calculated |
| 2 | Investigation, restructuring and lawsuits: legal_admin | 144.3 | 144.3 | 180.4 | 1 | calculated |

### 1. Buyers of January 2020 securities

January 2020 sales. Shares: 10.35 million at $42, worth $6.40 on the day after the fraud was admitted, a loss of $368 million (prospectus, investors' complaint). Notes of $460 million got back 91% to 96% (annual report 2020), a loss of $30 million. Less the $175 million that the company, which took the money, paid back to investors in a settlement. Low uses the higher recovery of the notes. High uses the last exchange price of $1.38 and the lower recovery, and takes no settlement off.

| | Formula | Gives | Stored, USD of 2020 |
|---|---|---|---|
| low | `(shares_main + shares_extra) * (price_paid - price_after) + notes * (1 - notes_back_high) - settlement` | 211,860,000 | 212,000,000 |
| central | `(shares_main + shares_extra) * (price_paid - price_after) + notes * (1 - mean(notes_back_low, notes_back_high)) - settlement` | 223,360,000 | 223,000,000 |
| high | `(shares_main + shares_extra) * (price_paid - price_last) + notes * (1 - notes_back_low)` | 461,817,000 | 462,000,000 |

To 2025 US dollars: multiply by 1.2439 (US consumer prices).

### 2. Investigation, restructuring and lawsuits

The company's own costs of the investigation, restructuring and lawsuits in 2020 to 2022, from its annual reports, without the fines and back taxes. The sum is what was booked, so low is the same. High is the standard range for booked costs and leaves room for what others spent.

| | Formula | Gives | Stored, USD of 2020 |
|---|---|---|---|
| low | `(costs_2020 - fines_2020) / fx("CNY", 2020) + (costs_2021 - fines_2021) / fx("CNY", 2021) + costs_2022 / fx("CNY", 2022)` | 115,722,900 | 116,000,000 |
| central | `(costs_2020 - fines_2020) / fx("CNY", 2020) + (costs_2021 - fines_2021) / fx("CNY", 2021) + costs_2022 / fx("CNY", 2022)` | 115,722,900 | 116,000,000 |
| high | `range_reported_high * ((costs_2020 - fines_2020) / fx("CNY", 2020) + (costs_2021 - fines_2021) / fx("CNY", 2021) + costs_2022 / fx("CNY", 2022))` | 144,653,624 | 145,000,000 |

To 2025 US dollars: multiply by 1.2439 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `shares_main` | 9,000,000 | shares | [Luckin Coffee annual report 2020](https://www.sec.gov/Archives/edgar/data/1767582/000110465921087180/R29.htm) “The Company received net proceeds of approximately US$364,770 from the Primary ADS Offering” |
| `shares_extra` | 1,350,000 | shares | [Luckin Coffee annual report 2020](https://www.sec.gov/Archives/edgar/data/1767582/000110465921087180/R29.htm) “closed the issuance of an additional of 1.35 million ADSs” Extra shares sold to the banks. |
| `price_paid` | 42 | USD per share | [Luckin Coffee prospectus, January 2020](https://www.sec.gov/Archives/edgar/data/1767582/000104746920000183/a2240425z424b4.htm) “PRICE US$42.00 PER ADS” |
| `price_after` | 6.4 | USD per share | [Investors' complaint, federal court in New York](https://storage.courtlistener.com/recap/gov.uscourts.nysd.532041/gov.uscourts.nysd.532041.150.0.pdf) Price on the day after the fraud was admitted. |
| `price_last` | 1.38 | USD per share | [Investors' complaint, federal court in New York](https://storage.courtlistener.com/recap/gov.uscourts.nysd.532041/gov.uscourts.nysd.532041.150.0.pdf) “to close at just $1.38 on June 26, 2020, the last day its ADSs traded” Last price on the exchange. |
| `notes` | 460,000,000 | USD | [Luckin Coffee annual report 2020](https://www.sec.gov/Archives/edgar/data/1767582/000110465921117647/a21-22184_320f.htm) Convertible notes sold in January 2020. |
| `notes_back_low` | 0.91 | share of face value | [Luckin Coffee annual report 2020](https://www.sec.gov/Archives/edgar/data/1767582/000110465921117647/a21-22184_320f.htm) “of the Notes in the amount of approximately 91%-96% of par value” Recovery of note holders, lower end. |
| `notes_back_high` | 0.96 | share of face value | [Luckin Coffee annual report 2020](https://www.sec.gov/Archives/edgar/data/1767582/000110465921117647/a21-22184_320f.htm) “of the Notes in the amount of approximately 91%-96% of par value” Recovery of note holders, upper end. |
| `settlement` | 175,000,000 | USD | [Luckin Coffee annual report 2022](https://www.sec.gov/Archives/edgar/data/1767582/000110465923042448/lk-20221231x20f.htm) “The amount of the Federal Class Settlement is $175 million.” |
| `costs_2020` | 475,300,000 | CNY | [Luckin Coffee annual report 2020](https://www.sec.gov/Archives/edgar/data/1767582/000110465921117647/a21-22184_320f.htm) “Transactions and Restructuring in a total amount of RMB475.3million (US$72.8 million) in 2020” Losses and expenses related to the fabricated transactions and restructuring. |
| `fines_2020` | 87,500,000 | CNY | [Luckin Coffee annual report 2020](https://www.sec.gov/Archives/edgar/data/1767582/000110465921117647/a21-22184_320f.htm) “relevant allowance in a total amount of RMB87.5 million (US$13.4 million)” Fines and back taxes in that total. |
| `costs_2021` | 339,600,000 | CNY | [Luckin Coffee annual report 2021](https://www.sec.gov/Archives/edgar/data/1767582/000110465922045671/lk-20211231x20f.htm) “Transactions and Restructuring in a total amount of RMB339.6 million (US$53.3 million) in 2021” |
| `fines_2021` | 27,700,000 | CNY | [Luckin Coffee annual report 2021](https://www.sec.gov/Archives/edgar/data/1767582/000110465922045671/lk-20211231x20f.htm) “loss of VAT correction of Fabricated Transactions of RMB27.7 million (US$4.3 million)” |
| `costs_2022` | 75,200,000 | CNY | [Luckin Coffee annual report 2022](https://www.sec.gov/Archives/edgar/data/1767582/000110465923042448/lk-20221231x20f.htm) “Transactions and Restructuring in a total amount of RMB75.2 million (US$10.9 million) in 2022” |

Standard values from `data/cost_model.toml`: `range_reported_high` = 1.25.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Buyers of January 2020 securities | Only securities that the company sold in January 2020 are counted, at prices just after the fraud was admitted. | Those buyers paid money in on false accounts. The company recovered later, so holders who waited lost less. |  |  |
| Buyers of January 2020 securities | The $175 million that the company paid to investors in a settlement is taken off. | It came from the company, which had taken the money. The same rule is used for Steinhoff. | Do not take it off. *Disputed:* A reviewer would say that the settlement also covers people who bought older shares on the exchange, so not all of it went back to the buyers of January 2020. | +$218M |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No direct deaths in the sources read. Suicides linked to the losses were not researched.

Serious injuries: 0 / 0 / 0 (low / central / high). Zero by type of event: a loss of money with no accident or violence. Illness from stress was not researched.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The loss is measured on securities sold by the company in January 2020, at prices just after the fraud was admitted. The company recovered, so holders who waited lost less. Falls in the price of older shares and the $180 million penalty are not counted. Dated by when it was found or collapsed; the conduct began in 2019.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [US Securities and Exchange Commission](https://www.sec.gov/newsroom/press-releases/2020-319) | fine_penalty | USD 180,000,000 (2020) | Penalty. A transfer. |
| [US Securities and Exchange Commission (money raised)](https://www.sec.gov/newsroom/press-releases/2020-319) | other | USD 864,000,000 (2020) | Raised from investors while the fraud ran. An exposure, not a loss. |
| [Luckin Coffee annual report 2020](https://www.sec.gov/Archives/edgar/data/1767582/000110465921087180/R29.htm) | other | USD 364,770,000 (2020) | Cash from 9 million new shares sold in January 2020, after bank fees, in thousands. A further 1.35 million shares brought $54.7 million. |
