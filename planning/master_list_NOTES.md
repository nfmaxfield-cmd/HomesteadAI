# Master list rebuild: notes

Rebuilt 2026-12-17 after the original Homestead_Knowledge_Master_List.xlsx (791 rows; 268 P1, 376 P2, 147 P3) was lost. File: planning/master_list.psv. Source for the rebuild: planning/master_list_src/ (row files plus build.py; rerun `python3 planning/master_list_src/build.py` after editing a row file).

## Result

| | Rows | P1 | P2 | P3 |
|---|---|---|---|---|
| Old list | 791 | 268 | 376 | 147 |
| Rebuilt | 787 | 268 | 373 | 146 |

59 domains; 137 rows marked Regional.

## Where the rows came from

| Origin | Rows | Evidence column says |
|---|---|---|
| Batch R1 rows, kept as H001-H049 (H037 merged into H024) | 48 | file the row came from + "(batch R1)" |
| planning/add_year.psv, add_expert.psv, add_r5.psv (rows not already in R1) | 92 | the file, plus any merge or override |
| Review gap rows (recovered/d08959fa-review.md section 5) | 21 | review file "gap" |
| Subcategories named in the evidence (old K-id with its subject named, an anchor-check row, a review priority/era fix) | 205 | file + old K-id or domain/sub |
| Old K-ids whose subject was inferred from the saturation scenarios (not named outright) | 89 | file + "old Kxxx inferred" |
| Reconstructed to fill the domains | 332 | reconstructed |

So 455 rows rest on surviving evidence and 332 are reconstructed. The 89 "inferred" rows are the weakest evidence: the saturation file lists only the K-ids that covered a scenario, so the subject of each old row was guessed from the scenario.

## File order and IDs
- P1 rows come first, ordered by realism for a family after a rule-of-law breakdown: rank 1 (water, sanitation, heat, bleeding, staple food) down to rank 4 (regional or later-year needs); within a rank, by domain in the order water, sanitation, heat, trauma, public health, food storage, fire, nutrition, medicine... The rank is my judgement, not a scoring formula. A design of experiment would not help here; a second reviewer scoring dependence and harm 1-3 would make the order reproducible.
- Then P2, then P3, grouped by domain.
- New IDs H050 upward follow file order. H001-H049 sit at their realism position but keep their IDs.

## Duplicates merged
- H037 Rendering fats -> H024 (already agreed).
- add_year "Corrosion protection" -> H036.
- add_expert "Fuel-efficient stoves and solar cookers" -> H025.
- add_year "Major surgical emergencies" + add_expert "Major emergency surgery" -> one row, raised to P1 (review: K029 -> P1).
- Two "Erosion control" rows, two "Windbreaks/shelterbelts" rows, two "Mushroom cultivation" rows, "Distilling alcohol" + "Distillation": one row each.
- Review dups applied: K167/K076 (game meat safety; now H004 + H035, still overlapping, both R1), K097/K104, K105/K307, K193/K192, K212/K103, K418/K416, K248/K234, K413/K510, K409/K512, K514/K475, K347/K353 (each kept as one row).
- Review misfiles applied: seaweed fertilizers -> Soil and crops; camp sanitation -> Sanitation; lifting/ergonomics, farm hazards, falls and H034 -> Farm and workshop safety.
- Trimmed to library limits: "Basic industrial chemicals" no longer lists sulfuric acid or chlorine; "Making antiseptics and simple drugs" no longer lists mould-culture antibiotics (both in docs/EXCLUDED_TOPICS.md).
- About 25 near-duplicates I wrote myself were removed during the rebuild (for example separate diabetes, blood-pressure and thyroid rows folded into Chronic disease management).

## Open questions for the owner
1. **Reloading and bullet casting.** The old list had K332 (reloading process, safety, storage) and K808 (bullet casting). I kept "Reloading process and safety" at P3, marked "no load data". I left bullet casting out. Keep both, drop both, or keep only stockpile and storage (H629)?
2. **Overlapping R1 pairs.** H004/H035 (game meat parasites), H010/H033 (spring protection), H017/H034 (farm and workshop safety). Merge each pair before cards are written, or split the Covers as the review suggested?
3. **Receiving newcomers vs newcomer health screening.** Kept as two rows (the review says take screening out of the newcomer row). Is that right?
4. **332 reconstructed rows.** Their Best source is often "To identify". Should a source pass come before P1 cards, or should writers find sources card by card?
5. **P1 count.** The review said 168 P1 rows was already too many for a year-one triage list. Do you want a "top 40" tag for the printed fallback set?

## Possible inaccuracies
- Inferred K-id subjects (89 rows) may not match what the old rows said.
- Priorities of reconstructed rows and every realism rank are my judgement.
- No checklist was re-fetched (0 of 5 WebSearches used); the checklist evidence is what GAP_AUDIT.md recorded on 2026-11-05.
- The old Covers wording is lost for every row not in the surviving files. Covers here is rewritten and may be narrower or wider than before.
