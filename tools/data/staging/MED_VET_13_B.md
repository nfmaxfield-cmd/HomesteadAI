# Medicine round 13, vetter B (independent), 2026-12-24

What I vetted: round13_live_patch.json (6 patches; 16 live-field edits through `set`/`set_items`, 46 appended items), round13_build.py and MED_DRAFT_13.md, at commit 8b72b12. I did not read MED_VET_13_A.md. I did not edit drug_doses.json and did not merge.
Budget used: **3 searches (budget 8), 10 fetches (budget 12).** Before each fetch I checked the main domain against cards/approved_sites.txt (who.int, medicalguidelines.msf.org). I fetched each URL exactly as search returned it. Offsets on the same URL count as separate fetches. No redirects, no curl, no mirrors.
Build: `round13_build.py --validate-only` gives "6 patches … no errors", 16 live fields changed (all declared), 46 appended, and the live hash fc3ba2fd… is unchanged. The stored patch JSON equals the PATCH the script builds. **My own diff** (a generic deep diff of live against a temp copy with the patch applied, /tmp/vb13) found the same 16 non-append changes and nothing else. No entry was added, removed or reordered, no top-level key changed, every appended block equals the patch's `append` contents exactly, and there were no removals. Tests on the patched temp copy: **50 passed.**

## Sources I opened (fetch-tool summaries, not raw text)
- V1 WHO health topic "Adolescent health" (who.int/health-topics/adolescent-health): "Adolescence is the phase of life between childhood and adulthood, from ages 10 to 19." It does not define adults by age.
- V2 WHO fact sheet "Mental health of adolescents" (who.int/news-room/fact-sheets/detail/adolescent-mental-health): "Adolescence (10-19 years) is a unique and formative time."
- V3 MSF/PIH Appendix 13, **English online page** (medicalguidelines.msf.org/en/viewport/TUB/english/appendix-8-daily-dose-of-anti-tb-drugs-using-fdcs-20323779.html), "Update: October 2022". This is a source format the drafter did not use. I read it twice; the cell list is from the second read.
  - Intensive phase: 12-13 = 3 HZR 50/150/75 + 2 E 100; 14-15 = 3 + 3 E 100; 16-17 = 4 + 3 E 100; 18-22 = 4 HZR + 1 E 400; 23-29 = 1 H 100 + 2 EHZR 275/75/400/150.
  - Continuation phase: 8-11 = 2 HR 50/75; 12-14 = 3 HR 50/75; 15-21 = 2 HR 75/150; 22-29 = 3 HR 75/150; 30-34 = 2 HR 75/150.
  - Worked examples (9 kg and 20 kg) and the note "ethambutol is not routinely given to all children: see Chapter 9" match the drafter's quotes word for word.
- V4 MSF/PIH 8.5 "Tuberculosis drug formulations", Table 8.6: Children "HZR: H50 mg/Z150 mg/R75 mg", "HR: H50 mg/R75 mg"; Adults "EHZR: E275 mg/H75 mg/Z400 mg/R150 mg", "HR: H75 mg/R150 mg". Also: "when needed in children, ethambutol is given as a single formulation, in addition to the paediatric FDCs." **The word "dispersible" does not appear on this page.**
- V5 MSF/PIH drug sheet "Rifampicin (R)": confirms R = rifampicin. It names no FDC and has no "dispersible" wording.
- V6 WHO Module 4 operational handbook 2025, **accessible electronic PDF on tbksp.who.int**, as returned by search (…/2025-06/3332%20HANDBOOK%20Module%204%20210525%20ACCESSIBLE%20ELECTRONIC.pdf). Fetched at offsets 0, 900000 and 1000000 (twice); stored copy dated 2026-11-02. **Annex 4 Table A4.1 is text in this file**, at offset ≥1000000.
  - Headers: "25 to / <30 kg / 30 to / <35 kg / 35 to / <50 kg / 50 to / <65 kg 65 kg + / tablets…".
  - Rows: "FDC (HRZE) 75/150/400/275 FDC 2 3 4 / 4 5" and "FDC (HR) 75/150 FDC 2 3 4 / 4 5".
  - The annex title is "Dosing of medicines used in TB regimens, adults and children". The fetch tool would not map the numbers to bands. Lead only, **not used in any ruling below** (see "Next round").

