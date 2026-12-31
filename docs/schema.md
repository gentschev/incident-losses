# Tables

All tables are CSV in `data/`, UTF-8, one header row. `incident_id` joins them.

## incidents.csv

| Column | Meaning |
|---|---|
| `id` | Kebab-case name ending in a year, usually the start year. Never reused, and changed only to take out the name of a private person |
| `name`, `summary`, `place` | |
| `category` | cyber, software_it, ai_automation, power_infrastructure, transport, industrial, energy_nuclear, financial_market, fraud, misconduct_legal, biological, product_health, terrorism_cbrn, natural, environmental |
| `subcategory` | Free text |
| `unit` | event, programme, many_cases, annual_aggregate, part_of_other. See method.md |
| `start_date`, `end_date` | YYYY, YYYY-MM or YYYY-MM-DD. For a fraud or other misconduct recorded as one event, `start_date` is when it was found or collapsed. For a programme it is the start of the harm, or the recall or first lawsuits if those are the recorded cost |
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
| `label` | Short name of the row, unique within the incident |
| `component` | property_damage, business_interruption, output_loss, response_cleanup, health_care, victim_financial_loss, environmental_damage, legal_admin, relocation, other_loss |
| | `time_loss`: time of passengers and households; reported beside the loss, never in it |
| | `death_injury_compensation`: payments for deaths and injuries; reported beside the loss, never in it |
| | `induced_response`: cost of a later safety decision; reported beside the loss, never in it |
| `nature` | resource: something was used up, destroyed or not produced. taken: stolen or taken by fraud, whoever bears the loss in the end. moved: a loss that is somebody else's gain without theft, such as a trading loss or a higher price |
| `society_share` | Share of the amount that is a loss to society, 0 to 1. Blank: not known. The loss to society is then a minimum: `society_complete` is false, and the part is listed in `missing_parts` |
| `origin` | calculated, adjusted, adopted or assumed. See method.md |
| `low`, `central`, `high` | Loss to those harmed, in `currency` at `price_year` prices. All three blank: the cost exists and is not measured |
| `calc_low`, `calc_central`, `calc_high` | Formula that gives the amount, from the inputs of the incident. validate.py fails if one is more than 2 percent off |
| `basis` | The same in words, with sources and reasoning |

A formula may use numbers, the names in `inputs.csv`, the standard values in `cost_model.toml` (`margin_mining`, `legal_other_low`), `+ - * / **` and these functions: `cpi(from_year, to_year)` US consumer prices; `fx("EUR", year)` units for one US dollar; `waiting(rate, years)` share of value lost when a sale comes later; `spread(rate, years)` present value of 1 paid in equal parts over the years; `mean`, `geomean`, `min`, `max`, `sum`.

## inputs.csv

Every number that goes into a formula.

| Column | Meaning |
|---|---|
| `name`, `value`, `unit` | |
| `kind` | sourced: the source gives it. judgement: we chose it, and `note` says why. calculated: `value` is a formula from inputs above it. unexplained: the amount is on record and how it was reached is not |
| `source`, `url`, `quote`, `read` | Who says so, where, in which words, and how far we read it (page, pdf, snippet; blank: not known) |
| `note` | Period, scope, sums we made |

## judgements.csv

Choices about one incident that a careful reader could have made otherwise.

| Column | Meaning |
|---|---|
| `label` | The component it is about. Blank: the whole record |
| `decision`, `reason`, `alternative` | |
| `alternative_calc` | Formula for the central amount of that component under the alternative |
| `alternative_also` | Other components that change under the same alternative, as `Label = formula`, separated by ` ; `. Needed when two rows divide one total, or one is worked out from the other |
| `alternative_counted` | `yes` if the alternative is to count a component that is normally only shown beside the loss |
| | The sheet shows the change in the whole loss to those harmed. A component shown beside the loss changes nothing unless it is counted. `validate.py` fails if an alternative takes off more than the whole loss |
| `disputed` | What a reviewer holds against it |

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

## workings/

Yearly series behind the totals of three records: `series_<incident id>.csv`, with a script of the same name that recomputes it from published yearly figures and `reference/us_cpi_u.csv`. The sums are entered in `inputs.csv`.

## scope_tests.csv

Disputed choices. Each row changes one component (found by `incident_id` and `label`) to `replace_with`, or moves an incident to `start_year`. Rows with the same `test` are applied together.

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
| `incident_losses.csv` | One row per incident in 2025 dollars, at three values of life. Blank means no figure exists. `economic_*`: loss to those harmed. `society_*`: loss to society, a minimum if `society_complete` is false. `welfare_central`: society plus money taken |
| `reconciliation.csv` | Each external figure in 2025 dollars beside our total |
| `incidents/` | One sheet per incident: result, formulas, inputs with sources, judgement calls, published figures. Written by `scripts/workings.py` |
| `incidents.sqlite` | All tables in one file, for queries |
| `analysis.md`, `analysis.json` | Counts, rates, tail fits |
| `external_tails.csv` | Tail fits on outside data sets, for comparison |
