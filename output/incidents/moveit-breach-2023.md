# MOVEit file-transfer data theft

`moveit-breach-2023` · cyber · started 2023-05-27 · confidence medium

The Cl0p gang used an unknown flaw in a file-transfer product to copy data from 2,773 organisations holding records on about 96 million people. Nothing was encrypted.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $321M | $898M | $1.88B |
| Loss to society | $321M | $898M | $1.88B |
| Loss to those harmed, lives and injuries priced | $321M | $898M | $1.88B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Investigation and legal work by organisations: response_cleanup | 219.8 | 586.4 | 1,172.8 | 1 | assumed |
| 2 | Letters and credit monitoring: response_cleanup | 101.2 | 311.7 | 709.0 | 1 | calculated |

### 1. Investigation and legal work by organisations

2,773 organisations (Emsisoft) at an assumed $200,000 each for investigation and legal work; $75,000 in the low and $400,000 in the high case.

| | Formula | Gives | Stored, USD of 2023 |
|---|---|---|---|
| low | `orgs * org_low` | 207,975,000 | 208,000,000 |
| central | `orgs * org_central` | 554,600,000 | 555,000,000 |
| high | `orgs * org_high` | 1,109,200,000 | 1,110,000,000 |

To 2025 US dollars: multiply by 1.0566 (US consumer prices).

### 2. Letters and credit monitoring

Letters, call centres and credit monitoring for 95.8 million people. Maximus, one of the largest victims, booked $29.3 million for 8 to 11 million people, or about $3.10 each, investigation included. Low and high assume $1 and $7. Fewer than one in seven people offered free monitoring after the breach at the US personnel office used it.

| | Formula | Gives | Stored, USD of 2023 |
|---|---|---|---|
| low | `people * letter_low` | 95,788,491 | 95,800,000 |
| central | `people * maximus_cost / maximus_people` | 295,431,872 | 295,000,000 |
| high | `people * letter_high` | 670,519,437 | 671,000,000 |

To 2025 US dollars: multiply by 1.0566 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `orgs` | 2,773 | organisations | [Emsisoft](https://www.emsisoft.com/en/blog/44123/unpacking-the-moveit-breach-statistics-and-analysis/) “Organizations: 2,773; Individuals: 95,788,491” Count as of June 2024. |
| `org_central` | 200,000 | USD | **Our judgement.** Allowance. Investigation and lawyers at one organisation: some weeks of outside specialists. Most had one server copied and nothing down. |
| `org_high` | 400,000 | USD | **Our judgement.** Allowance. Twice the central case, for more lawsuits. |
| `org_low` | 75,000 | USD | **Our judgement.** Allowance. About a third of the central case. Many were customers of a hacked supplier and only had to write letters. |
| `people` | 95,788,491 | people | [Emsisoft](https://www.emsisoft.com/en/blog/44123/unpacking-the-moveit-breach-statistics-and-analysis/) “Organizations: 2,773; Individuals: 95,788,491” |
| `maximus_cost` | 29,300,000 | USD | [Maximus 10-K, fiscal 2023](https://www.sec.gov/Archives/edgar/data/1032220/000103222023000096/mms-20230930.htm) “we recorded $29.3 million as the estimated costs for the investigation and remediation of a cybersecurity incident” One of the largest victims. |
| `maximus_people` | 9,500,000 | people | [Maximus 8-K of July 2023, via Washington Technology](https://www.washingtontechnology.com/companies/2023/07/maximus-hit-moveit-ranswomware-breach/388901) “between 8 million and 11 million individuals could have had their personal information exposed” Middle of the range. |
| `letter_low` | 1 | USD a person | **Our judgement.** Allowance. Little more than printing and postage. |
| `letter_high` | 7 | USD a person | **Our judgement.** Allowance. As if about twice as many people used the free monitoring as in the central case. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Investigation and legal work by organisations | An assumed cost per organisation is used, not a cost per record. | The per-record average comes from small breaches and does not scale. | *Disputed:* A reviewer would note that our count of organisations and people comes from the same source as the published estimate we compare with. | not worked out |
| Letters and credit monitoring | The cost at one large victim is applied to all people. | Maximus is the only large victim that published a cost and a number of people. Investigation is inside its figure, so a small part may be counted twice. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in the sources read.

Serious injuries: 0 / 0 / 0 (low / central / high). No serious injuries reported in the sources read.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The per-record method overstates the cost about 15 to 20 times against our figure and the insurers' view.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Emsisoft](https://www.emsisoft.com/en/blog/44123/unpacking-the-moveit-breach-statistics-and-analysis/) | total_economic | USD 15,805,101,015 (2023) | Multiplies 95.8 million people by IBM's $165 average cost per record. That average comes from small breaches and does not scale. Emsisoft itself says the cost cannot be calculated accurately. |
| [Johansmeyer 2026, interviews with insurers](https://strategiccompetition.org/index.php/josc/article/download/22/3/93) | insured | USD 700,000,000 (2023) | Informal interviews. All those asked thought the total economic loss was under $1 billion. |
| [TechCrunch, August 2023](https://techcrunch.com/2023/08/25/moveit-mass-hack-by-the-numbers/) | total_economic | USD 9,923,771,385 (2023) | The same per-record method with an earlier count. Also offers $65 billion by scaling up to organisations not yet confirmed. |
