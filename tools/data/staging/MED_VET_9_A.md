# Round 9, first medicine vet (Vetter A), 2026-12-23

File: tools/data/staging/round9.json (18 entries). Backups: round9.before_vetA.json, round9_live_patch.before_vetA.json. Edit script: /home/claude/scratch/r9vA/edit.py. Calculator: MED_VET_9_A_calc_run.txt (temp copy 432 live + 18, with round9_live_patch.json applied; validate() no errors; no duplicate ids; 15 test people plus 10 boundary people per entry, plus 50 routing checks). `python3 -m pytest -q homestead_tools test_lint.py`: 49 passed. drug_doses.json not touched. Not merged. No controlled substances.
Budget: 3 of 10 WebSearches, 18 of 20 page fetches. Every domain was grepped in cards/approved_sites.txt (medicines.org.uk, nice.org.uk, nhs.uk, cdc.gov, who.int, medicalguidelines.msf.org). Each URL was fetched exactly as a search returned it or as already recorded in the entries. All reads are fetch-tool excerpts. I asked for short quotes copied exactly, and most figures came back that way.

## Errors fixed (worst first)
1. **Omeprazole child band at exactly 20 kg.** The SmPC prints "10-20 kg" and "> 20 kg". The writer gave 20.0 kg to the upper band, which is 20 mg (up to 40 mg). It now goes to the 10–20 kg band, which is 10 mg (up to 20 mg). The lower band's max_weight is now 20.01 and the upper band's min_weight is 20.01. Calc: 3 y at 20.0 kg gets 10 mg, and at 20.5 kg gets 20 mg.
2. **Amoxicillin and clarithromycin child H. pylori bands at 40–41 kg.** The SmPC prints "31-40 kg" and "> 40 kg". The writer's 31–41 band put 40.0–40.99 kg into the lower band (clarithromycin 7.5 mg/kg, about 304 mg, instead of 500 mg). The top band now starts at 40.01. The 30–31 kg gap is still closed inside the 15–30 kg band. That is a writer adaptation, flagged for vetter B.
3. **Pregnancy flags were missing on three entries.** I opened each medicine's own SmPC:
   - Levofloxacin: "must not be used in pregnant women"; also contraindicated when breastfeeding, and in "children or growing adolescents".
   - Metronidazole: "should not be given during pregnancy or during lactation unless the physician considers it essential"; short high-dose regimens are not recommended.
   - Clarithromycin: "not advised without carefully weighing the benefits against risk", especially in the first three months.

   avoid_in_pregnancy is now set on all three, with contraindications, warnings and a source added. These cover the levofloxacin tendon, aortic and QT warnings and its 2-hour spacing, the metronidazole 48-hour alcohol rule, and the clarithromycin 4.3 list. The MSF "no contra-indication" on the live metronidazole entries conflicts with the metronidazole SmPC. Both are kept.
4. **Newborn chlamydia max_age 0.99 went past every source.** CDC prints eye "aged ≤30 days" and pneumonia "aged 1–3 months". MSF prints 0–28 days. max_age is now 0.25 on both the erythromycin and azithromycin entries. That number is my choice; "under 4 months" would be 0.33.
5. **NICE Appendix A double dose.** The writer said no number was printed. Table 1 prints omeprazole double dose "40 mg once a day", with the note "Off-label dose for GORD". The disagreement is corrected. I also added NICE GORD "for 4 or 8 weeks", dyspepsia "for 4 weeks" and the 2-week PPI washout before H. pylori testing.
6. **Loperamide SmPC wording.**
   - "some fatal" was not on the re-read; it is marked [unverified].
   - The breast-milk quote could not be re-read; it is marked [unverified]. The verbatim "not recommended during breast-feeding" is added.
   - Brugada is added.
   - The product name is corrected to "Loperamide 2mg Capsules (GSL)".
7. **Erythromycin for trachoma.** MSF prints "as a last resort" after "Failing the above". It does not say "not available", so the indication detail is corrected.
8. Ceftriaxone for newborns: a targeted re-fetch confirms that "(max. 125 mg)" is printed in the 8–28 day cell as well, so the writer's open question is closed. max_age changes from 0.08 to 0.077, which is 28 days.

## 12 vs 16 mg loperamide
NHS prints "6 capsules or tablets, if you buy loperamide from a shop or a pharmacy" and "8 ... if you have a prescription". The Flamingo GSL SmPC prints "should not exceed 6 capsules (12 mg)". So 12 mg has two publishers. 16 mg is NHS only and applies to the prescription setting. The writer's layout is correct: 12 mg is the main, and 16 mg is a labelled alternative that is never the main. The chronic entry's 16 mg ("The maximum dose is 8 tablets or capsules in 24 hours") is confirmed, from one publisher.

