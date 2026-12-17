# MED_VET_5b_A — vetter A (first, independent), round5b
2026-12-17. Backup: `round5b.before_vetA.json`. Edit script: `/home/claude/scratch/vet5bA/edit.py` (scratch).

**The hourly fetch limit hit after 18 of 29 source URLs were re-opened.** I stopped fetching, as the brief says. 1 of 8 WebSearches used. Every domain was checked against `cards/approved_sites.txt`. scot.nhs.uk, pmc.ncbi.nlm.nih.gov, extranet.who.int, cdn.who.int and accessdata.fda.gov count as subdomains of approved domains. All quotes came through the fetch tool, from stored copies.

**Status: 3 Verified / 22 Provisional.** The writer had 4 V / 21 P. Two changes:
- levonorgestrel V→P: its lower age is now a chosen number.
- honey V→P: I could not re-open its sources.

Other checks:
- `pregnancy_only` is kept on the 3 PPH entries.
- `avoid_in_pregnancy` stays only on levonorgestrel. The WHO SmPC says it "should not be given to pregnant women". The calculator warns for a pregnant adult (confirmed).
- No other opened page says to avoid a medicine in pregnancy.
- Merged temp copy (live 139 + 25): validate() 0 errors. `pytest -q homestead_tools`: 27 passed, merged and live. Calculator run: `MED_VET_5b_A_calc_run.txt`.
- `drug_doses.json` was not touched.

## Errors fixed (worst first)
| # | Entry | Error | Fix |
|---|---|---|---|
| 1 | levonorgestrel | The under-16 alternative had no lower age, so the calculator offered it at 1 y and 5 y | Lower age set to **10**, labelled "chosen: no source prints a lower age; owner to confirm". Upper age set to 15.99, from WHO "under 16", so it no longer shows as applying to adults. Run: refused at 9.9 y; alternative only at 10–15.9 y; main dose from 16 y |
| 2 | methylergometrine | The contraindications cited "SmPC" for multiple births, severe heart disease and severe liver/kidney disease. This entry has no SmPC source; the lines were copied from the ergometrine entry, a different drug | Citation corrected to MSF. Heart, liver and kidney lines marked `[unsupported]` (kept for vetter B) |
| 3 | ergometrine | Cited MSF for ergot allergy and contraindications, but no MSF ergometrine page is cited. "Severe liver or kidney disease (SmPC 2nd listing)" is not in either SmPC quote | Citations moved to the SmPC. Ergot-allergy line marked `[unsupported]`. Liver/kidney line marked `[unverified]` |
| 4 | levonorgestrel | Missing printed lines | Added:<br>• WHO 4.4: "not recommended for women at risk of ectopic pregnancy"<br>• WHO: enzyme inducers used "during the last 4 weeks"<br>• MSF inducer list: phenobarbital, phenytoin<br>• WHO 5.1: failure rate in under-18s "comparable" |
| 5 | salbutamol inhaler | Missing printed lines | Added:<br>• SIGN: first-line "for acute asthma in children aged two years and over"<br>• SIGN: face mask under 3<br>• SIGN: under 2 with a poor response, consider another diagnosis<br>• MSF: SpO2 <90% (<92% at 2–5 y) and adult arrhythmia/hypotension as severe signs |
| 6 | prednisolone asthma ×3 | Drafter's own-knowledge lines: the tapering note and the "bronchiolitis" note | Tapering is now sourced to SIGN ("unnecessary unless the course exceeds 14 days"). MSF's 3 weeks is kept beside it, as both figures answer the same question. The bronchiolitis note is replaced by the SIGN under-2 line. "Give with the inhaler" is labelled writer adaptation |
| 7 | croup ×2 | Missing lines | Added:<br>• NHS Highland: "6 months and 6 years", "Paediatrics only"<br>• Admit if stridor persists 1–2 h after dexamethasone<br>• BMJ CE: 0.15/0.3/0.6 comparison and evidence grades |
| 8 | cetirizine ×3, diphenhydramine ×2 | Incomplete warning lists | Cetirizine: NHS full ask-first list, plus SmPC 4.9 overdose and liver lines. Diphenhydramine: "taking sedatives or tranquilizers" |
| 9 | honey, tetanus ×2, levonorgestrel | Drafter's own-knowledge lines | Marked `[unsupported]` and not deleted (CLAUDE.md: the first vetter never deletes). They are:<br>• honey's extra contraindications<br>• "vaccines need a fridge"<br>• "sex without consent" note |

