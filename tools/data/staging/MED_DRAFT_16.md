# Medicine round 16 — drafter (2026-12-24): TB prevention with HR 75/150, 3 months daily ("3HR")

STAGING ONLY. Nothing merged; drug_doses.json untouched (sha256 e4b3a638180b8d89 before and after). Two independent vetters needed.

Files: `round16.json` (4 new entries), `round16_build.py` (`--validate-only`: no errors, exit 0; stored JSON = built entries; live hash asserted), this file. pytest: 74 passed.

**Web:** 3 searches, 9 fetches (budget 6 / 10). Domains grepped before each fetch: who.int (line 340; extranet.who.int and tbksp.who.int are subdomains), cdc.gov (line 48). Every URL fetched exactly as a search returned it. No query-string PDFs, no redirects, no curl, no mirrors. All reads are fetch-tool summaries with short quotes.

## Rows read (twice per sheet)
- **TB068 part 4 v2** (Lupin, July 2025), 2 fetches. **TB085 part 4 "WHO-recomm"** (Sept 2025), 2 fetches. All four reads agree.
- Prevention, 4.2: "For prevention of tuberculosis in persons considered at risk, [TB068 trade name] is taken alone once daily for 3 months." "Doses are the same as those for treatment, above." The prevention text does not restate the <25 kg row; the same table covers both.
- Table: "Less than 25 kg" | "An alternative formulation should be used to supply the appropriate dose"; "25 to less than 30 kg" 150/300 mg, 2; "30 to less than 35 kg" 225/450 mg, 3; "35 to less than 65 kg" 300/600 mg, 4; "65 kg and over" 375/750 mg, 5. **These are the same bands as treatment.**
- 4.1: "patients weighing 25 kg or over"; TB085 "It is also indicated for the prevention of tuberculosis in persons at risk."
- "Rule out active TB": **not printed on either sheet** (asked in both reads).
- The 4.3 contraindications, 4.4 (liver, alcohol, pyridoxine), 4.5 (contraceptives) and 4.6 (pregnancy, breastfeeding) were read and are carried as printed or as labelled paraphrase.

## Entries drafted (4, all Provisional)
| id | band | tablets once daily (mg H/R) |
|---|---|---|
| hr_fdc_tb_prevention_3hr_25to29kg | 25 to <30 kg | 2 (150/300) |
| hr_fdc_tb_prevention_3hr_30to34kg | 30 to <35 kg | 3 (225/450) |
| hr_fdc_tb_prevention_3hr_35to64kg | 35 to <65 kg | 4 (300/600) |
| hr_fdc_tb_prevention_3hr_65kg | 65 kg and over | 5 (375/750) |

- The name `HR fixed-dose combination` and its alternative names are copied from the live HR entries. Main use: "TB prevention (tuberculosis preventive therapy 3HR; latent TB infection; only once active TB ruled out)".
- **Confirm question (active TB ruled out):** uses WHO TPT handbook wording, "TB disease should be excluded with all available tools before TPT is initiated", plus "once TB disease has been reliably ruled out according to a national protocol". It adds CDC's "acquired drug resistance if TB disease is not adequately excluded". It says the WHO-PQ sheets do not print this. Because the rule is sourced, it is **not** an inference. Keywords: "active tb ruled out", "active tb excluded", "tb disease ruled out", "tb disease excluded".
- **Duration:** 3 months, as printed, from WHO-PQ and CDC ("3 mos", "Daily", 90 doses).
- **Adult use:** a labelled inference, as in round 15: the sheets print 25 kg+ with no age limit, and the companion HRZE sheets TB070/TB090 say "adults and children". TB070 was not re-opened; its quote is copied from the live round-15 read and labelled that way. No age limits; newborn_ok false.
- **Pregnancy/breastfeeding:** use allowed as printed (TB085 "may be used during pregnancy, including for prophylaxis"). avoid_in_pregnancy is not set.
- **Under 25 kg:** refused. The calculator answers "None of the 4 ... covers this person" and returns seek_help[0], which carries the sheet's "alternative formulation" wording plus the WHO handbook's R/H 75/50 mention (no dose read, GAP).
- **Calculator smoke checks** (temp copy):
  - "TB prevention" returns the confirm question; adding the keyword returns the band dose. The id also works.
  - 24.99 kg is refused.
  - With pregnant=True the dose is shown.
  - "tuberculosis", "tuberculosis treatment" and no indication all return `choose`, never a prevention dose.
  - "tuberculosis continuation phase" is unchanged (55kg entry).
  - The alternative name "RH" works.

## Second source and conflicts
- **CDC/NTCA 2020, MMWR RR 69(1) Table 4** (independent, read twice):
  - 3HR is listed as Preferred: daily for 3 months, 90 doses.
  - Adults: isoniazid 5 mg/kg (300 mg max) + rifampin 10 mg/kg (600 mg max).
  - Children: isoniazid 10–20 mg/kg (300 max; AAP footnote says 10–15 mg/kg daily) + rifampin 15–20 mg/kg (600 max). Children's age is not defined.
  - CDC prints mg/kg, **not tablet counts**, so it does not confirm the band counts and status stays Provisional. It is kept as a text alternative (covers_outside_main false) on all 4 entries and is not converted into tablets.
