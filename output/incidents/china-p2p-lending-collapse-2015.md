# Chinese peer-to-peer lending collapse

`china-p2p-lending-collapse-2015` · fraud · started 2015-12 · confidence low

Thousands of online lending platforms failed after fraud and defaults, starting with the Ezubao Ponzi scheme.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $46.1B | $91.6B | $151B |
| Loss to society | at least $0 | at least $0 | at least $0 |
| Loss to those harmed, lives and injuries priced | $46.1B | $91.6B | $151B |

The loss to society is a minimum. For a part of the loss nobody knows how much of it others gained, and that part is left out of it.

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Still owed to lenders: victim_financial_loss | 46,058.2 | 91,637.4 | 151,199.9 | not known | adopted |
| 2 | Lawyers and administration: legal_admin | not measured | not measured | not measured | 1 |  |

### 1. Still owed to lenders

Central: still owed to lenders at the end of 2021 (regulator). High: owed a year earlier. Low takes half, for later court payouts, mostly 5% to 35%, and for loans that would have failed without fraud (our judgement). Seized assets not yet paid out count as lost. Theft and ordinary bad loans are not separated, so the share for society is left open.

| | Formula | Gives | Stored, CNY of 2021 |
|---|---|---|---|
| low | `half * owed_2021` | 248,700,000,000 | 250,000,000,000 |
| central | `owed_2021` | 497,400,000,000 | 497,400,000,000 |
| high | `owed_2020` | 820,700,000,000 | 820,700,000,000 |

To 2025 US dollars: divide by 6.449 CNY for a dollar, then multiply by 1.1881 (US consumer prices).

### 2. Lawyers and administration

The cost of courts, lawyers and liquidators was not looked up. The other large frauds have such a row, so this total is a little too low beside them.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `owed_2021` | 497,400,000,000 | CNY | [Caixin, quoting the banking regulator](https://finance.caixin.com/m/2022-04-22/101875060.html) “未兑付余额由8207亿元压降至4974亿元” At the end of 2021. |
| `owed_2020` | 820,700,000,000 | CNY | [Caixin, quoting the banking regulator](https://finance.caixin.com/m/2022-04-22/101875060.html) “未兑付余额由8207亿元压降至4974亿元” A year earlier. |
| `half` | 0.5 | share | **Our judgement.** Allows for later court payouts, mostly 5 to 35 percent, and for loans that would have failed without fraud. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Still owed to lenders | All money still owed counts, whether the platform was a fraud or its borrowers defaulted. | No source separates the two. | Count half. *Disputed:* A reviewer would say that ordinary bad loans do not belong in a list of frauds, and that this is the largest record in the group. | −$45.8B |
| Still owed to lenders | The share that is a loss to society is left open. | Theft moves money. A bad loan can mean money used up. The two are not separated. |  |  |
| Still owed to lenders | Assets seized but not paid out still count as lost. | Seized money is not the same as money returned. |  |  |
| the whole record | Thousands of failures over five years are one record. | The figure published by the regulator covers all of them. |  |  |
| Still owed to lenders | The last official figure, for the end of 2021, is used. | No official figure after 2021 was found. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No direct deaths in the sources read. Suicides linked to the losses were not researched.

Serious injuries: 0 / 0 / 0 (low / central / high). Zero by type of event: a loss of money with no accident or violence. Illness from stress was not researched.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

A class of thousands of failures over five years, not one event. Includes honest loan defaults as well as fraud. No official figure after 2021 was found.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Caixin Global, quoting the head of the banking regulator](https://www.caixinglobal.com/2020-11-07/chinas-3-year-crackdown-leaves-just-3-p2p-lenders-standing-101624086.html) | victim_financial_loss | CNY 800,000,000,000 (2020) | Money investors were still owed by failed platforms in August 2020. Part may be recovered. |
| [South China Morning Post (Ezubao only)](https://www.scmp.com/news/china/society/article/2110836/chinas-bernie-madoff-jailed-life-huge-fundraising-fraud) | victim_financial_loss | CNY 50,000,000,000 (2015) | Money taken in by the largest single fraud, before payouts to earlier investors. Part of the failures before 2020, so it should not be added. |
| [Caixin, quoting the banking regulator (end of 2021)](https://finance.caixin.com/m/2022-04-22/101875060.html) | victim_financial_loss | CNY 497,400,000,000 (2021) | Still owed to lenders at the end of 2021, down from 820.7 billion a year earlier. |
| [Caixin Global (seized assets)](https://www.caixinglobal.com/2021-02-27/chinese-police-snatch-back-80-billion-yuan-from-disgraced-p2p-platforms-101668233.html) | other | CNY 80,000,000,000 (2021) | Assets seized by police by February 2021. Not the same as money returned. |
