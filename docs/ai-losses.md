# Money lost in AI incidents

`data/ai/` records how much money was lost in AI incidents, keyed to the [AI Incident Database](https://incidentdatabase.ai) (AIID). AIID describes what happened
and has no loss amounts. We read the reports behind all 1,899 incidents in its 21 December 2026 snapshot, then searched for large losses it does not list.

Computed results: [output/ai_analysis.md](../output/ai_analysis.md). All amounts here are in 2025 US dollars, with no price on lives.

## What it shows

**Most AI incidents have no loss amount.** 175 of the 1,899 (9%) have one. In another 244 somebody lost money or property and no source says how much.

**Known losses are small, and a few are large.** The table has 140 single losses where a court, the police, the company or a technical analysis says that AI was involved.
The median is about $90,000. 22 reach $10M, 7 reach $100M and 2 reach $1B.

**Neither of the two largest was mainly caused by AI.**

- **Dutch childcare benefits, $8.9B.** A self-learning model chose which applications to check. Harsh rules and the staff who applied them did most of the harm.
- **Binance, October 2026, $3.3B after recoveries.** Attackers who were already inside used an internal AI tool to reach more computers. The amount is firm. The AI tool's share is not known.

**The largest losses from an AI system's own error are $120M to $490M.** They are Zillow's house-buying model ($485M), Cruise's service halt after a robotaxi dragged a pedestrian
($158M, a judgement) and Unity's advertising model ($121M). None of them involved generative AI.

**By count, generative AI losses are mostly fraud.** The largest single operation is a ring accused of using cloned executives' voices to take $125M. No loss caused by an
error of a generative model has passed $25M. The largest is the review OpenAI ran after its test agents broke into other companies' systems, about $21M by our arithmetic.

**Nobody has counted a yearly total.** Official and survey figures that separate AI:

| Source | Amount | What it measures |
|---|---|---|
| [FBI](https://www.ic3.gov/AnnualReport/Reports/2025_IC3Report.pdf), 2025 | $893M, 22,364 complaints | US complaints that mention AI. Not investigated |
| [Infosys survey](https://www.infosys.com/iki/research/responsible-enterprise-ai-agentic.html), 2025 | $1.4B to $2.9B a year | Firms' own losses from AI errors, scaled up to all businesses. Leaves out security breaches, fines and reputation |
| [City of London Police](https://www.cityoflondon.police.uk/news/city-of-london/news/2026/october/report-fraud-warning-after-24.3-million-stolen-through-ai-enabled-investment-endorsement-schemes/), January to August 2026 | £24.3M | UK investment fraud using AI |
| [Hong Kong Police](https://www.police.gov.hk/info/doc/fcq/2026/sfc_e.pdf), 2024 | HK$604M, 3 cases | Fraud using deepfakes (our sum) |
| [China Ministry of Public Security, as reported by Jiemian](https://www.jiemian.com/article/15202226.html), to September 2026 | over CNY 500M, 300 cases | Solved face-swap fraud. Seems to cover several years |
| [Allianz Commercial](https://commercial.allianz.com/news-and-insights/news/artificial-intelligence-claims-2026.html), November 2026 | none | "current claims data would not rank AI among the top 20 loss drivers" |

The often repeated "$67.4 billion lost to AI hallucinations in 2024" has no study behind it.

## What is counted

A loss is real money or resources lost because of the incident, as in [method.md](method.md). Fines, settlements, verdicts, lawsuit demands, prevented theft and falls in share price are
recorded in `ai_loss_amounts.csv` and never counted. If a payment to victims is the only evidence of the harm, it stands in, and `loss_evidence` says `stand_in`.

The counts leave out five groups, which stay in the table with their amounts:

| Group | Example |
|---|---|
| AI use only suspected | Crédit Mutuel Arkéa payment theft, $109M |
| Fixed rules, or unknown type of system | Australia's Robodebt, $523M; Southwest's crew scheduling, $880M |
| AI only claimed, or irrelevant | The DAO |
| Cancelled investments | Argo AI, $2.8B |
| Yearly totals, sums of unrelated cases, and model estimates | FBI total; RealPage rents, $4.0B in 2023, a government model that the defendants dispute |

Two columns answer the question that a loss figure alone does not:

- `ai_evidence`: how well AI use is supported (established, reported or inferred).
- `without_ai`: whether about the same loss would have happened without AI (unlikely, possible or likely). This is our judgement, with a reason for each.

When a fraud ring used AI on an unknown share of its victims, low is zero, high is the whole amount and central is half. If the source says that share was small, central is
zero. A single event is recorded whole, and the doubt is in the two columns above.

## Limits

- **Do not read the counts as frequencies.** The table holds what journalists, police, courts and companies made public. Small losses are badly under-recorded, so the tail exponents in the analysis are too low.
- **Big legal and privacy costs are missing on purpose.** Copyright and biometric settlements run to billions and are payments, not measured losses.
- **Social media harm is not here.** Ranking algorithms play a part in it, but no source separates their share.
- **Languages.** Large losses outside AIID were searched mainly in English, with some Chinese, Korean, Dutch, French and Italian. Fraud in Latin America, Africa and the Gulf is probably missing.
- **How it was made.** AI agents (Claude) read the reports and coded them, with scripts checking that each quote taken from an AIID report appears in it. A second blind reading of 65 incidents agreed on
  the class of loss in 61. Amounts marked `snippet` were seen only in a search result.
- **People.** Names of victims and other private people are left out. In quotes they are replaced by [name].

## Files

`ai_losses.csv`, one row per loss:

| Column | Meaning |
|---|---|
| `loss_id`, `aiid_ids` | `aiid-` plus the lowest AIID incident number, or `other-` if AIID has no entry. `aiid_ids` lists every entry for the same event |
| `incident_id` | The same event in `data/incidents.csv`, where it has a fuller record |
| `loss_type` | fraud_theft, cyber_intrusion, physical_damage, wrong_decision, faulty_output, agent_action, service_failure, ip_privacy, venture_closure, other |
| `technology` | generative, other_machine_learning, fixed_rules, unknown, none |
| `ai_role` | cause (the system's own error or action), tool (people used it), target (it was attacked), claimed_only |
| `ai_evidence`, `without_ai` | See above. Each has a note with the reason |
| `unit` | event, campaign (one operator, many victims), many_cases, annual_aggregate |
| `loss_low/central/high`, `currency`, `price_year`, `basis` | Our loss, net of recoveries. Blank means unknown |
| `loss_evidence` | counted, stand_in, modelled |
| `deaths`, `serious_injuries` | Counted, never priced. Entries can overlap, so do not add them up |

`ai_loss_amounts.csv`: every published amount, with its kind, the words that contain it, a link and the AIID report number.

`aiid_screen.csv`: all 1,899 AIID incidents, with the class of loss found and a reason for those with any money.

## Source and licence

Incident numbers and report links come from the AI Incident Database, run by the Responsible AI Collaborative (McGregor, 2021, "Preventing Repeated Real World AI Failures by Cataloging Incidents"). AIID data is
CC BY-SA 4.0, so the files in `data/ai/` and `output/ai_*` are CC BY-SA 4.0 too. AIID's report texts belong to their publishers and are not included.
