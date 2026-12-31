# Lehman Brothers bankruptcy: value destroyed in the insolvency

`lehman-bankruptcy-2008` · financial_market · started 2008-09-15 · confidence medium

The largest bankruptcy in US history. Federal Reserve Bank of New York economists estimated what the insolvency process itself destroyed.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $68.8B | $83.6B | $96.3B |
| Loss to society | at least $8.97B | at least $11.1B | at least $11.1B |
| Loss to those harmed, lives and injuries priced | $68.8B | $83.6B | $96.3B |

The loss to society is a minimum. For a part of the loss nobody knows how much of it others gained, and that part is left out of it.

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Fees of lawyers and administrators: legal_admin | 8,971.8 | 11,065.2 | 11,065.2 | 1 | adopted |
| 2 | Value lost in the bankruptcy process: other_loss | 59,812.1 | 72,522.1 | 85,232.2 | not known | adjusted |

### 1. Fees of lawyers and administrators

Fees of the main bankruptcy of $6B, plus $1.4B for the broker-dealer under the Securities Investor Protection Act.

| | Formula | Gives | Stored, USD of 2008 |
|---|---|---|---|
| low | `fees_main` | 6,000,000,000 | 6,000,000,000 |
| central | `fees_main + fees_broker` | 7,400,000,000 | 7,400,000,000 |
| high | `fees_main + fees_broker` | 7,400,000,000 | 7,400,000,000 |

To 2025 US dollars: multiply by 1.4953 (US consumer prices).

### 2. Value lost in the bankruptcy process

Federal Reserve Bank of New York: $46B to $63B destroyed by the bankruptcy process, less the $6B of fees counted above. It is made up of delay for creditors, lost client relationships and other indirect costs. Central is the middle of the range. Part is waste and part is transfer; the source does not split it, so the share for society is left open.

| | Formula | Gives | Stored, USD of 2008 |
|---|---|---|---|
| low | `destroyed_low - fees_main` | 40,000,000,000 | 40,000,000,000 |
| central | `mean(destroyed_low, destroyed_high) - fees_main` | 48,500,000,000 | 48,500,000,000 |
| high | `destroyed_high - fees_main` | 57,000,000,000 | 57,000,000,000 |

To 2025 US dollars: multiply by 1.4953 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `fees_main` | 6,000,000,000 | USD | [Federal Reserve Bank of New York, Liberty Street Economics, January 2019](https://libertystreeteconomics.newyorkfed.org/2019/01/how-much-value-was-destroyed-by-the-lehman-bankruptcy) “fees were substantial, amounting to about $6 billion for Chapter 11” |
| `fees_broker` | 1,400,000,000 | USD | [Federal Reserve Bank of New York, Liberty Street Economics, January 2019](https://libertystreeteconomics.newyorkfed.org/2019/01/how-much-value-was-destroyed-by-the-lehman-bankruptcy) “These estimates exclude fees and expenses from the SIPA proceedings, which are an additional $1.4 billion” |
| `destroyed_low` | 46,000,000,000 | USD | [Federal Reserve Bank of New York, Liberty Street Economics, January 2019](https://libertystreeteconomics.newyorkfed.org/2019/01/how-much-value-was-destroyed-by-the-lehman-bankruptcy) “we estimate value destruction to be on the order of $46 billion to $63 billion” |
| `destroyed_high` | 63,000,000,000 | USD | [Federal Reserve Bank of New York, Liberty Street Economics, January 2019](https://libertystreeteconomics.newyorkfed.org/2019/01/how-much-value-was-destroyed-by-the-lehman-bankruptcy) “we estimate value destruction to be on the order of $46 billion to $63 billion” |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Value lost in the bankruptcy process | The published range less the fees that have their own row. | The range contains the $6B of fees. | Leave the fees in, as the source does. | none |
| Value lost in the bankruptcy process | The share lost to society is left open. | Part is waste and part is transfer. The source does not split it. |  |  |
| the whole record | The record is part of the financial crisis and is not added to totals. | The same loss is inside that record. |  |  |
| the whole record | Unpaid claims of creditors are left out. | No reason on record beyond the scope: the record is about what the insolvency itself destroyed. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No direct deaths in the sources read. Suicides linked to the losses were not researched.

Serious injuries: 0 / 0 / 0 (low / central / high). 0 because the kind of event rules it out: a money loss with no physical harm.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Inside the global financial crisis record; do not add. Creditors' unpaid claims are not included.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Federal Reserve Bank of New York, Liberty Street Economics](https://libertystreeteconomics.newyorkfed.org/2019/01/how-much-value-was-destroyed-by-the-lehman-bankruptcy) | total_economic | USD 46,000,000,000 to 63,000,000,000 (2008) | Fees, creditors' cost of having money tied up, lost client relationships and indirect costs. The authors say some of it is economic distress or transfers. |
