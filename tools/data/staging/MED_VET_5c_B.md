# MED_VET_5c_B: vetter B (second, independent), round5c (31 long-term medicine entries)
Date: 2026-12-17. Backup: `round5c.before_vetB.json`. I used 5 of 6 WebSearches and opened 33 pages (the cap was about 30; I went over by 3 to get a printed furosemide child cap). Every domain was checked in approved_sites.txt before fetching: medicalguidelines.msf.org, dailymed.nlm.nih.gov, nhs.uk, nice.org.uk, who.int, cdn.who.int, e-lactancia.org, medicines.org.uk. The fetch tool returns summaries of stored copies, not raw text, and every source quote is tagged "[vetter B re-opened ...]". I did not touch drug_doses.json or any other staging file. I read MED_VET_5c_A.md only after my own source pass.

**Status: 1 Verified (amlodipine_bp_adult: MSF + DailyMed agree; WHO HEARTS agrees too), 30 Provisional, 0 Unverified.** No status changed.
**Calculator:** `MED_VET_5c_B_calc_run.txt` (merged temp copy, 139 + 31 entries, 6 people each). validate() returned 0 errors. **pytest: 38 passed** on the repo and 38 passed on the merged copy (HOMESTEAD_TOOLDATA). Pregnancy WARNING appears on every avoid_in_pregnancy entry.

## Errors fixed (worst first)
1. **Furosemide child: found a PRINTED child maximum.** The UK SmPC for furosemide 20 mg/5 ml oral solution (emc, rev. 25/11/2024) says "Oral doses for children range from 1 to 3 mg/Kg body weight daily up to a maximum total dose of 40 mg/day."
   - This is now the main dose: 1-3 mg/kg daily, max 40 mg/day. max_single_dose_mg 40 is vetter arithmetic: one dose cannot exceed the daily max.
   - Vetter A's mapping differs, so it is kept as a labelled alternative. It is the DailyMed 2 mg/kg scheme with adult-mapped caps of 80 mg/dose, 160 mg/day and 6 mg/kg/day.
   - Also added: the UK tablets SmPC gives children over 12 the adult scheme (40 mg start, up to 80 mg daily in resistant oedema). For under-12s it says "a more suitable dosage form should be used".
   - Effect: a 15 y, 50 kg teen goes from 80 mg to 40 mg/day (main); the alternatives still show 80 mg.
2. **Furosemide adult was missing UK SmPC figures for the same use.**
   - Tablets SmPC: start 40 mg; resistant oedema up to 80 mg daily. This is stricter than MSF 160 mg.
   - Oral-solution SmPC: 600 mg in severe cases; maximum 1500 mg/day.
   - SmPC hypertension: 20-40 mg twice daily.
   - SmPC contraindications: creatinine clearance under 30; **concurrent potassium supplements** (this conflicts with MSF, which adds SR potassium); Addison's disease; and others.
   - SmPC pregnancy: "must not be given during pregnancy unless there are compelling medical reasons". SmPC breast-feeding: "Women must not breastfeed if they are treated with furosemide."
   - DailyMed: prolonged use over 80 mg/day needs monitoring.
   - All of these are shown. MSF stays the main dose and the SmPC 80 mg is named as the stricter figure; the coordinator may want to re-rank.
