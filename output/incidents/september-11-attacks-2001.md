# September 11 attacks

`september-11-attacks-2001` · terrorism_cbrn · started 2001-09-11 · confidence medium

Hijackers flew airliners into the World Trade Center and the Pentagon; a fourth aircraft crashed in Pennsylvania.

*Written by `scripts/workings.py` from the tables in `data/`. Do not edit. The cost rules are in [method.md](../../docs/method.md).*

## Result

| 2025 US dollars | Low | Central | High |
|---|---|---|---|
| Loss to those harmed | $91.3B | $165B | $238B |
| Loss to society | $91.3B | $165B | $238B |
| Loss to those harmed, lives and injuries priced | $97.5B | $180B | $280B |

## Components

Millions of 2025 US dollars. The rows are added.

| | Component | Low | Central | High | Share lost to society | Origin |
|---|---|---|---|---|---|---|
| 1 | Buildings, contents, infrastructure, aircraft: property_damage | 28,182.1 | 32,545.8 | 38,364.0 | 1 | calculated |
| 2 | Clearing and restoring the site: response_cleanup | 2,727.3 | 3,636.4 | 5,454.6 | 1 | adjusted |
| 3 | Health care of responders and residents: health_care | 4,487.3 | 8,846.5 | 20,000.7 | 1 | calculated |
| 4 | Lost national output: output_loss | 55,895.1 | 119,775.2 | 174,073.3 | 1 | adjusted |

### 1. Buildings, contents, infrastructure, aircraft

New York Fed (Bram, Orr and Rapaport 2002) lists the World Trade Center at $6.7B to rebuild, damaged buildings $4.5B, contents $5.2B and infrastructure $3.7B. Central uses the towers' book value of $3.5B in place of $6.7B, because property counts at its value before the loss: $16.9B, plus $0.5B for rebuilding the Pentagon (Project Management Institute 2003) and $0.5B of insured loss on the four aircraft (Insurance Information Institute). The other items are repair or replacement cost; no source gives their age. Low is the Bureau of Economic Analysis figure of $15.5B for assets destroyed at both sites. High is full rebuilding cost.

| | Formula | Gives | Stored, USD of 2001 |
|---|---|---|---|
| low | `assets_bea` | 15,500,000,000 | 15,500,000,000 |
| central | `towers_book + other_property` | 17,901,000,000 | 17,900,000,000 |
| high | `towers_rebuild + other_property` | 21,101,000,000 | 21,100,000,000 |

To 2025 US dollars: multiply by 1.8182 (US consumer prices).

### 2. Clearing and restoring the site

Site clean-up and restoration $1.5B (New York Fed 2002). Central adds $0.5B for victim services and overtime outside that figure, which is our assumption. High doubles the clean-up figure.

| | Formula | Gives | Stored, USD of 2001 |
|---|---|---|---|
| low | `cleanup` | 1,500,000,000 | 1,500,000,000 |
| central | `cleanup + victim_services` | 2,000,000,000 | 2,000,000,000 |
| high | `2 * cleanup` | 3,000,000,000 | 3,000,000,000 |

To 2025 US dollars: multiply by 1.8182 (US consumer prices).

### 3. Health care of responders and residents

Federal World Trade Center Health Program obligations of $5.82B for fiscal years 2011 to 2024 (Congressional Research Service memo 2024), plus New York City's one ninth share, $0.65B, plus about $0.475B of federal funding up to 2010. Low takes half, because some members would have had the same illnesses anyway (our assumption). High adds ten more years at the 2024 rate of $0.87B a year.

| | Formula | Gives | Stored, USD of 2018 |
|---|---|---|---|
| low | `health_to_2024 * caused_low` | 3,472,333,333 | 3,500,000,000 |
| central | `health_to_2024` | 6,944,666,667 | 6,900,000,000 |
| high | `health_to_2024 + 10 * health_2024 * (1 + city_share)` | 15,635,777,778 | 15,600,000,000 |

To 2025 US dollars: multiply by 1.2821 (US consumer prices).