## Re-opened and matching (no number changed)
- **Doses, intervals, maximums and bands that match the printed figure:**
  - MSF asthma: all salbutamol, prednisolone and dexamethasone figures. MSF confirms verbatim that "as above" for under-5s = 1–2 mg/kg, max 50 mg.
  - BTS/SIGN children's page.
  - NHS Highland croup.
  - BMJ CE croup.
  - Cetirizine SmPC and both NHS pages.
  - All 3 diphenhydramine DailyMed labels.
  - MSF levonorgestrel and WHO PQ levonorgestrel.
- **Croup maximums (c):** re-confirmed that neither NHS Highland nor BMJ CE prints a maximum mg. Still a GAP.

## NOT re-opened (fetch limit): vetter B must check these from scratch
- **Entries:**
  - methylergometrine_pph
  - ergometrine_pph
  - carbetocin_pph_prevention
  - honey_button_battery
  - tetanus_vaccine_wound_under7 and _7plus
  - glucagon ×3
- **Pages:**
  - NHS salbutamol-inhaler page and NHS asthma-attack page (used by the salbutamol inhaler entry)
- **Issues from the brief still open:**
  - (b) MSF "max. 1 g" for methylergometrine: kept verbatim with the misprint note. The DailyMed Methergine maximum, the ergometrine repeat interval and maximum, and carbetocin's contraindications are still GAPs.
  - (c) There is still no second source for the tetanus 0.5 mL dose.
  - (d) The glucagon 20 kg vs 25 kg split is kept, both labelled. Not re-read.

## Levonorgestrel age (issue a)
- **MSF:** the indication has no age or sex wording.
- **WHO PQ SmPC:**
  - 4.1 gives no population limit.
  - 4.2 says only "not recommended for use by young women aged under 16 years without medical supervision".
- **Plan B One-Step DailyMed label** (setid 5b7f49c5-8271-476d-9cbb-9f13e8a51f1d): found by search; the fetch failed on the limit. Vetter B should read its pediatric-use or "premenarcheal" wording and replace the chosen 10 if it prints one.
- **Owner:** confirm the chosen lower age of 10, or give a policy.

## Chosen numbers added (a design of experiment would not settle either; each needs a source or an owner decision)
- Levonorgestrel under-16 alternative: min_age 10 (chosen) and max_age 15.99 (from WHO "under 16").

## For vetter B
- Source or remove the `[unsupported]` lines:
  - methylergometrine heart/liver/kidney lines (DailyMed Methergine label)
  - ergometrine ergot allergy (open the SmPC)
  - honey extra contraindications (NCPC page)
  - tetanus storage
- Dangers to add if printed: methylergometrine maximum and coronary/vasospasm warnings (Methergine label); carbetocin contraindications (SmPC).

## New tests that may now be needed
- Levonorgestrel at 9.9 y: refused. At 10 y: alternative only. At 16 y: the under-16 alternative does not apply.

## Possible inaccuracies relied on
- **Paraphrases.** The SIGN tapering line, the NHS Highland admission line and the NHS cetirizine pages are fetch paraphrases.
- **Stored copies.** The MSF asthma page is a stored copy from 2026-10-27.
- **Truncated page.** BMJ CE was read only to character 100000 of 134170.
- **Not re-checked.** The entries and pages that were not re-opened keep the writer's reading as is.

No sites need approval. No controlled substances.