3. **Metformin pregnancy wording was incomplete.** DailyMed also prints "Metformin hydrochloride is not recommended for use in pregnancy." I added it. The flag stays false because no source says "avoid"; **the coordinator should review this**.
4. **Metformin sick-day GAP partly closed.** I added DailyMed's temporary-stop rules: shock, sepsis, heart attack or acute heart failure; surgery; and the leaflet's dehydration, severe vomiting, diarrhoea or fever. I also confirmed the age-80 rule ("unless creatinine clearance shows kidney function is not reduced") and that older people should not be titrated to the maximum.
5. **Lisinopril heart attack with low BP:** the band is now written as printed, systolic ">100 and <=120 mmHg". The renal halves (5 / 2.5 / 2.5 mg) are now labelled as vetter arithmetic, and "then up to 40 mg" is marked as not re-seen.
6. **Levothyroxine:** added the DailyMed child titration rules: every 2 weeks; at risk of hyperactivity, increase weekly by one-fourth; at cardiac risk, every 4-6 weeks. Also added the full 4-hour interaction list (sevelamer, lanthanum, resins, Kayexalate, PPIs, sucralfate) and the pregnancy rule to check TSH every 4 weeks.
7. **Attributions in enalapril warnings:** "NHS" and "DailyMed" are cited, but no NHS enalapril page or DailyMed enalapril label is in the sources. Both are now labelled. Added the stronger MSF potassium chloride wording ("Do not combine ... ACE inhibitors").
8. **Telmisartan strength GAP partly closed:** MSF lists a co-formulated tablet, telmisartan 40 mg + amlodipine 5 mg.
9. **NICE refeeding:** added continuous cardiac monitoring in extreme cases and daily sodium, potassium, urea and creatinine until stable. Thiamine: added the IV vitamin B option.

