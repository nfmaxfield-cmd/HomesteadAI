# Dose-table round 7: drafter notes (2026-12-23)

Output: tools/data/staging/round7.json (25 entries, built by round7_build.py). Calculator run on a merged temp copy (live 372 + 25 = 397): round7_calc_run.txt. Structure validator: no errors. `pytest -q homestead_tools`: 38 passed (live table and merged copy). The live drug_doses.json was not touched.
Budget used: 12 WebSearches and 24 page fetches (2 were refused by a browser check on ncbi).

## Entries (all Provisional: 25 of 25)
| Group | ids | Sources |
|---|---|---|
| TB single drugs | isoniazid_tb_child_under30kg, isoniazid_tb_30kg_adult, rifampicin_tb_child_under30kg, rifampicin_tb_30kg_adult, pyrazinamide_tb_child_under30kg, pyrazinamide_tb_30kg_adult, ethambutol_tb | MSF/PIH TB guide 2025 (Appendix 10, Table 9.1, 9.4.1) |
| TB fixed-dose tablets, 30 kg and over | hrze_fdc_tb_intensive_30to34kg / _35to39kg / _40to54kg / _55kg; hr_fdc_tb_continuation_30to34kg / _35to54kg / _55kg | MSF/PIH Appendix 13 (PDF and online page; one publisher) |
| TB in late pregnancy | vitamin_k_rifampicin_late_pregnancy (pregnancy_only) | MSF/PIH 9.4.1 |
| Fluconazole | fluconazole_thrush_child (newborn alternatives at 72 h / 48 h intervals, covers_outside_main), fluconazole_thrush_adult, fluconazole_vaginal_candidiasis_adult, fluconazole_cryptococcal_child, fluconazole_cryptococcal_adult (all avoid_in_pregnancy) | MSF Essential drugs; Genus SmPC (emc) |
| Nifedipine | nifedipine_severe_hypertension_pregnancy (pregnancy_only) | UIHC (adapted from ACOG); NSW Health RHW CLIN112 |
| Vitamin K1, rat poison | vitamin_k_rodenticide_child, vitamin_k_rodenticide_adult | US EPA RMPP ch.18; Quebec poison centre antidote guide |
| Vitamin B12 | hydroxocobalamin_b12_deficiency_adult (IM), cyanocobalamin_b12_diet_adult (oral) | NHS South West London IMOC |

Why nothing is Verified: the TB entries are from one publisher. The fluconazole, nifedipine and vitamin K entries each have two publishers, but their doses differ. B12 has one source. fluconazole_vaginal_candidiasis_adult could become Verified: both sources print 150 mg once. But the SmPC row was read with an unclear table layout, and MSF gives the dose only as a remark.

## Not drafted, already live
- Hepatitis A post-exposure: hepatitis_a_vaccine_pep and hepatitis_a_immune_globulin_pep are live.
- Itraconazole: itraconazole_scalp_ringworm(_adult) is live.
- Pyridoxine with isoniazid: pyridoxine_isoniazid_prevention and pyridoxine_isoniazid_neuropathy are live. The TB warnings point to them.

## Gaps (no approved page printed the numbers)
1. **TB child fixed-dose tablets under 30 kg.** MSF Appendix 13 came back garbled in both reads (column layout scrambled). WHO TB KSP Table 5.7 is an image. The ncbi copy (NBK613096) was blocked by a browser check. The child single-drug mg/kg entries cover these children.
2. **TB newborns.** The opened appendix prints no newborn line, so the calculator refuses newborns.
3. **Open-fracture and war-wound antibiotic prophylaxis.** No doses were printed on any approved page I opened:
   - The TCCC Change 25-1 abstract (usuhs.edu) names only the drugs: cefadroxil or cephalexin by mouth, ceftriaxone by injection.
   - The 2011 TCCC PDF (unt.edu archive) was empty.
   - The ICRC War Surgery vol. 1 text is cut off before Annex 13.A (p.266).
   - WHO Emergency Surgical Care in Disaster Situations says only "Penicillin and metronidazole provide good coverage" and "Continue therapeutic doses of antibiotics for 5–7 days", with no doses.
   - The MSF simple-wound page has no antibiotic doses.
   - Sites logged for approval below.
4. **Peritonitis without a surgeon** and **deep hook or puncture wounds.** No page opened. The live MSF septic-abortion source says only "peritonitis: treat for 10 days".
5. **Riboflavin deficiency.** No page opened (budget).
6. **Vitamin B12 for children.** No child dose on the NHS page.
7. **ORS for heat illness, and the IMCI Plan A age-band amendment for ors_plan_a_no_dehydration.** No page opened (budget). The live entry already carries MSF's "under 2 / 2-10 / over 10" bands as an alternative. The WHO IMCI "under 2 / 2 years and over" wording is still unread.
8. **Salbutamol for crush hyperkalaemia.** Not searched (budget).
9. **Nifedipine from WHO, NICE or MSF.** NICE NG133 prints no dose. MSF ONC 4.5 does not mention nifedipine (opened).