## Verdicts per patch
| # | Entry | Verdict | One line |
|---|---|---|---|
| 1 | hrze_fdc_tb_intensive_30to34kg | **PASS** | The gate, label and `when` edits are correct, and the old warning is archived word for word. Merge change M3 (archive) applies. |
| 2 | hr_fdc_tb_continuation_30to34kg | **PASS** | Same as 1. |
| 3 | hrze_fdc_tb_intensive_25to29kg | **FIX** | The gate is correct, but with the generic indication an adult's first call returns an error ("None of the 5 … covers this person. Nearest: …30to34kg") plus `use_instead`, not the dose. Fix the calculator (C1) or reword the appended warning. |
| 4 | hr_fdc_tb_continuation_25to29kg | **FIX** | Same as 3. |
| 5 | hrz_fdc_tb_child_12to15_9kg | **FIX** | (a) The MSF/PIH alternatives' `fixed_dose` says "dispersible HZR 50/150/75". MSF/PIH does not print "dispersible" (V3, V4, S_PDF quote), so drop the word or label it as from Trials/CID. (b) Strip the writer-arithmetic mg totals (R2). (c) Add the V4 Table 8.6 fact to LETTERS. Counts and bands PASS. |
| 6 | hrz_fdc_tb_child_16to24_9kg | **FIX** | Same as 5 (a)–(c). Counts, bands and the 18-22 E 400 row PASS. |

**Totals: PASS 2, FIX 4, HOLD 0.** No FIX changes a dose or count. All six entries stay **Provisional** (agree).

## Rulings
- **R1 Age gate 19.99: confirmed.** Two more WHO documents (V1, V2) give adolescence as ages 10–19. The adult definition "aged 20 years or over" is only in the M5 handbook (one WHO document). It is consistent with V1/V2, but it is not stated a second time. `_over_max` reads 19.99 as "under 20": 19.995 is covered, 20.0 is not (calculator runs below). A design of experiment would not help: this is a definition, not a tuned number.
- **R2 Arithmetic and inferences.**
  - KEEP: "inference (arithmetic on printed strengths): 4 × 100 mg and 1 × 400 mg are the same ethambutol amount". It is sound and adds no new number.
  - STRIP: the two "Writer arithmetic (not printed)" field notes (isoniazid 150 / rifampicin 300 / 225 / 200 mg). The products are arithmetically correct (2×75=150, 2×150=300, 3×50=150, 3×75=225, 4×50=200, 4×75=300). But they are new mg numbers made by inference, and CLAUDE.md says "No new numbers and no medicine doses by inference".
  - REPLACE WITH (no numbers): "inference (arithmetic on printed strengths): MSF/PIH's 2 adult HR 75/150 give the same isoniazid as 3 H50/R75 at 15 kg and less isoniazid than 4 H50/R75 at 16–21 kg; rifampicin is higher than 3 H50/R75 and equal to 4 H50/R75."
  - LETTERS: still an inference, but it now has a printed base. MSF/PIH Table 8.6 (V4) prints the children's HZR as "H50 mg/Z150 mg/R75 mg". Add that quote and the V4 URL; the inference is then only that this is the same tablet as Trials/CID's H50/R75/Z150.
- **R3 MSF/PIH child rows and Trials/CID conflicts: confirmed** against the English online page (V3), a third read alongside the drafter's English PDF and French page. All rows used match, and the product strengths named (HZR 50/150/75, E 100, E 400, H 100, EHZR 275/75/400/150, paediatric HR 50/75, adult HR 75/150) match V3/V4. The conflicts are correctly recorded unranked: 12-13 and 16-17 kg (1 fewer E 100 in MSF/PIH), 18-22 kg (E 400 vs 4 × E 100), and 15-21 kg continuation (2 adult HR vs 3–4 paediatric). The agreeing rows (14-15 intensive, 12-14 continuation) are correctly kept as warnings, not duplicate alternatives. The 12-13 kg addition outside the task list is correct under include-all. MSF/PIH online + PDF + French = one publisher (agree).
- **R4 Band edges: accept**, labelled as a drafter choice (same rule as round 12). The calculator shows exactly one MSF/PIH alternative per phase at every edge (see the runs). The other reading (round 13.5 kg up to 14) is not printed anywhere. A design of experiment would not help.
- **R5 Replace vs append for the round-12 pending-GAP warnings: REPLACE (as drafted).** The old text says "the calculator treats it as applying to adults too". After the gate that statement is false, and leaving it in `warnings` would mislead the offline AI. It was a process note, not a sourced warning. Every sourced part of it (the M5 definitions, the WHO 5.2.7.4 quote) is carried into the new text (checked), and the old text is archived word for word in field_notes. The include-all rule is met.
- **R6 Download link on an opened approved page (view only; the owner decides).** Allowing it fits the rule's purpose (no typed or edited URLs), under three conditions:
  - (i) the link appears verbatim in the fetched page;
  - (ii) its main domain is on approved_sites.txt (iris.who.int → who.int);
  - (iii) it is fetched exactly as shown, and redirects are followed only within the same main domain.
  - Risk: fetch-tool output is a model summary, so a URL in it could be altered. Condition (i) cannot be fully checked without raw text.
  - **This round it was not needed:** one targeted search (V6) returned the 2025 Module 4 handbook as a tbksp.who.int PDF with Table A4.1 in text. Searching first remains the safer route.