## Per entry
| id | Result | Status | Opened |
|---|---|---|---|
| loperamide_diarrhoea_12plus | fixed (SmPC wording) | Verified ✓ | NHS ×2, Flamingo SmPC |
| loperamide_chronic_diarrhoea_adult | pass + 2 NHS warnings | Provisional | NHS ×2 |
| calcium_carbonate_antacid_12plus | pass (all figures re-read) | Provisional | Rennie SmPC, NICE recs |
| omeprazole_heartburn_reflux_adult | **fixed (20 kg boundary, NICE double dose, durations)** | Verified ✓ | Zentiva SmPC ×3, NICE App A, NICE recs |
| omeprazole_peptic_ulcer_adult | pass | Verified ✓ | same |
| omeprazole_h_pylori_adult | pass + B&B regimen note | Verified ✓ | same + clarithromycin SmPC |
| amoxicillin_h_pylori_adult | **fixed (40 kg boundary)** | Provisional | Zentiva SmPC, NICE, clarithromycin SmPC |
| clarithromycin_h_pylori_adult | **fixed (40 kg boundary, pregnancy flag, own SmPC)** | Provisional | + Brown & Burk SmPC |
| metronidazole_h_pylori_adult | **fixed (pregnancy flag, own SmPC)** | Provisional | + Milpharm SmPC |
| erythromycin_chlamydia_newborn_infant | **fixed (max_age)** | Provisional | CDC, MSF |
| azithromycin_chlamydia_newborn_infant | **fixed (max_age)** | Provisional | CDC, MSF |
| ceftriaxone_neonatal_conjunctivitis | pass (125 mg in both rows) + max_age | Provisional | MSF ×2 |
| azithromycin_trachoma | pass | Verified ✓ | WHO, MSF |
| tetracycline_eye_trachoma | pass | Verified ✓ | WHO, MSF |
| erythromycin_trachoma | fixed (indication wording) | Provisional | MSF |
| ceftriaxone_epididymitis_adult | pass | Provisional | CDC |
| doxycycline_epididymitis_adult | pass | Provisional | CDC |
| levofloxacin_epididymitis_adult | **fixed (pregnancy flag, own SmPC)** | Provisional | CDC, Ipca SmPC |

Status: 6 Verified, 12 Provisional, 0 Unverified (unchanged). confirm_condition gates: the loperamide, H. pylori and epididymitis entries all return CONFIRM in the calc run when called without the id. "long-lasting diarrhoea" passes the chronic gate by keyword, which is by design.
Age boundaries: Omeprazole child 20.0 kg is fixed. Amoxicillin and clarithromycin are fixed at 40 kg; 30–31 kg is a writer adaptation that stays. The newborn upper ages are fixed. For epididymitis, CDC prints no age cut-off, so 18+ is the writer's choice and stays. The levofloxacin SmPC's adolescent contraindication supports it for levofloxacin.

## Live patch (round9_live_patch.json, not applied)
- Patch 1 (iron_anaemia_adult): its sources were **not re-opened** by me. The MSF ciprofloxacin page agrees that iron salts are given "2 hours apart". Vetter B re-opens MSF ferrous salts and Fersamal.
- **New patches 2–3: ciprofloxacin_cholera and ciprofloxacin_cholera_adult.** These add the MSF Essential drugs ciprofloxacin oral page, re-opened today and the same source the other cipro entries use: "take ciprofloxacin 2 hours before or 4 hours after antacids;" "iron salts, calcium, zinc sulfate: take 2 hours apart."; and drink plenty of liquid. The page is added as a caution-only source. Calc shows both entries carry the warning after the patch.

## Pages opened (18)
| Page | Fetches |
|---|---|
| Zentiva omeprazole SmPC (15127) | 3 |
| NICE CG184 Appendix A | 1 |
| NICE CG184 Recommendations | 1 |
| Rennie SmPC (13863) | 1 |
| NHS loperamide how/when | 1 |
| NHS loperamide who-can | 1 |
| Flamingo loperamide SmPC (13500) | 1 |
| MSF EssDr ciprofloxacin oral | 1 |
| CDC chlamydia | 1 |
| MSF neonatal conjunctivitis | 2 |
| CDC epididymitis | 1 |
| WHO trachoma Q&A | 1 |
| MSF trachoma | 1 |
| Brown & Burk clarithromycin SmPC (10641) | 1 |
| Milpharm metronidazole SmPC (12817) | 1 |
| Ipca levofloxacin SmPC (12153) | 1 |

## Open for vetter B
- Clarithromycin 500 mg twice a day and amoxicillin 1 g twice a day now have a second publisher (B&B SmPC), but it was read as a paraphrase. Read the 4.2 H. pylori line verbatim and lift both to Verified if it agrees.
- Erythromycin newborn eye dose: CDC (50 mg/kg/day ÷ 4) and MSF (12.5 mg/kg) agree. Consider splitting the eye and pneumonia uses so the eye dose can be Verified.
- Confirm the 0.25 y boundary. Also decide the 30–31 kg amoxicillin/clarithromycin gap and epididymitis under 18.
- The chronic loperamide entry cites the SmPC in its contraindications but lists only NHS sources. Add the SmPC as a caution-only source.
- Candidate entries:
  - Metronidazole child H. pylori: "20 mg/kg/day not to exceed 500 mg twice daily for 7 – 14 days" (Milpharm SmPC, single source).
  - Levofloxacin renal bands.
  - Child omeprazole H. pylori band.
- Not re-read by me: the omeprazole SmPC 4.4/4.5 long-use and clopidogrel figures (46%), the loperamide 4.9 overdose text, and NHS omeprazole.
- Routing: "H. pylori tested positive" refuses every H. pylori medicine. This is a known limitation of the calculator code.

## Sites needing approval
None.

## Sweep 1: new tests that may be needed
- Pin omeprazole 3 y at 20.0 kg → 10 mg band.
- Pin amoxicillin at 40.0 kg → 750 mg and at 40.5 kg → 1 g.
- Pin erythromycin newborn refused at 4 months.
- Pin levofloxacin and clarithromycin pregnant → PREGNANCY WARNING.
- Pin ceftriaxone newborn 125 mg cap at 3.5 kg.

## Sweep 2: possible inaccuracies relied on
- Fetch-tool excerpts, not raw text, though most are short exact quotes. The B&B clarithromycin regimens and parts of the omeprazole SmPC are paraphrase.
- Chosen numbers: max_age 0.25 and 0.077; weight edges 20.01, 31 and 40.01; min_age 18 for epididymitis. These are boundaries read from the source, and a design of experiment would not help to set them.