## Conflicts (all shown in the entries, none dropped)
- **Fluconazole for thrush.** MSF: child 3–6 mg/kg, max 200 mg; adult 50–200 mg, max 400 mg. SmPC: child 6 mg/kg on day 1, then 3 mg/kg, max 400 mg; adult 200–400 mg on day 1, then 100–200 mg. Both are for the same use, and MSF's child cap is the lower one.
- **Fluconazole for cryptococcal meningitis.** MSF: adult 1200 mg, then 800 mg (tied to amphotericin B / flucytosine). SmPC: 400 mg, then 200–400 mg (up to 800 mg). Child: MSF 12 mg/kg (max 800 mg); SmPC 6–12 mg/kg (max 400 mg). The SmPC child cap is the lower one for the same use.
- **Nifedipine.** UIHC/ACOG: 10 mg, then 20 mg, then 20 mg, 20 minutes apart. NSW: 10–20 mg, repeated after 45 minutes, max 40 mg. The two also set different BP targets. Neither is ranked.
- **Vitamin K1 for rat poison.** EPA adult: 10–50 mg 2–4 times a day, and 100–400 mg at first for superwarfarins. Quebec: 2.5–10 mg by mouth; "up to 125 mg/day" has been reported, and "At least 100 mg" over 24 h for a 70 kg person (the context of that line was unclear in the fetch). EPA child: 0.4 mg/kg or 5–10 mg. Quebec child: 1–5 mg. At over 25 kg, EPA's 0.4 mg/kg goes above its own 10 mg fixed child dose. No child maximum is printed, so no cap was added.
- **TB fixed-dose tablets.** As printed: 35–39 kg gets 2½ HRZE tablets in the intensive phase but 3 HR tablets in the continuation phase. 30–34 kg gets 2 HR tablets, fewer than the 3 printed for 22–29 kg. Both reads agree. Flagged for the vetters.

## Chosen numbers (a source would settle each; a design of experiment would not help)
- TB weight edges: "under 30 kg" vs "30 kg and over" as printed. Fixed-dose bands: 30 to <35, 35 to <40, 40 to <55, and 55 and over. 55–70 and over 70 were merged because both print 4 tablets. 35–39 and 40–54 HR were merged because both print 3 tablets.
- Child age edges 0.083 / 17.99 for fluconazole and vitamin K. Fluconazole newborn edges: 14 days = 0.038 y and 28 days = 0.077 y.
- The fluconazole newborn mg/kg (3–6) is a writer adaptation: the MSF child range at the newborn interval. The SmPC says "child mg/kg dosing".
- TB child entries: newborn_ok false, because no newborn line was read.

## Owner questions (other; policy)
1. Should cryptococcal meningitis entries stay in the table, given that the regimen needs amphotericin B / flucytosine, which a homestead is unlikely to have?
2. Should pregnancy-only entries start at 12 years? (Carried. Nifedipine has no age limit, like hydralazine.)

## Sites needing approval (logged to cards/needs_approval.txt, batch med7)
unmc.edu, uth.edu, childrensmn.org (open-fracture prophylaxis doses); jsomonline.com (TCCC 25-1 full text with doses); health.qld.gov.au (child vitamin K1 antidote sheet).

## Sweep 1: new tests that may now be needed
- TB: a 29.9 kg vs 30 kg child should switch between the _child_under30kg and _30kg_adult entries, with a sibling pointer each way.
- Fixed-dose tablets: weights of 34.9 / 35 / 54.9 / 55 kg pick the right band. Under 30 kg should be refused with no pointer to the single-drug entries, because the names differ. Consider a cross-name pointer.
- Fluconazole newborn at 0.02 y should give the covers_outside_main 72 h alternative. At 0.05 y it should give the 48 h one. "every 72 hours" should parse to 0.33 doses a day.
- The nifedipine and vitamin_k_rifampicin_late_pregnancy entries should refuse unless pregnant=True. 3 PREGNANCY WARNINGs fire, all fluconazole (the thrush child entry is refused for an adult).
- hydroxocobalamin "3 times a week" gives doses_per_day None. Add a test that a weekly frequency is not read as daily.
- Searching "vitamin K" now returns three uses and two routes, so the calculator asks the caller to choose. Check the AI passes the indication.

## Sweep 2: possible inaccuracies relied on
- Every read is fetch-tool output (summaries or quoted fragments), not raw text. The quotes are labelled that way.
- The MSF TB PDF page numbers come from "Page N / 321" markers and are approximate. The MSF/PIH guide is dated Feb 2025, its drug sheets Jan 2022, and Appendix 13 Oct 2022.
- Isoniazid, rifampicin and pyrazinamide main doses use the printed RANGE (e.g. 7–15 mg/kg). The printed target (10 mg/kg) is in the warnings. The calculator shows the range.
- Ethambutol max 1200 mg daily is as printed. It caps adults from 48 kg up at 25 mg/kg.
- The SmPC is a single generic product's (Genus suspension). Other brands may differ.
- UIHC is a 2020 hospital guideline that adapts ACOG 2017/2019, and is rated Tier 2. NSW RHW is an Australian hospital rule (Dec 2024, review due Dec 2026), rated Tier 1 as a government health service. That tier rating is a writer judgement.
- Quebec's "At least 100 mg over 24 h for 70 kg" was read without its context.
- B12: the NHS SWL guideline is a local UK formulary document (2022).
- Writer knowledge (labelled): alternative names, the note that rifampicin interacts with hormonal contraceptives, the ethambutol colour-vision warning wording, and the homestead bleeding-watch advice.
