# homestead_tools — dose calculator

- `calc_safety.py` — `drug_dose(medicine, age_years, weight, indication=None, route=None, strength_mg=None, strength_per_ml=None, pregnant=None, weight_confirmed=None, weight_unit=None, *, weight_kg=None)` returns a dict: a dose, `{"choose": [...]}` (several uses/routes), `{"confirm": [...]}`, or `{"error": ...}` (with `use_instead` when another entry covers the person).
- Round 19: `weight_unit` (`"kg"`, `"lb"` or `"g"`) is required; `weight` is the number exactly as weighed, converted to kg before every check (1 lb = 0.45359237 kg from `growth_limits.json`; g / 1000). Never convert it yourself. No unit gives `WEIGHT UNIT MISSING - NO DOSE GIVEN`. `weight_kg` is a keyword-only legacy name, accepted only with `weight_unit="kg"`. Toggles: `ASSUME_KG_WHEN_UNIT_MISSING` (off), `UNDER5_FLOOR` (on), `LB_KG_READING_GATE` (on). CLI: `calc_safety.py MEDICINE AGE WEIGHT --unit kg|lb|g [INDICATION] [ROUTE] [--pregnant]`. Archive of the round 18 version: `calc_safety.before_19merge.py` (and `server.before_19merge.py`).
- Data: `tools/data/drug_doses.json` (env `HOMESTEAD_TOOLDATA` overrides the folder). Every field is documented in that file's `field_notes`; statuses in `status_meanings`. The real table holds no entries until vetted medicines are merged.
- `test_data/drug_doses.json` is FAKE (testamol / testacillin, ids `TEST-`), used only by the tests.

Rules: whole-word indication fallback on the main use (text before the first `:` or `,`); max age ending .98/.99 means "under the next whole year"; weight at or above `max_weight_kg` is excluded; adult-only fixed doses refused under 18; newborns (under 1 month) refused unless `newborn_ok` or `min_age_years` set; when the main dose is withheld, `covers_outside_main` alternatives that cover the person are shown with a "sources disagree" note, else a sibling entry is pointed to, else an error with seek-help signs. Alternatives use only their own numbers (nothing inherited).

Tests: `cd tools && python3 -m pytest -q` (everything). Single files (from the repo root):
    PYTHONPATH=tools python3 tools/homestead_tools/test_calc_safety.py
    PYTHONPATH=tools python3 tools/homestead_tools/test_structure.py

# homestead-tools MCP server (rebuilt 2026-12-17)

- `server.py` — stdio MCP server (round 19: the `drug_dose` schema requires `weight` and `weight_unit` with the unit enum, on both paths; `weight_kg` is not offered), standard library only (`--sdk` uses the official `mcp` 2.x package instead; `--selftest` prints a quick check). Tools: `drug_dose` (wraps `calc_safety.drug_dose`, adds status only), `list_medicines`, `search_cards`, `get_card`. Every result carries the entry/card status and its meaning.
- `cards.py` — card parsing, index, keyword search. `build_index.py` writes `tools/data/cards_index.json` (not committed; rebuilt on the laptop).
- `test_server.py` — fake dose data + fixture cards in `test_data/cards/` (H901, H902), stdio round trips (built-in and SDK).
- Laptop setup: docs/MCP_SERVER.md.
