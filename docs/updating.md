# Updating the data

## Add or correct an incident

1. Write one JSON object per incident, one per line, with the fields in [schema.md](schema.md): the columns of `incidents.csv` at the top level, `deaths` and
   `serious_injuries` as `{low, central, high, basis}`, and `estimates` and `components` as lists.
2. `python3 scripts/import_jsonl.py new.jsonl` adds new ids. `--replace` swaps in a new version of an existing record. For a small correction, edit the CSV directly.
3. Give every amount a formula and every number in it a row in `inputs.csv`. Write choices that another person could make differently in `judgements.csv`. Never make up a formula afterwards to fit an amount: mark the input `unexplained`.
4. `python3 scripts/validate.py`, then build, analyze, charts and tests as in the README.

## Rules for a record

- Record at least one published figure, with the words that contain the number and a link. Store it even if it looks wrong, and say why in `scope_note`.
- Take a published total apart before believing it. Find what it adds up, whether it prices lives and at how much, and what remains without them.
- Build our total from parts that do not overlap. If a part is an assumption, say so in `basis`.
- Leave out fines, settlements and market value, unless a payment is the only evidence of the harm.
- Split insured liability. The part that pays for deaths and injuries goes in `death_injury_compensation`, which is not counted.
- Give the loss net of money recovered, and put the gross figure in `notes`.
- One root cause is one record. Yearly totals are `annual_aggregate` and never enter the rates.
- If no loss figure exists, leave the components empty. Blank means unknown.

## AI losses

The three files in `data/ai/` are kept apart from the main tables. [ai-losses.md](ai-losses.md) explains the fields and the counting rules.

1. Download a new snapshot from the [AI Incident Database](https://incidentdatabase.ai/research/snapshots/). Take the incidents with a number above the highest one in `aiid_screen.csv`.
2. Read the reports on each and give it one of the results used in `aiid_screen.csv`. If it has an amount, add a row to `ai_losses.csv` and one row per published amount, with its quote, to `ai_loss_amounts.csv`.
3. Search separately for losses of $10M or more. The database misses many of them.
4. If a new report adds an amount to an older incident, change its screening result as well.
5. Leave private people's names out of quotes: write `[name]`.
6. `python3 scripts/validate.py && python3 scripts/ai_losses.py`, then update the counts in `ai-losses.md` and the README.

A loss of $100M or more should also become a record in the main tables, joined by `incident_id`.

## Regular review

Every quarter:

- New incidents of $1B or more. Good places to look: Swiss Re sigma, Marsh, Aon and Gallagher Re catastrophe reports, the UK Cyber Monitoring Centre, DefiLlama hacks, company annual reports, the AI Incident Database.
- Records less than two years old. Early figures are usually wrong, and thefts are often partly recovered.
- `known_missing.csv`, largest first.

Every year:

- Add the new CPI, exchange-rate and world GDP rows in `data/reference/`, and move `price_year` in `cost_model.toml`.
- FBI Internet Crime Report (April): the AI-related total.
- US Department of Transportation value of a statistical life, and National Safety Council injury costs.
