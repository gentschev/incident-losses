# UK foot-and-mouth epidemic

`foot-and-mouth-uk-2001` · biological · started 2001-02 · confidence medium

Foot-and-mouth disease led to the slaughter of more than 6 million animals and the closure of much of the countryside to visitors.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $11B | $15.4B | $17.8B |
| Loss to society | $8.22B | $11.1B | $13.1B |
| Loss to those harmed, lives and injuries priced | $11B | $15.4B | $17.8B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Slaughtered animals: property_damage | 2,722.1 | 3,402.6 | 4,240.2 | 1 | adjusted |
| 2 | Slaughter, disposal, cleaning and administration: response_cleanup | 2,722.1 | 3,402.6 | 4,240.2 | 1 | adopted |
| 3 | Lost income of tourism firms and farms: output_loss | 5,548.9 | 8,637.5 | 9,318.0 | 0.5 | calculated |

### 1. Slaughtered animals

Value of the slaughtered animals: GBP 1.1bn of compensation plus GBP 0.2bn for animals killed for welfare reasons (National Audit Office). The audit office says that valuations were too high, so nothing is added. Low and high are the standard range for amounts that were paid. Income that farmers lost beyond this is in the third row.

| | Formula | Gives | Stored, GBP of 2001 |
|---|---|---|---|
| low | `(compensation_disease + compensation_welfare) * range_reported_low` | 1,040,000,000 | 1,040,000,000 |
| central | `compensation_disease + compensation_welfare` | 1,300,000,000 | 1,300,000,000 |
| high | `(compensation_disease + compensation_welfare) * range_reported_high` | 1,625,000,000 | 1,620,000,000 |

To 2025 US dollars: divide by 0.6947 GBP for a dollar, then multiply by 1.8182 (US consumer prices).

### 2. Slaughter, disposal, cleaning and administration

National Audit Office: nearly GBP 1.3bn for haulage, disposal, cleaning and administration. Low and high are the standard range for spending that was booked.

| | Formula | Gives | Stored, GBP of 2001 |
|---|---|---|---|
| low | `handling * range_reported_low` | 1,040,000,000 | 1,040,000,000 |
| central | `handling` | 1,300,000,000 | 1,300,000,000 |
| high | `handling * range_reported_high` | 1,625,000,000 | 1,620,000,000 |

To 2025 US dollars: divide by 0.6947 GBP for a dollar, then multiply by 1.8182 (US consumer prices).

### 3. Lost income of tourism firms and farms

Income lost by tourism firms and their suppliers, GBP 2.7bn to 3.2bn, and by farms, GBP 0.355bn that nobody paid for (Thompson and co-authors, Defra). The figure for tourism is about 60 percent of the GBP 4.5bn to 5.4bn of lost revenue given by the National Audit Office, so it is read as value added and no further 60 percent is applied. Low assumes that it is spending. Share 0.5: domestic visitors spent elsewhere, and national output fell by less than 0.2 percent, about GBP 2bn.

| | Formula | Gives | Stored, GBP of 2001 |
|---|---|---|---|
| low | `mean(tourism_loss_low, tourism_loss_high) * tourism_value_added + losses_not_paid` | 2,125,000,000 | 2,120,000,000 |
| central | `mean(tourism_loss_low, tourism_loss_high) + losses_not_paid` | 3,305,000,000 | 3,300,000,000 |
| high | `tourism_loss_high + losses_not_paid` | 3,555,000,000 | 3,560,000,000 |