### 4. Lost national output

Rose and Blomberg (2010), a synthesis of eight studies of lost national output over about two years: most results lie between $50B and $100B, lowest $35B, highest $109B. It already contains the interruption of World Trade Center tenants (about $12B), airlines, tourism and the flight grounding, and it is net of spending that moved to other goods or places. So nothing is added for those and nothing more is taken off. It leaves out property.

| | Formula | Gives | Stored, USD of 2006 |
|---|---|---|---|
| low | `output_low` | 35,000,000,000 | 35,000,000,000 |
| central | `mean(output_mid_low, output_mid_high)` | 75,000,000,000 | 75,000,000,000 |
| high | `output_high` | 109,000,000,000 | 109,000,000,000 |

To 2025 US dollars: multiply by 1.5970 (US consumer prices).

## Inputs

| Name | Value | Unit | Where it comes from |
|---|---|---|---|
| `assets_bea` | 15,500,000,000 | USD | [US Bureau of Economic Analysis, quoted by the New York Fed](https://www.newyorkfed.org/medialibrary/media/research/epr/02v08n2/0211rapapdf.pdf) “Pentagon at $15.5 billion” Structures and equipment at both sites, at depreciated value. |
| `towers_book` | 3,500,000,000 | USD | [Bram, Orr and Rapaport, Federal Reserve Bank of New York, 2002](https://www.newyorkfed.org/medialibrary/media/research/epr/02v08n2/0211rapapdf.pdf) “Book value of towers at $3.5 billion” |
| `towers_rebuild` | 6,700,000,000 | USD | [Bram, Orr and Rapaport, Federal Reserve Bank of New York, 2002](https://www.newyorkfed.org/medialibrary/media/research/epr/02v08n2/0211rapapdf.pdf) “$6.7 billion to rebuild” World Trade Center complex. |
| `damaged_buildings` | 4,500,000,000 | USD | [Bram, Orr and Rapaport, Federal Reserve Bank of New York, 2002](https://www.newyorkfed.org/medialibrary/media/research/epr/02v08n2/0211rapapdf.pdf) “$4.5 billion is the estimated cost of repairing the damaged” |
| `contents` | 5,200,000,000 | USD | [Bram, Orr and Rapaport, Federal Reserve Bank of New York, 2002](https://www.newyorkfed.org/medialibrary/media/research/epr/02v08n2/0211rapapdf.pdf) “estimated to be $5.2 billion” |
| `infrastructure` | 3,700,000,000 | USD | [Bram, Orr and Rapaport, Federal Reserve Bank of New York, 2002](https://www.newyorkfed.org/medialibrary/media/research/epr/02v08n2/0211rapapdf.pdf) “infrastructure is $3.7 billion” |
| `pentagon` | 501,000,000 | USD | [Project Management Institute 2003, on the rebuilding of the Pentagon](https://www.wcu.edu/pmi/2003/TC12.pdf) “The original budget estimated at $700 million was reduced to $501 million” The first budget was $700M. |
| `aircraft` | 500,000,000 | USD | [Insurance Information Institute](https://www.iii.org/sites/default/files/TerrorismInsurance.pdf) “Aviation Hull $0.5 (1.5%)” Insured loss on the four aircraft. |
| `other_property` | 14,401,000,000 | USD | `damaged_buildings + contents + infrastructure + pentagon + aircraft`  |
| `cleanup` | 1,500,000,000 | USD | [Bram, Orr and Rapaport, Federal Reserve Bank of New York, 2002](https://www.newyorkfed.org/medialibrary/media/research/epr/02v08n2/0211rapapdf.pdf) “Cleanup and site restoration $1.5 billion” |
| `victim_services` | 500,000,000 | USD | **Our judgement.** Victim services and overtime outside the clean-up figure. No source for the amount. |
| `health_2011` | 93,000,000 | USD | [Congressional Research Service memo, January 2024](https://www.911healthwatch.org/files/2024-0112-CRS-memo-The-World-Trade-Center-Health-Program.pdf) “93.0 187.6 230.7 235.7 260.7 302.0 350.8” Federal obligations of the fiscal year. The years to 2024 add up to $5.82B. |
| `health_2012` | 187,600,000 | USD | [Congressional Research Service memo, January 2024](https://www.911healthwatch.org/files/2024-0112-CRS-memo-The-World-Trade-Center-Health-Program.pdf) Federal obligations of the fiscal year. |
| `health_2013` | 230,700,000 | USD | [Congressional Research Service memo, January 2024](https://www.911healthwatch.org/files/2024-0112-CRS-memo-The-World-Trade-Center-Health-Program.pdf) Federal obligations of the fiscal year. |
| `health_2014` | 235,700,000 | USD | [Congressional Research Service memo, January 2024](https://www.911healthwatch.org/files/2024-0112-CRS-memo-The-World-Trade-Center-Health-Program.pdf) Federal obligations of the fiscal year. |
| `health_2015` | 260,700,000 | USD | [Congressional Research Service memo, January 2024](https://www.911healthwatch.org/files/2024-0112-CRS-memo-The-World-Trade-Center-Health-Program.pdf) Federal obligations of the fiscal year. |
| `health_2016` | 302,000,000 | USD | [Congressional Research Service memo, January 2024](https://www.911healthwatch.org/files/2024-0112-CRS-memo-The-World-Trade-Center-Health-Program.pdf) Federal obligations of the fiscal year. |
| `health_2017` | 350,800,000 | USD | [Congressional Research Service memo, January 2024](https://www.911healthwatch.org/files/2024-0112-CRS-memo-The-World-Trade-Center-Health-Program.pdf) Federal obligations of the fiscal year. |
| `health_2018` | 470,100,000 | USD | [Congressional Research Service memo, January 2024](https://www.911healthwatch.org/files/2024-0112-CRS-memo-The-World-Trade-Center-Health-Program.pdf) Federal obligations of the fiscal year. |
| `health_2019` | 516,600,000 | USD | [Congressional Research Service memo, January 2024](https://www.911healthwatch.org/files/2024-0112-CRS-memo-The-World-Trade-Center-Health-Program.pdf) Federal obligations of the fiscal year. |
| `health_2020` | 491,400,000 | USD | [Congressional Research Service memo, January 2024](https://www.911healthwatch.org/files/2024-0112-CRS-memo-The-World-Trade-Center-Health-Program.pdf) Federal obligations of the fiscal year. |
| `health_2021` | 550,500,000 | USD | [Congressional Research Service memo, January 2024](https://www.911healthwatch.org/files/2024-0112-CRS-memo-The-World-Trade-Center-Health-Program.pdf) Federal obligations of the fiscal year. |
| `health_2022` | 641,500,000 | USD | [Congressional Research Service memo, January 2024](https://www.911healthwatch.org/files/2024-0112-CRS-memo-The-World-Trade-Center-Health-Program.pdf) Federal obligations of the fiscal year. |
| `health_2023` | 709,900,000 | USD | [Congressional Research Service memo, January 2024](https://www.911healthwatch.org/files/2024-0112-CRS-memo-The-World-Trade-Center-Health-Program.pdf) Federal obligations of the fiscal year. |
| `health_2024` | 782,200,000 | USD | [Congressional Research Service memo, January 2024](https://www.911healthwatch.org/files/2024-0112-CRS-memo-The-World-Trade-Center-Health-Program.pdf) “470.1 516.6 491.4 550.5 641.5 709.9 782.2” Budget request for the fiscal year. |
| `health_before` | 475,000,000 | USD | [Congressional Research Service memo, January 2024](https://www.911healthwatch.org/files/2024-0112-CRS-memo-The-World-Trade-Center-Health-Program.pdf) “approximately $475 million in federal funds was made available for screening” Fiscal years 2001 to 2010. |
| `city_share` | 0.111111 | share on top | `0.1 / 0.9` New York City pays 10 percent of the programme, one ninth on top of the federal part. |
| `health_to_2024` | 6,944,666,667 | USD | `(health_2011 + health_2012 + health_2013 + health_2014 + health_2015 + health_2016 + health_2017 + health_2018 + health_2019 + health_2020 + health_2021 + health_2022 + health_2023 + health_2024) * (1 + city_share) + health_before`  |
| `caused_low` | 0.5 | share | **Our judgement.** Some members would have had the same illnesses anyway. No source for a half. |
| `output_low` | 35,000,000,000 | USD | [Rose and Blomberg 2010](https://create.usc.edu/wp-content/uploads/2026/09/Rose-and-Blomberg_PEPS-9-11_2010.pdf) “The low estimate is approximately $35 billion dollars and the high estimate is approximately $109 billion.” 2006 prices. |
| `output_mid_low` | 50,000,000,000 | USD | [Rose and Blomberg 2010](https://create.usc.edu/wp-content/uploads/2026/09/Rose-and-Blomberg_PEPS-9-11_2010.pdf) “with the median being approximately $50 to $100 billion at the national level” |
| `output_mid_high` | 100,000,000,000 | USD | [Rose and Blomberg 2010](https://create.usc.edu/wp-content/uploads/2026/09/Rose-and-Blomberg_PEPS-9-11_2010.pdf) “with the median being approximately $50 to $100 billion at the national level” |
| `output_high` | 109,000,000,000 | USD | [Rose and Blomberg 2010](https://create.usc.edu/wp-content/uploads/2026/09/Rose-and-Blomberg_PEPS-9-11_2010.pdf) “The low estimate is approximately $35 billion dollars and the high estimate is approximately $109 billion.” |
| `tenants` | 12,000,000,000 | USD | [Rose and Blomberg 2010](https://create.usc.edu/wp-content/uploads/2026/09/Rose-and-Blomberg_PEPS-9-11_2010.pdf) “the direct BI losses were only $12 billion” Interruption of the firms in the World Trade Center area. |

## Judgement calls

| About | What we decided | Why | What else would be reasonable | Effect on the central loss |
|---|---|---|---|---|
| Lost national output | The wide estimate of lost output is the central case. It is about 73 percent of the total. | It is a synthesis of eight studies and is net of spending that moved to other goods and places. | Count only the interruption of the tenants. The total would be about $64B in 2025 prices. *Disputed:* A reviewer would show the direct case beside the main result, because over 80 percent of the wide estimate is fear of flying and travelling. | −$101B |
| Buildings, contents, infrastructure, aircraft | The towers count at book value and not at the cost of rebuilding. | Property counts at its value before the loss. | Use the cost of rebuilding. | +$5.82B |
| Buildings, contents, infrastructure, aircraft | The other items stay at the cost of repair or replacement. | No source gives their age. | Use the figure of the Bureau of Economic Analysis for all assets. | −$4.37B |
| Health care of responders and residents | Spending of the health programme to 2024 counts in full. | The programme treats illnesses from the site. The low case takes half, because some would have come anyway. | Add ten more years. | +$11.1B |
| the whole record | Extra security spending, about $690B in ten years, and the wars are left out. | They are reactions to the attack. |  |  |
| the whole record | The lost earnings of the dead are left out, and settlements with rescue workers are not costed. | Deaths are counted apart. |  |  |

This record is also in `data/scope_tests.csv`: September 11 without the wider loss of output. Keeps only the interruption of World Trade Center tenants

## Lives and injuries

Deaths: 2977 / 2977 / 2982 (low / central / high). 2,977 (9/11 Memorial Museum, via USA Today); 2,982 in the Swiss Re table. Later deaths from dust disease are not included: nearly 7,000 members of the federal health programme had died by 2022, from all causes.

Serious injuries: not known (low / central / high). Not compiled; about 10,000 ground zero workers settled health claims in 2010.

Priced at 33.6 healthy life-years for a death, $150,000 for each, and $400,000 for a serious injury (central values).

## Notes

The total stands on Rose and Blomberg's estimate of lost national output, about 73 percent of it. More than 80 percent of that estimate is fear of flying and travelling, not physical disruption. With direct costs only (property, clean-up, health care and the interruption of World Trade Center tenants) the total would be about $64B in 2025 prices. Extra security spending ($690B over ten years) and the wars are reactions to the attack and are left out. The lost earnings of the dead ($7.8B or $8.7B) are left out because deaths are counted separately. Settlements for injured rescue workers are not costed here.

## Published figures

As published, whether or not we use them.

| Source | What | Amount | What it covers |
|---|---|---|---|
| [New York Fed, Bram, Orr and Rapaport](https://www.newyorkfed.org/medialibrary/media/research/epr/02v08n2/0211rapapdf.pdf) | other | USD 34,500,000,000 (2002) | New York City to June 2002: physical loss and clean-up $21.6B, lost earnings of survivors $3.6-6.4B, and lost lifetime earnings of 2,780 dead workers $7.8B (about $2.8M each, earnings not value of life). Non-mortality part $25.2-28.0B. |
| [New York City Comptroller](https://comptroller.nyc.gov/wp-content/uploads/documents/impact-9-11-year-later.pdf) | total_economic | USD 88,800,000,000 (2002) | City only, to 2004: physical $21.8B, human capital $8.7B (about $3.3M each for 2,672 workers), lost city output $52.3-64.3B. The output part assigns to the attack a slump that also came from the dot-com and stock market fall, and jobs that moved to the suburbs were not lost to the country. |
| [Rose and Blomberg, CREATE (synthesis of eight studies)](https://create.usc.edu/wp-content/uploads/2026/09/Rose-and-Blomberg_PEPS-9-11_2010.pdf) | gdp_output | USD 75,000,000,000 (2006) | National output loss, mostly $50-100B, 0.5-1% of GDP. Direct business interruption only $12B because 95% of firms relocated; over 80% of the total is fear of flying and travelling in the following two years. Property is not included. |
| [Insurance Information Institute](https://www.iii.org/sites/default/files/paper_Terrorism_042011.pdf) | insured | USD 32,500,000,000 (2001) | Property $9.6B, business interruption $11.0B, liability $7.5B, aircraft $0.5B, workers' compensation $1.8B, life $1.0B, event cancellation $1.0B. Liability includes later settlements. Overlaps the figures above. |
| [Mueller and Stewart, extra US homeland security spending 2001-11](https://www.hsaj.org/articles/43) | policy_induced | USD 690,000,000,000 (2010) | Extra direct spending over ten years: federal $360B, intelligence $110B, state and local $110B, private $110B. A further $417B of delay, premium and welfare costs is claimed. Reaction to the attack, not loss from it. Excludes the wars. |
| [Costs of War project, Brown University](https://costsofwar.watson.brown.edu/sites/default/files/papers/Costs-of-War_US-Budgetary-Costs-of-Post-9-11-Wars.pdf) | policy_induced | USD 8,000,000,000,000 (2021) | US budget cost of the wars to 2022 plus $2.2T of veterans' care to 2050, $1.1T of interest and $1.1T of homeland security. Includes Iraq, which was not responsible for the attack. Policy choice, not loss. |
| [US Bureau of Economic Analysis, quoted by the New York Fed (Bram, Orr and Rapaport)](https://www.newyorkfed.org/medialibrary/media/research/epr/02v08n2/0211rapapdf.pdf) | direct_damage | USD 15,500,000,000 (2001) | Structures and equipment destroyed at the World Trade Center and the Pentagon. Low case for property. |
| [Congressional Research Service memo, World Trade Center Health Program](https://www.911healthwatch.org/files/2024-0112-CRS-memo-The-World-Trade-Center-Health-Program.pdf) | health | USD 782,200,000 (2024) | Federal obligations for fiscal year 2024 alone, the last entry of a yearly table that sums to $5.82B from 2011. New York City pays one ninth on top. |
