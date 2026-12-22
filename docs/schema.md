# Tables

All tables are CSV in `data/`, UTF-8, one header row. `incident_id` joins them.

## incidents.csv

| Column | Meaning |
|---|---|
| `id` | Kebab-case name ending in a year, usually the start year. Never changed or reused |
| `name`, `summary`, `place` | |
| `category` | cyber, software_it, ai_automation, power_infrastructure, transport, industrial, energy_nuclear, financial_market, fraud, misconduct_legal, biological, product_health, terrorism_cbrn, natural, environmental |
| `subcategory` | Free text |
| `unit` | event, programme, many_cases, annual_aggregate, part_of_other. See method.md |
| `start_date`, `end_date` | YYYY, YYYY-MM or YYYY-MM-DD. For a fraud or other misconduct recorded as one event, `start_date` is when it was found or collapsed |
| `cause` | malicious, accident, design_defect, software_fault, human_error, misconduct, market, pathogen, natural |
| `natural_trigger` | true if weather, an earthquake, a volcanic eruption or another natural event set the failure off, or drove a fire that a power line started |
| `record_type` | loss, near_miss, mitigated_nonevent (feared; prevention plausibly helped), overestimated_threat (feared; the forecast was wrong), modelled_scenario |
| `deaths_low/central/high`, `deaths_basis` | Counts, and where they come from |
| `life_years_per_death` | Healthy life-years lost per death. Blank means the default in cost_model.toml |
| `serious_injuries_*` | Same layout |
| `confidence` | high, medium, low: about the sum of the components |
| `ai_relevance` | Why it is a useful comparison for AI incidents |
| `notes` | Disputes, double counting, what the headline figure gets wrong |

## components.csv

Our own build-up of each loss. Rows for one incident do not overlap and are added.

| Column | Meaning |
|---|---|
| `component` | property_damage, business_interruption, output_loss, response_cleanup, health_care, victim_financial_loss, environmental_damage, legal_admin, relocation, other_loss |
| | `time_loss`: time of passengers and households; reported beside the loss, never in it |
| | `death_injury_compensation`: payments for deaths and injuries; reported beside the loss, never in it |
| | `induced_response`: cost of a later safety decision; reported beside the loss, never in it |
| `nature` | resource: something was used up, destroyed or not produced. taken: stolen or taken by fraud, whoever bears the loss in the end. moved: a loss that is somebody else's gain without theft, such as a trading loss or a higher price |
| `society_share` | Share of the amount that is a loss to society, 0 to 1. Blank: not known, counted as 0 and listed in `missing_parts` |
| `origin` | calculated, adjusted, adopted or assumed. See method.md |
| `low`, `central`, `high` | Loss to those harmed, in `currency` at `price_year` prices. All three blank: the cost exists and is not measured |
| `basis` | Source or reasoning. "Judgement" marks an amount no source gives |

## external_estimates.csv

Published figures exactly as published, whether or not we believe them.

| Column | Meaning |
|---|---|
| `kind` | total_economic, insured, direct_damage, business_interruption, response_cleanup, health, victim_financial_loss, fine_penalty, settlement_compensation, market_cap, gdp_output, mitigation_pre, mitigation_post, policy_induced, predicted_loss (made before or during the event), other |
| `amount_low`, `amount`, `amount_high`, `currency`, `price_year` | As published |
| `scope_note` | What it covers, how it was derived, what is wrong with it |
| `independent` | true for a total_economic figure that shares no source with ours. Judged one by one. Blank: shares a source, or not checked |
| `includes_mortality_value`, `mortality_value_per_death` | Whether lives are priced inside the figure, and at how much |
| `quote`, `url` | The words containing the number |
| `read` | page or pdf: the source was opened. snippet: seen only in a search result, so check before quoting |

## scope_tests.csv

Disputed choices. Each row changes one component (found by `incident_id`, `component` and `central`) to `replace_with`, or moves an incident to `start_year`. Rows with the same `test` are applied together.

## predicted_outcomes.csv

Forecasts given as counts (deaths, cases, computers) rather than money.

## mitigation_programs.csv

Spending to prevent or prepare. `is_actual_spending` is false for forecasts and stated needs. `unit` says when a figure is per company, per drug or per plant.

## known_missing.csv

Incidents we know of and have not recorded. `rough_loss_usd` is for deciding what to do next; most of the figures are unchecked.

## existing_datasets.csv

Other public data sets reviewed in December 2026, with licence, share of rows that have a loss, weaknesses and how far we checked.

## output/

Computed by `scripts/build.py`; do not edit.

| File | Content |
|---|---|
| `incident_losses.csv` | One row per incident in 2025 dollars, at three values of life. Blank means no figure exists. `economic_*`: loss to those harmed. `society_*`: loss to society. `welfare_central`: society plus money taken |
| `reconciliation.csv` | Each external figure in 2025 dollars beside our total |
| `incidents.sqlite` | All tables in one file, for queries |
| `analysis.md`, `analysis.json` | Counts, rates, tail fits |
| `external_tails.csv` | Tail fits on outside data sets, for comparison |