- **Conflict at 65 kg and over (same use, same quantity):** WHO-PQ gives 375/750 mg a day; the CDC maxima are 300/600 mg, which is **stricter**. The drafter kept WHO-PQ as main, because CDC prints no tablet count and a swap would mix sources. The stricter figure is shown in both the warning and the disagreement. **Lead/vetters decide.** At 35 to <65 kg, WHO-PQ 300/600 equals the CDC maxima; this is noted.
- **WHO TPT handbook** (tbksp node 1271; same publisher as WHO-PQ, so it does not count toward Verified):
  - For adults, "3HP may be the preferred option" because the hepatotoxicity risk of 3HR is "expected to be as high as with 6H or 9H". CDC calls 3HR Preferred. Both are kept and neither is ranked.
  - Children: 3HR is an option "among children of all ages".
  - Its 3HR dosing table is an image and was not read (GAP).
- **CDC pregnancy:** none printed.

## Not drafted, and why
- **Under-25 kg 3HR dose (R/H 75/50 child tablet):** no dose read (the handbook table is an image). GAP.
- **3HP (rifapentine) and the other TPT regimens (6H/9H/1HP/4R):** outside the brief. 3HP is named in a warning as a GAP.
- **CDC single-drug 3HR entries** (isoniazid and rifampin by mg/kg): not asked for. A candidate for a later round.
- **The full WHO-PQ 4.5 interaction table:** only the contraceptive rows were read. GAP.
- **The symptom screen** (cough, fever, sweats, weight loss) in seek_help is drafter wording and is labelled as such. Vetters may want to source it.

## Sweeps
- **New tests for the merge:**
  - confirm gate on "TB prevention";
  - keyword call per band at 25 / 29.99 / 30 / 34.99 / 35 / 64.99 / 65 kg;
  - refusal at 24.99 kg naming the "alternative formulation";
  - "tuberculosis treatment" never yields a prevention dose;
  - continuation calls unchanged.
- **Possible inaccuracies:**
  - Everything was read through fetch-tool summaries.
  - The 4.3 lists are paraphrases.
  - TB085 is WHO template text, so the "two sheets" confirm the read, not the fact.
  - The TB070 quote was not re-opened.
  - The CDC "children" age is undefined.
  - Calling the CDC maxima "stricter" compares a maximum with a band dose.

## MERGED (2026-12-24, merger)
- `round16_merge.py` → `round16_final.json` → `drug_doses.json` (482 → 486; backup `drug_doses.before_16merge.json`). Schema-valid, no id clashes. All 4 **Provisional**.
- **Applied:** vetter A C1–C8 on all 4 and M1–M3 on 65 kg; vetter B changes 1–8 and R1–R4 (Canada Ch. 6/Ch. 9, NICE NG33, WHO handbook 6.1 and Module 5 lines; avoid_in_pregnancy true, every view kept, Canada's isoniazid sentence applied to 3HR labelled inference). A/B overlaps edited once each (liver, contraception, pregnancy, breastfeeding, disagreements). New source: WHO handbook section 3 (node 632, vetter A).
- **Lead rulings:** 65 kg+ main = isoniazid 300 mg + rifampicin 600 mg once daily (CDC/Canada, stricter, printed mg only, no tablet equivalent); WHO-PQ 5 tablets (375/750 mg) = alternative_doses[0]. Other bands: WHO-PQ main, CDC/Canada mg/kg unranked with a number-free note.
- **Not as written by B:** the CDC/Canada alternative is KEPT on the 65 kg entry (it carries the CDC child mg/kg row; owner rule: never drop a sourced figure). B's shortened URLs were replaced by the URLs WebSearch returned for the same pages (NICE: `.../tuberculosis-pdf-1837390683589`).
- **Calculator (calc_safety.py):** (i) `confirm_condition.excluded_if_any_word` (treat/treatment/treating/treated/continuation/intensive) drops these entries from matching; "preventive/prevention treatment|therapy" counts as prevention. `requires_any_word` (prevention/preventive/preventative/prophylaxis/prophylactic/tpt/latent) is needed to confirm. (ii) Negation guard on every gated entry. Confirm question now says "call again with 'TB prevention, active TB ruled out'" (merger wording, needed by fix i).
- Grid and before/after diff: `round16_merge_calc_run.txt`. pytest 81 passed.
- **Open:** copying the prevention use string from a `choose` reply still confirms (the use text contains the keyword) — lead to decide; owner policy on a tablet equivalent at 65 kg+; owner policy on ruling out active TB with no x-ray (vetter B); 'TPT, active TB ruled out' returns an error (TPT not in the use words; fails safe).