## Build-script findings (apply_patch; the merge script must use the hardened version)
I tested on temp copies (/tmp/vb13_mech.py):
- Refused correctly:
  - a string `expect` that does not match (item untouched);
  - a dict `expect` that does not match (item untouched);
  - an index out of range.
  - The declared-vs-changed check works.
- **B1** A negative index is accepted (`-1` edits the last item). Only the declared-path check caught it, and only by luck. Fix: require `0 <= index < len` and a real int.
- **B2** "sets keys not in expect" is reported, but the key is **still written** (there is no `continue`). Fix: `continue`.
- **B3** A scalar `set` has no `expect`. If the live value changed after drafting, `set` overwrites it silently: I tested a live max_age_years of 17.99, which was overwritten to 19.99 with no error. Fix: a `set_expect` per key; refuse if it is missing or does not match. For this patch: `"set_expect": {"max_age_years": null}` on patches 3–4.
- **B4** `expect` matching uses Python `==`, so `0`/`False` and `1`/`1.0` match (tested: `covers_outside_main` expect 0 matched live False). Fix: type-strict comparison.
- **B5** apply_patch returns a partly applied copy together with errs. The merge must **abort on any error** and never write that copy.
- Tested fix (it gives a result identical to the drafter's apply on this patch with set_expect added, and refuses B1–B4):
```python
def _same(a, b): return json.dumps(a, sort_keys=True) == json.dumps(b, sort_keys=True)
# in 'set':   if k not in p.get("set_expect", {}) or not _same(e.get(k, "<absent>"), p["set_expect"][k]): err; continue
# in set_items: if not isinstance(lst, list) or type(i) is not int or not 0 <= i < len(lst): err; continue
#   string: if not isinstance(item, str) or item != exp or "replace" not in si or "set" in si: err; continue
#   dict:   if not isinstance(item, dict) or "set" not in si or any(not _same(item.get(k, "<missing>"), v) for k, v in exp.items()): err; continue
#           if set(si["set"]) - set(exp): err; continue      # B2
# merge: if errs: abort, write nothing                          # B5
```
- **Archive (M3):** the old values of the 4 edited warnings are archived word for word. For the 6 dict-item edits (label, when, max_age_years, covers_outside_main), the field notes describe the change ("prefixed …", "None -> 19.99", "False -> True"). Each new value contains the old one exactly, so nothing is lost. But the drafter's claim that every edited item's old value is "copied word for word" does not hold for `label` and `when`. Fix: append `"old value verbatim: " + json.dumps(expect_dict)` to each item-edit field note.

## Calculator results (patched temp copy, HOMESTEAD_TOOLDATA=/tmp/vb13)
HRZE (intensive) and HR (continuation), generic indication, ages 15, 19, 19.99, 19.995, 20, 40 × weights 25, 26, 27, 28, 29, 29.9/29.99, 30, 31–34, 34.9/34.99, 35:
- **Under 20 (incl. 19.995), 25–<30 kg:** WHO main dose (2 adult HRZE / 2 adult HR); MSF/PIH row shown as an unranked alternative, applies True.
- **Under 20, 30–<35 kg:** MSF/PIH main 2 tablets; WHO "Child/adolescent table only" 3 tablets, applies True.
- **20 and 40, 30–<35 kg:** MSF/PIH main 2 tablets; WHO alternative applies **False**.
- **20 and 40, 25–<30 kg, generic indication:** error "None of the 5 vetted … entries … covers this person. Nearest: hrze_fdc_tb_intensive_30to34kg … Another vetted entry covers this age and weight; call again with indication set to its id" + `use_instead` [25to29]. **No dose on the first call** (patches 3–4 FIX).
- **Same people, second call with the id:** `main_dose_withheld` "Not covered above age 19.99 years (person is 20/40)", `sources_disagree_on_limit`, dose = MSF/PIH 2 EHZR + 1 H 100 (intensive) / 3 adult HR 75/150 (continuation). Every adult gets the MSF/PIH row and a clear reason **on that call**.
- **35 kg edge (all ages):** the 35to39 / 35to54 entries, as before.
- **C1 calculator fix (tested on a temp copy of tools/, 50 tests pass).** In `drug_dose`, after the "first entry that covers" loop:
```python
    if chosen is None:  # no main dose covers: prefer an entry whose covers_outside_main alternative does
        for e in matched:
            if _entry_refusal(e, age, weight, pregnant) != _PREG_ONLY_MSG and _alt_covers(e, age, weight, pregnant):
                chosen = e
                break
```
  With it, ages 20/40 at 25–29.99 kg get the 25to29 entry, `main_dose_withheld`, the disagree note and the MSF/PIH dose **on the first call**. Under-20 results are unchanged. This is a calculator code change: it needs the lead's sign-off and a regression test (adult 27 kg, generic indication → doses = MSF/PIH row).
- **Child entries**, ages 5/15/40, weights 12, 13.99, 14, 15, 15.99, 16, 17.99, 18, 21.99, 22, 22.99, 23, 24.99:
  - 12–13.99 → intensive 12-13 row only;
  - 14 → none (agrees with main);
  - 15–15.99 → continuation 15-21;
  - 16–17.99 → 16-17 + 15-21;
  - 18–21.99 → 18-22 + 15-21;
  - 22–22.99 → 18-22 + 22-29;
  - 23–24.99 → 23-29 + 22-29.
  - One alternative per phase at every edge, with no gaps or overlaps.

## Required merge changes
1. Use the hardened apply_patch (B1–B5); add `set_expect: {"max_age_years": null}` to patches 3–4.
2. M3: add verbatim old-value archive notes for the 6 dict-item edits.
3. Patches 3–4: apply C1 with a regression test, **or** (if C1 is not approved) reword the appended warning to: "With a generic indication the first call returns `use_instead` → call again with indication 'hrze_fdc_tb_intensive_25to29kg' / 'hr_fdc_tb_continuation_25to29kg'."
4. Patches 5–6: remove "dispersible" from the MSF/PIH alternatives' `fixed_dose` (→ "paediatric HZR 50/150/75 tablets"), strip the two writer-arithmetic notes and replace them with the number-free inference (R2), and add the V4 Table 8.6 quote/source to LETTERS.
5. Re-run validate, the declared-vs-changed check, the full tests (50) and the calculator grid above after the merge.

## Next round (leads, not used)
- **WHO Module 4 2025 handbook Table A4.1 is readable as text** (V6, tbksp.who.int accessible PDF, offset ≥1000000). The raw rows "HRZE 75/150/400/275 … 2 3 4 / 4 5" and "HR 75/150 … 2 3 4 / 4 5" run across 5 bands (25–<30, 30–<35, 35–<50, 50–<65, 65+). Read in order, 30–<35 kg would be 3 tablets: the same as WHO Table 5.7 and different from MSF/PIH's 2. The annex is titled "adults and children", so this would be an **adult-applicable WHO figure**. It could reverse the round-13 effect that adults at 25–<30 kg get only MSF/PIH, and adults at 30–<35 kg see WHO's 3 as not applying. It needs a clean cell-to-band read (not one I could get this round) before any number enters the table. This closes item 2's search problem without the R6 rule change.
- The child dispersible entries (3–25 kg, SHINE ages 0–16) have no age gate, so a 40-year-old at 16–24 kg gets the child entry. The drafter already flagged this.

## Weak points (possible inaccuracies)
- V3–V6 are fetch-tool summaries, not raw text. V3's cell list was produced by a prompt that named the columns.
- The adult definition (20+) rests on one WHO document. V1/V2 define only the adolescent range.
- That H = isoniazid and Z = pyrazinamide was taken from MSF drug-sheet titles in search results ("Isoniazid - Standard dose (H)", "Pyrazinamide (Z)"); those pages were not opened. R = rifampicin was opened (V5).
- C1 was tested only against the 50 existing tests and my grid, not against every medicine in the table that has several entries.