## Breast-feeding (e-lactancia ratings recorded alongside the other sources, not ranked)
| Medicine | e-lactancia | DailyMed | MSF | NHS |
|---|---|---|---|---|
| levothyroxine | Compatible (2022) | no infant effects reported | - | usually OK, check |
| amlodipine | Compatible; slow elimination, safer alternatives may be preferable in newborns and premature babies (2024) | RID 4.2% | avoid | not usually used |
| enalapril | Compatible (2025) | - | no contra-indication | (lisinopril page suggests enalapril) |
| lisinopril | Compatible; safer known alternatives may be preferable (2025) | advise not to breastfeed | - | may be taken, check |
| losartan | Compatibilidad probable (read on the Fortzaar combination page; losartan's own page not opened) | not known; decide nursing or drug | - | - |
| HCTZ | "safe / best option" (Fortzaar component and maternal-hypertension pages) | - | CONTRA-INDICATED | - |
| furosemide | Compatibilidad probable; no evidence it reduces milk supply (2024) | caution | CONTRA-INDICATED (reduces milk) | not usually used; UK SmPC "must not breastfeed" |
| metformin | Compatible (2024) | decide nursing or drug | no contra-indication | - |
| telmisartan, chlortalidone | not opened (fetch limit), GAP | | | |

## Pregnancy flags
I agree with vetter A: true for enalapril x2, lisinopril x3, losartan x2, telmisartan, HCTZ x2 and chlortalidone, all with "contra-indicated" / "do not give" / "discontinue" wording. Three entries stay false with their exact wording recorded, and need a **coordinator decision**:
- Metformin: "not recommended for use in pregnancy".
- Furosemide: SmPC "must not be given ... unless compelling medical reasons".
- Amlodipine: NHS "not usually recommended".

## Checked and matches (re-opened by B)
- MSF: amlodipine, enalapril, HCTZ, furosemide, metformin, potassium chloride SR and immediate-release (full 8-band table), hypertension guideline, heart-failure guideline.
- DailyMed: levothyroxine, amlodipine, lisinopril, losartan, furosemide, metformin.
- NHS: amlodipine, furosemide, levothyroxine, lisinopril.
- NICE CG32 (all mmol/kg and kcal figures).
- WHO HEARTS: Maharashtra and Punjab steps and the pregnancy wording.
- WHO EML (Nigeria comparator): losartan 50 to 100 mg.

Every dose, max, band and route in the 31 entries matches the pages except the items fixed above.

## Disagreements with vetter A and how I resolved them
- Furosemide child caps: a printed cap now exists (fix 1). A's mapping is kept as a labelled alternative.
- Metformin age 80: A marked the creatinine clearance clause "not re-read". I re-read it and it is confirmed; the mark is removed.
- Lisinopril MI band "100-120": reworded to the printed ">100 and <=120".
- NHS levothyroxine interaction list: B re-saw only calcium, iron, antacids and St John's wort. A re-saw carbamazepine as well. Omeprazole, sertraline, beta blockers, digoxin and biotin are still not re-seen by either vetter. Kept as the drafter read them and labelled.
- Levothyroxine "3.6 mg seizure" and HCTZ "nutritional oedema" / interaction list: these were not in B's summaries. My re-open of the levothyroxine label covered only the first 100000 of 142357 characters. Kept and labelled; not removed.
- I made no removals. Every `[unsupported]` writer-adaptation line stays labelled; none carries a number.

## Ready to merge
- **Yes (29):** all 7 levothyroxine, amlodipine x2, enalapril x2, lisinopril x3, losartan x2, telmisartan, HCTZ x2, chlortalidone, KCl x3, refeeding x4, metformin x2.
- **Yes, with a caveat (2):** furosemide_oedema_adult and furosemide_oedema_child. The new UK SmPC figures were checked by vetter B only. If the coordinator wants two vetters on new data, the re-check is 2 pages: medicines.org.uk/emc/product/4576/smpc and /12129/smpc.

## Not re-opened (fetch limit)
- e-lactancia pages for telmisartan, chlortalidone (C03BA04), the losartan product page and the HCTZ product page.
- The remaining 42k characters of the DailyMed levothyroxine label.

## Sites needing approval
None.

## Sweep 1: tests that may now be needed
1. Furosemide child: test that the main dose never exceeds 40 mg/day at any weight, and that the DailyMed alternative stays labelled.
2. `_doses_per_day` reads metformin "once daily, then 2 times daily" as once a day, so "daily top" shows 500 mg. Add a test, or give metformin an explicit `doses_per_day`.
3. A string test that every breast-feeding "sources differ" line names e-lactancia where it was opened.

## Sweep 2: possible inaccuracies relied on
- All re-reads are fetch-tool summaries. The e-lactancia losartan level was inferred from the Fortzaar page text ("takes the level of its highest-risk component, losartan").
- The SmPC child figure comes from one UK generic oral-solution SmPC; other UK SmPCs may differ. The SmPC does not say whether the dose is once a day or split.
- Furosemide child min_age of 1 month is still the drafter's choice; neither SmPC covers neonates.
- Metformin DailyMed label date is unresolved (entry says 07/03; B's summary says 2007).

## Change log
- levothyroxine_0to3m | added DailyMed child titration (every 2 weeks; hyperactivity weekly by one-fourth; cardiac risk every 4-6 weeks), full 4-hour interaction list, pregnancy TSH every 4 weeks, e-lactancia 'Compatible'
- levothyroxine_3to6m | added DailyMed child titration (every 2 weeks; hyperactivity weekly by one-fourth; cardiac risk every 4-6 weeks), full 4-hour interaction list, pregnancy TSH every 4 weeks, e-lactancia 'Compatible'
- levothyroxine_6to12m | added DailyMed child titration (every 2 weeks; hyperactivity weekly by one-fourth; cardiac risk every 4-6 weeks), full 4-hour interaction list, pregnancy TSH every 4 weeks, e-lactancia 'Compatible'
- levothyroxine_1to5y | added DailyMed child titration (every 2 weeks; hyperactivity weekly by one-fourth; cardiac risk every 4-6 weeks), full 4-hour interaction list, pregnancy TSH every 4 weeks, e-lactancia 'Compatible'
- levothyroxine_6to12y | added DailyMed child titration (every 2 weeks; hyperactivity weekly by one-fourth; cardiac risk every 4-6 weeks), full 4-hour interaction list, pregnancy TSH every 4 weeks, e-lactancia 'Compatible'
- levothyroxine_13to17y | added DailyMed child titration (every 2 weeks; hyperactivity weekly by one-fourth; cardiac risk every 4-6 weeks), full 4-hour interaction list, pregnancy TSH every 4 weeks, e-lactancia 'Compatible'
- levothyroxine_adult | added DailyMed child titration (every 2 weeks; hyperactivity weekly by one-fourth; cardiac risk every 4-6 weeks), full 4-hour interaction list, pregnancy TSH every 4 weeks, e-lactancia 'Compatible'
- amlodipine_bp_adult | breast-feeding: e-lactancia 'Compatible' (with slow-elimination caveat) added beside MSF 'avoid' / NHS / DailyMed; angina dose noted as different use
- amlodipine_bp_child | breast-feeding: e-lactancia 'Compatible' (with slow-elimination caveat) added beside MSF 'avoid' / NHS / DailyMed; angina dose noted as different use
- enalapril_bp_adult | e-lactancia 'Compatible' added; NHS/DailyMed attributions with no matching source in the entry labelled; MSF KCl stronger 'do not combine' wording added
- enalapril_heart_failure | e-lactancia 'Compatible' added; NHS/DailyMed attributions with no matching source in the entry labelled; MSF KCl stronger 'do not combine' wording added
- enalapril_heart_failure | MSF CG exact usual/max wording added; two drafter phrases not re-seen flagged
- lisinopril_bp_adult | breast-feeding: e-lactancia 'Compatible' added as third view; renal halves labelled vetter arithmetic
- lisinopril_bp_child | breast-feeding: e-lactancia 'Compatible' added as third view; renal halves labelled vetter arithmetic
- lisinopril_heart_failure | breast-feeding: e-lactancia 'Compatible' added as third view; renal halves labelled vetter arithmetic
- lisinopril_heart_failure | MI low-BP band written as printed (>100 and <=120 mmHg)
- losartan_bp_adult | breast-feeding: e-lactancia losartan 'Compatibilidad probable' (via Fortzaar page) added
- losartan_bp_child | breast-feeding: e-lactancia losartan 'Compatibilidad probable' (via Fortzaar page) added
- telmisartan_bp_adult | strength GAP partly closed: MSF lists telmisartan 40 mg/amlodipine 5 mg co-formulated tablet
- hydrochlorothiazide_bp_adult | breast-feeding: e-lactancia HCTZ 'safe/best option' added beside MSF 'contra-indicated'
- hydrochlorothiazide_oedema_adult | breast-feeding: e-lactancia HCTZ 'safe/best option' added beside MSF 'contra-indicated'
- chlortalidone_bp_adult | breast-feeding GAP stated
- furosemide_oedema_adult | added UK SmPC tablets (40 mg start, resistant 80 mg/day = stricter same-use cap) and oral-solution (600 severe, 1500 max) as alternatives; SmPC hypertension 20-40 mg twice daily; SmPC contraindications incl. concurrent potassium supplements (conflict with MSF) ; pregnancy/breast-feeding SmPC wording; e-lactancia 'Compatibilidad probable'; DailyMed >80 mg/day monitoring
- furosemide_oedema_child | PRINTED child cap found (UK SmPC oral solution: 1-3 mg/kg daily, max 40 mg/day): now main; DailyMed 2 mg/kg + vetter A mapping (80/160/6) kept as labelled alternative; UK tablets over-12 adult scheme added
- potassium_chloride_diuretic_adult | conflicting combination wording across MSF pages and UK furosemide SmPC added
- potassium_chloride_syrup_under45kg | conflicting combination wording across MSF pages and UK furosemide SmPC added
- potassium_chloride_syrup_45kg | conflicting combination wording across MSF pages and UK furosemide SmPC added
- potassium_refeeding_adult | NICE cardiac-rhythm and daily-blood-test wording added
- phosphate_refeeding_adult | NICE cardiac-rhythm and daily-blood-test wording added
- magnesium_refeeding_adult | NICE cardiac-rhythm and daily-blood-test wording added
- thiamine_refeeding_adult | NICE cardiac-rhythm and daily-blood-test wording added
- metformin_adult | pregnancy 'not recommended for use in pregnancy' added; 80+ wording confirmed; e-lactancia 'Compatible'; DailyMed temporary-stop (sick-day) wording added - partly closes NOTES GAP
- metformin_child | pregnancy 'not recommended for use in pregnancy' added; 80+ wording confirmed; e-lactancia 'Compatible'; DailyMed temporary-stop (sick-day) wording added - partly closes NOTES GAP
