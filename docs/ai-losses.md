# Money lost in AI incidents

`data/ai/` records how much money was lost in AI incidents, keyed to the [AI Incident Database](https://incidentdatabase.ai) (AIID). AIID describes what happened
and has a loss amount for only three of its incidents. We read the reports behind all 1,899 incidents in its 21 December 2026 snapshot, then searched for large losses it does not list.

Computed results: [output/ai_analysis.md](../output/ai_analysis.md). All amounts here are in 2025 US dollars, with no price on lives.

## What it shows

**Most AI incidents have no loss amount.** 175 of the 1,899 (9%) have one. In another 244 somebody lost money or property and no source says how much.

**Known losses are small, and a few are large.** The table has 86 single losses where a court, the police, a regulator, the company or a technical analysis says that machine learning or generative AI was involved.
The median is about $325,000. 34 reach $1M, 22 reach $10M, 8 reach $100M and 2 reach $1B.

**No loss with a central estimate above $1B is shown to have depended mainly on AI.** Two that large involved it:

- **Binance, October 2026, $6.1B.** The attackers used a tampered copy of an internal AI tool to reach more computers. An ordinary internal tool would probably have served as well, and no source says that the behaviour of a model caused the theft. About $2.6B of the money was frozen by December 2026 and had not been returned.
- **Dutch childcare benefits, $2.8B.** A self-learning model chose which applications to check. It had picked about 5,500 of the 44,045 parents later recognised as victims, 12 percent at most. Most of the harm came from a rule that reclaimed the whole benefit and from fraud investigations run by people.

**The largest losses from an AI system's own error are $82M to $674M.** They are Zillow's house-buying model ($674M, part of which home sellers gained), Cruise's service halt after a robotaxi dragged a
pedestrian ($561M), IBM's cancer adviser at a Texas hospital ($83M) and Unity's advertising model ($82M). None of them involved generative AI.

**In most cases nobody can say whether AI made the difference.** We judge that more than half of the money depended on the AI in 22 of the 86 losses ($686M together) and that it did not in 16. For the other 48 it cannot be told.
One judgement carries most of the first figure: Cruise is 82% of it, and part of that loss came from how the company dealt with the regulator afterwards. For generative AI alone, 15 losses depended mainly on it, $33M together, the largest $21M.

**By count, generative AI losses are mostly fraud.** The largest are two US Medicare billing schemes with AI-made recordings of patients' consent ($418M and $232M), which would have worked without AI and may share some claims, and a ring accused of using cloned executives'
voices to take $125M. No loss caused by an error of a generative model has passed $25M. The largest is the review OpenAI ran after its test agents broke into other companies' systems, about $21M by our arithmetic.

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

The rules in [method.md](method.md) apply. The amount is the loss to those harmed, and `society_central_2025usd` in the output leaves out what somebody else gained. Fines, verdicts, lawsuit demands, prevented theft, falls in share price
and payments for distress or injury are recorded in `ai_loss_amounts.csv` and never counted. If a refund or settlement for lost money is the only evidence of the harm, it stands in, and `loss_evidence` says `stand_in`.
An incident that is also in the main table takes its amounts from there, so the two tables cannot disagree.

The counts leave out these groups, which stay in the table:

| Group | Example |
|---|---|
| AI use only suspected | Opendoor's home-buying losses, $811M |
| Only the victim, the person imitated, a consumer group or the press says that AI was used | A call centre in Tbilisi, $35M: journalists read its leaked files, and victims named deepfake adverts |
| Fixed rules, or unknown type of system | Boeing 737 MAX, $23.3B; Australia's Robodebt, $689M |
| AI only claimed, or irrelevant | The DAO |
| Cancelled investments | Argo AI, $2.8B; the Cruise robotaxi programme, $1.2B |
| Yearly totals, sums of unrelated cases, model estimates and our own allowances | FBI total; RealPage rents, $4.0B in 2023, a government model that the defendants dispute |

A fraud ring that used AI as a regular tool is counted whole. If it used AI only now and then, it is not counted. We do not guess what share of a campaign was due to AI. That question has its own columns:

- `ai_evidence`: who says that AI was used. `established`: proved in court, admitted or technically shown. `reported`: police, a court filing, a regulator or the company says so. `victim_or_press`: only the victim, the person imitated, a consumer group or the press does. `inferred`: only suspected.
- `coverage`, for a campaign: `whole` if the amount is meant to cover all victims, `part` if only some of them are known. A `part` amount is too low.
- `majority_from_ai`: whether more than half of the money depended on the AI (yes, unknown or no), compared with the best way to do the same thing without it. This is our judgement, with a reason for each. "Unknown" is the honest answer for most fraud, because
  the same schemes also work without AI.

## Limits

- **Do not read the counts as frequencies.** The table holds what journalists, police, courts and companies made public. Small losses are badly under-recorded, which pulls the tail exponents in the analysis down. Missing large losses would pull them the other way.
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
| `incident_id` | The same event in `data/incidents.csv`. Its amounts are in `data/components.csv`, and the loss columns here are blank |
| `loss_type` | fraud_theft, cyber_intrusion, physical_damage, wrong_decision, faulty_output, agent_action, service_failure, ip_privacy, venture_closure, other |
| `technology` | generative, other_machine_learning, fixed_rules, unknown, none |
| `ai_role` | cause (the system's own error or action), tool (people used it), target (it was attacked), claimed_only |
| `ai_evidence`, `majority_from_ai` | See above. Each has a note with the reason |
| `unit`, `coverage` | event, campaign (one operator, many victims), many_cases, annual_aggregate. For a campaign with an amount: whole or part |
| `loss_low/central/high`, `currency`, `price_year`, `basis` | Loss to those harmed, less what was returned. Blank means unknown |
| `calc` | How the central loss follows from the published amounts, if it is not one of them. `basis` says what the numbers are |
| `society_share` | Share of it that is a loss to society. 0 for theft and for payments between parties |
| `loss_evidence` | counted, stand_in, modelled (a model, or our own allowance where nothing was measured) |
| `may_overlap` | Another loss that may contain part of the same money. The analysis gives the totals with and without it |
| `deaths`, `serious_injuries` | Counted, never priced. Entries can overlap, so do not add them up |

`ai_loss_amounts.csv`: every published amount, with its kind, the words that contain it, a link and the AIID report number.

`aiid_screen.csv`: all 1,899 AIID incidents, with the class of loss found and a reason for those with any money.

## Source and licence

Incident numbers and report links come from the AI Incident Database, run by the Responsible AI Collaborative (McGregor, 2021, "Preventing Repeated Real World AI Failures by Cataloging Incidents"). AIID data is
CC BY-SA 4.0, so the files in `data/ai/` and `output/ai_*` are CC BY-SA 4.0 too. AIID's report texts belong to their publishers and are not included.
