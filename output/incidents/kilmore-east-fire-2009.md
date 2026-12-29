# Kilmore East fire (Black Saturday, power-line caused)

`kilmore-east-fire-2009` · power_infrastructure · started 2009-02-07 · confidence low

A 43-year-old power line broke because of a badly seated fitting that an inspection had missed. The fire killed 119 people.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $1.39B | $2.13B | $3.17B |
| Loss to society | $1.39B | $2.13B | $3.17B |
| Loss to those harmed, lives and injuries priced | $1.65B | $2.77B | $5.05B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Houses, contents and infrastructure: property_damage | 842.7 | 1,041.6 | 1,404.4 | 1 | calculated |
| 2 | Timber: property_damage | 128.7 | 214.2 | 462.3 | 1 | calculated |
| 3 | Firefighting, inquiry and recovery: response_cleanup | 416.7 | 859.1 | 1,240.6 | 1 | calculated |
| 4 | Lawyers: legal_admin | 6.1 | 18.1 | 60.7 | 1 | calculated |

### 1. Houses, contents and infrastructure

Insured losses of all fires that day were A$1,200M, and damage to infrastructure A$102M (Royal Commission 2010). Central raises insured losses for the 13 percent uninsured and takes 60 percent, as this fire destroyed 1,242 of about 2,050 houses. Low leaves out the uninsured. High is close to the whole insured sum. Check: a power company put its A$378.6M payment at 22 to 35 percent of total losses.

| | Formula | Gives | Stored, AUD of 2009 |
|---|---|---|---|
| low | `insured_all * share_houses` | 720,000,000 | 720,000,000 |
| central | `(insured_all / (1 - uninsured) + infrastructure_all) * share_houses` | 888,786,207 | 890,000,000 |
| high | `insured_all` | 1,200,000,000 | 1,200,000,000 |

To 2025 US dollars: divide by 1.282 AUD for a dollar, then multiply by 1.5006 (US consumer prices).

### 2. Timber

Timber burned in all fires that day was worth A$658M at the mill (Royal Commission 2010). The part of this fire is not given. Central divides it by burned area, 125,383 of about 450,000 hectares or 28 percent, because timber is lost by area and not by houses. High takes this fire's share of the houses, 60 percent. Low is the standard range for our own calculation.

| | Formula | Gives | Stored, AUD of 2009 |
|---|---|---|---|
| low | `timber_all * area_fire / area_all * range_estimate_low` | 110,002,685 | 110,000,000 |
| central | `timber_all * area_fire / area_all` | 183,337,809 | 183,000,000 |
| high | `timber_all * share_houses` | 394,800,000 | 395,000,000 |

To 2025 US dollars: divide by 1.282 AUD for a dollar, then multiply by 1.5006 (US consumer prices).

### 3. Firefighting, inquiry and recovery

60 percent of A$593M to fight all the fires and of A$90M for the Royal Commission, plus half of 60 percent of the reconstruction authority's A$1,081M (Royal Commission 2010). The other half paid for rebuilding already counted as property. Low is firefighting only. High counts all of the authority's money.

| | Formula | Gives | Stored, AUD of 2009 |
|---|---|---|---|
| low | `firefighting_all * share_houses` | 355,800,000 | 356,000,000 |
| central | `(firefighting_all + commission + authority * authority_real) * share_houses` | 734,100,000 | 734,000,000 |
| high | `(firefighting_all + commission + authority) * share_houses` | 1,058,400,000 | 1,060,000,000 |

To 2025 US dollars: divide by 1.282 AUD for a dollar, then multiply by 1.5006 (US consumer prices).

### 4. Lawyers

3 percent (1 to 10) of the A$494.7M settlement of the class action.

| | Formula | Gives | Stored, AUD of 2014 |
|---|---|---|---|
| low | `legal_other_low * class_settlement` | 4,947,000 | 4,950,000 |
| central | `legal_other_central * class_settlement` | 14,841,000 | 14,800,000 |
| high | `legal_other_high * class_settlement` | 49,470,000 | 49,500,000 |