To 2025 US dollars: divide by 0.6947 GBP for a dollar, then multiply by 1.8182 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `compensation_disease` | 1,100,000,000 | GBP | [National Audit Office, The 2001 Outbreak of Foot and Mouth Disease, 2002](https://www.nao.org.uk/reports/the-2001-outbreak-of-foot-and-mouth-disease/) “over £1.1 billion in compensation for animals that were slaughtered for disease control purposes and over £200 million for animals slaughtered for welfare reasons” |
| `compensation_welfare` | 200,000,000 | GBP | [National Audit Office, The 2001 Outbreak of Foot and Mouth Disease, 2002](https://www.nao.org.uk/reports/the-2001-outbreak-of-foot-and-mouth-disease/) “over £1.1 billion in compensation for animals that were slaughtered for disease control purposes and over £200 million for animals slaughtered for welfare reasons” |
| `losses_not_paid` | 355,000,000 | GBP | [Thompson and co-authors (Defra), 2002](https://doi.org/10.20506/rst.21.3.1353) “agricultural producers will have suffered losses, estimated at Pound Sterling355 million” Income that farmers lost and nobody paid for, about 20 percent of the income from farming in 2001. It is lost income and not dead stock. |
| `handling` | 1,300,000,000 | GBP | [National Audit Office, The 2001 Outbreak of Foot and Mouth Disease, 2002](https://www.nao.org.uk/report/the-2001-outbreak-of-foot-and-mouth-disease) “The total bill for measures to deal with the epidemic is expected to reach nearly £1.3 billion” £375M of it for haulage and disposal, £304M for cleaning. |
| `tourism_loss_low` | 2,700,000,000 | GBP | [Thompson and co-authors (Defra), 2002](https://doi.org/10.20506/rst.21.3.1353) “businesses directly affected by tourist expenditure are estimated to have lost a similar total amount (between Pound Sterling2.7 and Pound Sterling3.2 billion)” The basis reads it as value added. The abstract does not say so. |
| `tourism_loss_high` | 3,200,000,000 | GBP | [Thompson and co-authors (Defra), 2002](https://doi.org/10.20506/rst.21.3.1353) “businesses directly affected by tourist expenditure are estimated to have lost a similar total amount (between Pound Sterling2.7 and Pound Sterling3.2 billion)” The basis reads it as value added. The abstract does not say so. |
| `private_loss_audit` | 5,000,000,000 | GBP | [National Audit Office, The 2001 Outbreak of Foot and Mouth Disease, 2002](https://www.nao.org.uk/reports/the-2001-outbreak-of-foot-and-mouth-disease/) “the outbreak cost the public sector over £3 billion and the private sector more than £5 billion” Counts lost revenue of tourism in full. |

Standard values from `data/cost_model.toml`: `range_reported_high` = 1.25, `range_reported_low` = 0.8, `tourism_value_added` = 0.6.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Slaughtered animals | Compensation stands for the value of the animals. | The payments followed valuations. The National Audit Office says that these were too high, so nothing is added for undervaluation. | Add the farm losses that were not paid for here and take them out of the third row. | +$929M |
| Lost income of tourism firms and farms | The £2.7bn to £3.2bn is taken as value added, so no further 60 percent is applied. | It is about 60 percent of the £4.5bn to £5.4bn of lost revenue given by the National Audit Office. | Treat it as spending. | −$3.08B |
| Lost income of tourism firms and farms | Half is a loss to society. | Domestic visitors spent elsewhere, and national output fell by less than 0.2 percent, about £2bn. |  |  |
| Lost income of tourism firms and farms | The £8bn of the National Audit Office is not used. | It adds public cost to private losses before spending that moved elsewhere, and compensation overlaps with the losses of farmers. | Use its private loss of £5bn, which includes farms. | +$4.45B |

## Lives and injuries

Deaths: 0 / 0 / 0 (low / central / high). No human deaths from the disease.

Serious injuries: not known (low / central / high). None recorded.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The £8B headline adds public cost to private losses before spending that moved elsewhere. Our loss to those harmed counts tourism in full; the loss to society counts half of it.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [National Audit Office](https://www.nao.org.uk/reports/the-2001-outbreak-of-foot-and-mouth-disease/) | total_economic | GBP 8,000,000,000 (2001) | Public sector over £3B plus private sector over £5B. Adds gross tourism losses without netting spending moved elsewhere, and public compensation overlaps farmers' losses. |
| [Thompson and co-authors (Defra), OIE Scientific and Technical Review](https://doi.org/10.20506/rst.21.3.1353) | other | GBP 3,100,000,000 (2001) | Agriculture and food chain £3.1B, of which £355M not compensated. Tourism losses of £2.7-3.2B are stated separately and mostly displaced to other UK spending. Net GDP effect below 0.2%. |
| [National Audit Office, as cited by Agritourism Success](https://www.agritourismsuccess.com/post/foot-and-mouth-plan-farm-visitors-uk) | business_interruption | GBP 4,500,000,000 to 5,400,000,000 (2001) | Revenue lost by tourism and firms that depend on it. Revenue, not value added. The audit report itself could not be opened. |
