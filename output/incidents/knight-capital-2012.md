# Knight Capital trading software failure

`knight-capital-2012` · software_it · started 2012-08-01 · confidence high

A bad code deployment sent millions of erroneous orders in 45 minutes.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $627M | $651M | $713M |
| Loss to society | $9.82M | $9.82M | $66.6M |
| Loss to those harmed, lives and injuries priced | $627M | $651M | $713M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Trading loss: victim_financial_loss | 617.0 | 641.7 | 646.6 | 0 | adopted |
| 2 | Lawyers and advisers: legal_admin | 9.8 | 9.8 | 66.6 | 1 | adopted |

### 1. Trading loss

Trading loss on 1 August 2012 from Knight's annual report. Other traders gained it. High is the company's pre-tax loss with first costs. Low is its first estimate.

| | Formula | Gives | Stored, USD of 2012 |
|---|---|---|---|
| low | `first_estimate` | 440,000,000 | 440,000,000 |
| central | `trading_loss` | 457,600,000 | 457,600,000 |
| high | `pretax_loss` | 461,100,000 | 461,100,000 |

To 2025 US dollars: multiply by 1.4022 (US consumer prices).

### 2. Lawyers and advisers

$7.0 million of legal and professional fees caused by the event (annual report). High adds $40.5 million in fees for the emergency share sale. A $143 million write-down of goodwill is a change in value and is not counted.

| | Formula | Gives | Stored, USD of 2012 |
|---|---|---|---|
| low | `professional_fees` | 7,000,000 | 7,000,000 |
| central | `professional_fees` | 7,000,000 | 7,000,000 |
| high | `professional_fees + share_sale_fees` | 47,500,000 | 47,500,000 |

To 2025 US dollars: multiply by 1.4022 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `trading_loss` | 457,600,000 | USD | [Knight Capital annual report 2012](https://www.sec.gov/Archives/edgar/data/1060749/000119312513087636/d449921d10k.htm) “a trading loss of $457.6 million related to the August 1, 2012 technology issue” |
| `first_estimate` | 440,000,000 | USD | [Knight Capital statement of 2 August 2012](https://www.sec.gov/Archives/edgar/data/1060749/000119312512332176/d391111dex991.htm) “a realized pre-tax loss of approximately $440 million” |
| `pretax_loss` | 461,100,000 | USD | [Knight Capital annual report 2012](https://www.sec.gov/Archives/edgar/data/1060749/000119312513087636/d449921d10k.htm) “we incurred a pre-tax loss of $461.1 million which principally relates to trading losses” |
| `professional_fees` | 7,000,000 | USD | [Knight Capital annual report 2012](https://www.sec.gov/Archives/edgar/data/1060749/000119312513087636/d449921d10k.htm) “$7.0 million in related legal and professional fees” |
| `share_sale_fees` | 40,500,000 | USD | [Knight Capital annual report 2012](https://www.sec.gov/Archives/edgar/data/1060749/000119312513087636/d449921d10k.htm) “We incurred approximately $40.5 million in fees and costs related to the offering” Emergency share sale of 6 August 2012. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Trading loss | Nothing is a loss to society. | Other traders gained what Knight lost. |  |  |
| the whole record | The write-down of $143 million on goodwill is left out. | It is a change in value and not a cost. |  |  |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No deaths reported in sources opened.

Serious injuries: 0 / 0 / 0 (low / central / high). None reported in sources opened.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Loss to the company. Other traders gained the money, so only the fees are a loss to society.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [SEC](https://www.sec.gov/newsroom/press-releases/2013-222) | direct_damage | USD 460,000,000 (2012) | Firm trading loss; a $12M fine is separate |
| [Knight Capital annual report 2012, fees](https://www.sec.gov/Archives/edgar/data/1060749/000119312513087636/d449921d10k.htm) | response_cleanup | USD 7,000,000 (2012) | Separate from the $457.6 million trading loss |
