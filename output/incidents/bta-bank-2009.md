# BTA Bank fraud

`bta-bank-2009` · fraud · started 2009-02 · confidence medium

The chairman of a large Kazakh bank was found liable for moving its loans to companies he controlled.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $2.25B | $6.9B | $12.9B |
| Loss to society | $0 | $0 | $0 |
| Loss to those harmed, lives and injuries priced | $2.25B | $6.9B | $12.9B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Money the chairman took: victim_financial_loss | 2,251.0 | 6,902.9 | 12,905.5 | 0 | adopted |
| 2 | Lawyers and administration: legal_admin | not measured | not measured | not measured | 1 |  |

### 1. Money the chairman took

Low: frauds proved at trial in 2013. Central: English judgments, some with interest; very little of that had been collected by 2018. High: the more than $10 billion estimated in Kazakhstan less $1.4 billion the bank says it recovered.

| | Formula | Gives | Stored, USD of 2009 |
|---|---|---|---|
| low | `proved_at_trial` | 1,500,000,000 | 1,500,000,000 |
| central | `judgments` | 4,600,000,000 | 4,600,000,000 |
| high | `kazakh_estimate - recovered` | 8,600,000,000 | 8,600,000,000 |

To 2025 US dollars: multiply by 1.5006 (US consumer prices).

### 2. Lawyers and administration

The cost of courts, lawyers and liquidators was not looked up. The other large frauds have such a row, so this total is a little too low beside them.

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `proved_at_trial` | 1,500,000,000 | USD | [UK Supreme Court, JSC BTA Bank v Ablyazov, 21 October 2015](https://supremecourt.uk/uploads/uksc_2013_0203_judgment_50230de4c4.pdf) “three frauds perpetrated by the respondent which led to the misappropriation of sums exceeding US$1.5 billion” High Court judgment of 19 March 2013. |
| `judgments` | 4,600,000,000 | USD | [UK Supreme Court, press summary, 2018](https://supremecourt.uk/uploads/uksc_2017_0043_press_summary_493cf201eb.pdf) “Default judgments in the sum of US$4.6 billion have been obtained against him, but very little has been recovered” Some of the judgments include interest. |
| `kazakh_estimate` | 10,000,000,000 | USD | [The Diplomat, 2018](https://magazine.thediplomat.com/2018-04/read?page=-L8UZcxtqAXjttQuv1N3) “total amount embezzled by Mukhtar Ablyazov stand at in excess of $10 billion” Not proved in court. |
| `recovered` | 1,400,000,000 | USD | [The Diplomat, 2018](https://magazine.thediplomat.com/2018-04/read?page=-L8UZcxtqAXjttQuv1N3) “BTA Bank says, $1.4 billion has been recovered to date” Recovered, according to the bank. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Money the chairman took | English default judgments are used as the central amount. | They are court judgments for a stated sum, although the defendant did not appear and the facts were not contested. | Count only what was proved at trial. *Disputed:* A reviewer would say that some of the judgments include interest, which is not money taken. | −$4.65B |
| Money the chairman took | Nothing is taken off the central amount for recoveries. | The Supreme Court says that very little had been recovered by 2018. | Take off the $1.4 billion that the bank says it recovered. | −$2.1B |
| Money the chairman took | Nothing counts as a loss to society. | The money went to companies that the chairman controlled. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No direct deaths in the sources read. Suicides linked to the losses were not researched.

Serious injuries: 0 / 0 / 0 (low / central / high). Zero by type of event: a loss of money with no accident or violence. Illness from stress was not researched.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The defendant says the case is political. An earlier Supreme Court case records an allegation of $10 billion. Dated by when it was found or collapsed; the conduct began in 2005.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [UK Supreme Court](https://supremecourt.uk/uploads/uksc_2017_0043_press_summary_493cf201eb.pdf) | victim_financial_loss | USD 6,000,000,000 (2009) | The bank's allegation. |
| [UK Supreme Court (default judgments)](https://supremecourt.uk/uploads/uksc_2017_0043_press_summary_493cf201eb.pdf) | victim_financial_loss | USD 4,600,000,000 (2009) | Judgments won when the defendant did not appear, so the facts were not contested. |
| [The Diplomat](https://magazine.thediplomat.com/2018-04/read?page=-L8UZcxtqAXjttQuv1N3) | other | USD 10,000,000,000 (2009) | Total said to be embezzled, not proved in court. The bank said that $1.4 billion had been recovered. |