To 2025 US dollars: divide by 1.109 AUD for a dollar, then multiply by 1.3599 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `insured_all` | 1,200,000,000 | AUD | [Victorian Bushfires Royal Commission 2010, appendix A](http://royalcommission.vic.gov.au/Finaldocuments/volume-1/HR/VBRC_Vol1_AppendixA_HR.pdf) “claims of approximately $1.2 billion” All fires of the day. |
| `uninsured` | 0.13 | share of destroyed homes | [Victorian Bushfires Royal Commission 2010, appendix A](http://royalcommission.vic.gov.au/Finaldocuments/volume-1/HR/VBRC_Vol1_AppendixA_HR.pdf) “About 13 per cent of destroyed residential properties might have been without insurance cover” |
| `infrastructure_all` | 102,000,000 | AUD | [Victorian Bushfires Royal Commission 2010, appendix A](http://royalcommission.vic.gov.au/Finaldocuments/volume-1/HR/VBRC_Vol1_AppendixA_HR.pdf) Our sum: A$77M of infrastructure and A$25M of telephone and water companies. All fires of the day. |
| `share_houses` | 0.6 | share of all fires of the day | **Our judgement.** This fire destroyed 1,242 of about 2,050 houses, 61 percent, taken as 60. |
| `timber_all` | 658,000,000 | AUD | [Victorian Bushfires Royal Commission 2010, appendix A](http://royalcommission.vic.gov.au/Finaldocuments/volume-1/HR/VBRC_Vol1_AppendixA_HR.pdf) Value at the mill, all fires of the day. |
| `firefighting_all` | 593,000,000 | AUD | [Victorian Bushfires Royal Commission 2010, appendix A](http://royalcommission.vic.gov.au/Finaldocuments/volume-1/HR/VBRC_Vol1_AppendixA_HR.pdf) “$593 million towards the fire suppression effort” All fires of the day. |
| `commission` | 90,000,000 | AUD | [Victorian Bushfires Royal Commission 2010, appendix A](http://royalcommission.vic.gov.au/Finaldocuments/volume-1/HR/VBRC_Vol1_AppendixA_HR.pdf) Cost of the Royal Commission. |
| `authority` | 1,081,000,000 | AUD | [Victorian Bushfires Royal Commission 2010, appendix A](http://royalcommission.vic.gov.au/Finaldocuments/volume-1/HR/VBRC_Vol1_AppendixA_HR.pdf) Victorian Bushfire Reconstruction and Recovery Authority. |
| `authority_real` | 0.5 | share | **Our judgement.** The other half paid for rebuilding that is already counted as property. |
| `class_settlement` | 494,700,000 | AUD | [Environmental Justice Atlas, on the class action settlement of 2014](https://ejatlas.org/print/kilmore-east-kinglake-bushfire-black-saturday-class-action) “approximately A$494.7mn” |
| `deaths_fire` | 119 | deaths | [Country Fire Authority, Black Saturday](https://www.cfa.vic.gov.au/about-us/who-we-are/history-and-major-fires/black-saturday) “People: 119 Area (ha): 125,383 Houses: 1,242” |
| `deaths_all` | 173 | deaths | [Victorian Bushfires Royal Commission 2010, appendix A](http://royalcommission.vic.gov.au/Finaldocuments/volume-1/HR/VBRC_Vol1_AppendixA_HR.pdf) All fires of the day. |
| `area_fire` | 125,383 | hectares | [Country Fire Authority, Black Saturday](https://www.cfa.vic.gov.au/about-us/who-we-are/history-and-major-fires/black-saturday) “People: 119 Area (ha): 125,383 Houses: 1,242” |
| `area_all` | 450,000 | hectares | [Country Fire Authority, Black Saturday](https://www.cfa.vic.gov.au/about-us/who-we-are/history-and-major-fires/black-saturday) “More than 450,000 hectares had burned” All fires of the day. |

Standard values from `data/cost_model.toml`: `legal_other_central` = 0.03, `legal_other_high` = 0.1, `legal_other_low` = 0.01, `range_estimate_low` = 0.6.

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Houses, contents and infrastructure | The losses of all fires of the day are divided by houses destroyed. | The Royal Commission gives costs only for all fires together. | Divide by deaths, 119 of 173. | +$151M |
| Firefighting, inquiry and recovery | Half of the money of the reconstruction authority is taken off. | It paid for rebuilding that is already counted as property. | Take off nothing. | +$380M |
| the whole record | Losses of farms are not included. | The Royal Commission does not give them. |  |  |
| Houses, contents and infrastructure | Insured loss is the claims reported by insurers, as for the other five fires in this data set. It is raised for uninsured homes by the 13 percent of the Royal Commission. | The Commission gives a share for this country. The ratio of 1.32 used for the American fires is from California. | Use the ratio of the American fires, 1.32. | +$70.7M |
| Timber | Timber is divided by burned area and not by houses. | Trees are lost by area. The Royal Commission does not give the timber of each fire. | Divide by houses, as for the other rows. | +$248M |

## Lives and injuries

Deaths: 119 / 119 / 119 (low / central / high). 2009 Victorian Bushfires Royal Commission

Serious injuries: 73 / 89 / 130 (low / central / high). More than 130 people were admitted to hospital after all the fires that day. Central takes the share of this fire in the deaths, 119 of 173, low its share in all casualties, 232 of 414. High is all admissions.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The automatic recloser re-energised the broken line; it had been left in service to improve supply for 20 customers. The Royal Commission gives costs only for all fires of the day. Most of our shares follow the houses destroyed, 60 percent. Losses of farms are not in its total.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [Victorian Bushfires Royal Commission, via Wikipedia](https://en.wikipedia.org/wiki/2009_Black_Saturday_bushfires) | total_economic | AUD 4,400,000,000 (2009) | ALL Black Saturday fires, not only this one. Includes $645M for 173 deaths ($3.7M each); leaves out injuries and farm losses |
| [2009 Victorian Bushfires Royal Commission, appendix A](http://royalcommission.vic.gov.au/Finaldocuments/volume-1/HR/VBRC_Vol1_AppendixA_HR.pdf) | other | AUD 4,369,000,000 (2009) | All fires of the day, by item; includes A$645M for deaths. |
