# India grid collapses

`india-blackout-2012` · power_infrastructure · started 2012-07-30 · confidence low

Overdrawn and overloaded grids collapsed twice, affecting about 620 million people.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $144M | $383M | $787M |
| Loss to society | $144M | $383M | $787M |
| Loss to those harmed, lives and injuries priced | $144M | $383M | $787M |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Lost business and rail freight: output_loss | 144.3 | 383.1 | 787.2 | 1 | calculated |

### 1. Lost business and rail freight

The Confederation of Indian Industry put the first outage, on 30 July, at $107.5 million (IBTimes). It hit 400 million people. The second, on 31 July, hit 620 million; central gives it the same loss per person, which makes about $274 million for both. That fits the Confederation's own phrase for the two, hundreds of millions of dollars. Low is one city (Rs 450 crore) plus cancelled freight trains (Rs 100 crore). High is our reading of its phrase 'thousands of crores' of rupees.

| | Formula | Gives | Stored, INR of 2012 |
|---|---|---|---|
| low | `kanpur_loss + rail_freight_loss` | 5,500,000,000 | 5,500,000,000 |
| central | `first_outage * (1 + people_second / people_first) * fx("INR", 2012)` | 14,648,481,587 | 14,600,000,000 |
| high | `high_inr` | 30,000,000,000 | 30,000,000,000 |

To 2025 US dollars: divide by 53.44 INR for a dollar, then multiply by 1.4022 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `kanpur_loss` | 4,500,000,000 | INR | [Indian Industries Association, in Singh and Aasma (2012)](https://doi.org/10.18090/samriddhi.v3i2.1615) “Leather industry hub Kanpur suffered losses of about Rs450 crore on account of the power crisis” |
| `rail_freight_loss` | 1,000,000,000 | INR | [Indian Railways officials, in Singh and Aasma (2012)](https://doi.org/10.18090/samriddhi.v3i2.1615) “resulted in a revenue loss of over Rs. 100 crore” |
| `high_inr` | 30,000,000,000 | INR | **Our judgement.** Our reading of the Confederation's phrase 'thousands of crores' of rupees. |
| `first_outage` | 107,500,000 | USD | [Confederation of Indian Industry, via IBTimes](https://www.ibtimes.com/india-blackout-shows-urgent-need-infrastructure-spending-boost-733984) “the blackout has already cost Indian companies $107.5 million” Published on 31 July 2012, so probably the first outage only. |
| `people_first` | 400,000,000 | people | [Wikipedia, 2012 India blackouts](https://en.wikipedia.org/wiki/2012_India_blackouts) “The 30 July 2012 blackout affected over 400 million people” |
| `people_second` | 620,000,000 | people | [Wikipedia, 2012 India blackouts](https://en.wikipedia.org/wiki/2012_India_blackouts) “affected more than 620 million people” |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Lost business and rail freight | The figure for the first outage is scaled to both by the number of people without power. | The $107.5 million was published on the day of the second outage, so it probably covers only the first. | Use the $107.5 million alone. | −$234M |

## Lives and injuries

Deaths: not known (low / central / high). not sourced

Serious injuries: not known (low / central / high). not sourced

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

Loss is badly understated.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Indian Industries Association, in Singh and Aasma (2012)](https://doi.org/10.18090/samriddhi.v3i2.1615) | business_interruption | INR 4,500,000,000 (2012) | One city only. |
| [Confederation of Indian Industry, via IBTimes](https://www.ibtimes.com/india-blackout-shows-urgent-need-infrastructure-spending-boost-733984) | business_interruption | USD 107,500,000 (2012) | Published on 31 July 2012, so probably the first outage only. |
| [Indian Railways officials, in Singh and Aasma (2012)](https://doi.org/10.18090/samriddhi.v3i2.1615) | business_interruption | INR 1,000,000,000 (2012) | Cancelled freight trains on 30 July only. |
