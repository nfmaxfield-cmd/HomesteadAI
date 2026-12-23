# Round 8b, second medicine vet (Vetter B), 2026-12-23

File: tools/data/staging/round8b.json (20 entries, NOT merged). Backup before this vet: round8b.before_vetB.json. Patch script: /home/claude/scratch/r8b_vetB/patch.py. Calculator: MED_VET_8b_B_calc_run.txt (temp copy 417 live + 20 = 437; validate() no errors; no duplicate ids; 20 test people per entry, 39 routing checks, 10 extra vetter B checks). `python3 -m pytest -q homestead_tools test_lint.py`: **49 passed**. drug_doses.json not touched. No controlled substances.
Budget: 1 of 10 WebSearches, 20 of 20 page fetches. Every domain was grepped in cards/approved_sites.txt before fetching. URLs were fetched exactly as recorded in the draft or as today's search returned them (medlineplus.gov). Every number was re-read from scratch and none was taken from vetter A. All reads are fetch-tool excerpts: short exact fragments plus paraphrase. Several are stored copies dated 10-22 to 12-23.

## Errors fixed (worst first)
1. **Misoprostol missed abortion 13–22 weeks: the uterine-scar alternative said "after mifepristone".** The exact MSF wording is "Preferably use the combined regimen mifepristone + misoprostol, as fewer numbers of misoprostol doses are required" and "Reduce the dose of misoprostol to 200 micrograms every 6 hours." Both sit under the scar/grand-multiparity heading, after both regimens, so the reduction is not tied to one regimen. The wording is corrected. MSF's watch list for impending rupture is heart rate, blood pressure, contractions and pain. The drafter's symptom list is now labelled as writer adaptation.
2. **Misoprostol incomplete abortion 13–22 weeks: a WHO sentence was attributed to the wrong recommendation.** Vetter A added "In this guideline we do not provide a maximum number of doses", but that sentence is in the Rec 31 footnote (missed abortion under 14 weeks), not Rec 36. It is removed from this entry and kept on the missed-abortion entry, where it belongs. The Rec 36 footnote kept is "Misoprostol can be repeated at the noted interval as needed". The duration line now ties WHO's "caution and clinical judgement" on the maximum number of doses to prior uterine incision, which is where WHO prints it.
3. **Misoprostol and mifepristone (5 entries): added the danger that these medicines end a living pregnancy.**
   - Sourced parts: MSF "Ultrasound is useful for confirming failed pregnancy or the presence of retained products of conception after incomplete abortion"; MSF says a pregnancy test helps when history and examination are inconclusive; MSF treats threatened abortion with reduced activity plus looking for and treating infection, not misoprostol; WHO Rec 10 says ultrasound may be used case by case for clinical reasons. Neither page requires a scan.
   - The "only after confirmed failure or incomplete abortion" rule is a writer adaptation.
   - **Design choice for the lead to accept or overturn:** I added `confirm_condition` to all 5 entries. A request by use text (e.g. "incomplete abortion before 13 weeks") now returns a confirm question. Calling with the entry id gives the dose.
   - Limits: picking the id straight from a choose list skips the question (clindamycin works the same way). The warning still comes back with every dose.
   - Side effect: a non-pregnant use-text request now gets the confirm question first, and the pregnancy_only refusal comes when the id is called (checked in the calc run).
4. **Erythromycin child: unsourced comparison removed, and the cap is now an explicit GAP.**
   - Removed: "above common adult tablet doses", which no page prints.
   - New wording: 550 mg 4 times a day at 44 kg is above MSF adult 500 mg 4 times daily but below MSF adult "1 g 2 to 3 times daily". Both MSF figures are for other uses.
   - Cap decision: no cap is printed for chlamydia on CDC or MSF, so none is set (owner rule). The MSF caps for other uses stay as labelled notes.
   - Added the CDC IHPS age wording ("among infants aged <6 weeks") and the MSF caution under 6 months.
5. **Fluoxetine (both): vetter A's [unverified] marks are resolved from SmPC 4.4/4.5.**
   - Epilepsy: "should be avoided in patients with unstable seizure disorders/epilepsy", "controlled epilepsy should be carefully monitored", and "discontinued in any patient who develops seizures".
   - Serotonin syndrome: "discontinued", plus "supportive symptomatic treatment".
   - Tamoxifen: "should whenever possible be avoided during tamoxifen treatment".
   - Added: the 4.5 caution list (lithium, tramadol, triptans, tryptophan, buprenorphine, selegiline, St John's Wort, linezolid, methylene blue), INR monitoring with anticoagulants, diabetes (hypo/hyperglycaemia), and the sodium interactions.
   - Pregnancy: added SmPC "should not be used during pregnancy unless the clinical condition ... requires treatment". The mhGAP "lowest effective dose" clause was not in my read and is labelled as read by the drafter and vetter A only.
6. **NRT mouth spray: NHS Highland sentence resolved.** "Sprays are fast-acting and may be particularly targeted for heavy smokers" sits under the NASAL spray heading. The mouth spray (Quick Mist) has no dosage note, so the sentence is relabelled as not describing this product.
7. **NRT (4): added the child-poisoning danger.** Source: MedlinePlus (Tier 1, approved), which says to keep all nicotine products away from children, that nicotine is a poison for children (worse for small children), and to call a provider or poison control right away after even a brief exposure. Poisoning signs and used-patch disposal are on no opened page (GAP).
8. **Lactulose (both): vetter A's open items resolved.**
   - The SmPC header reads "Lactulose 10 g / 15 ml oral solution sachets". Section 7 names the MA holder as Fresenius Kabi Austria GmbH. The emc company listing is Esteve Pharmaceuticals, and section 4.6 text says "Laevolac". All three are now explained in the source label.
   - The NHS page carries both fluid sentences, including the drafter's "to avoid dehydration", so vetter A's doubt is removed.
   - Added the SmPC line "For children below 7 years, other dosage forms are available".
9. **Senna (both).** The PIL clause "no bowel movement within 3 days" was not in my read; it is labelled as vetter A only, and the "after 3 days" sentence was confirmed. Added the NHS pregnancy line "different type of laxative first".
10. **TXA.** Vetter A's scope relabel is confirmed: NHS dose sentences sit under "Dosage" and "Changes to your dose" and are not tied to periods. Added NHS "Doses are usually lower for people with kidney problems", PIL "not more than 4 days during each of your periods", and the overdue NHS review date. The heavy-period dose has one source (the PIL), so the entry stays Provisional.
11. **Amoxicillin in pregnancy.** Added the CDC reason for doxycycline: "because of risk for tooth discoloration".

## Per entry
| id | Result | Status | Pages opened | Fit to merge |
|---|---|---|---|---|
| cefazolin_open_fracture_adult_over120kg | pass (exact UNMC allergy quote) | Provisional | UNMC, UTH ortho | yes |
| clindamycin_open_fracture_adult | pass; confirm_condition ✓ | Verified | UNMC, UTH ortho | yes |
| erythromycin_chlamydia_child_under45kg | fixed (unsourced comparison; cap GAP explicit) | Provisional | CDC, MSF EssDr | yes |
| amoxicillin_chlamydia_pregnancy | pass (+doxycycline reason); pregnancy_only ✓ | Provisional | CDC | yes |
| lactulose_constipation_adult | fixed (label, quote doubt resolved) | Provisional | SmPC, NHS | yes |
| lactulose_constipation_child_7to14 | fixed (same, +under-7 line) | Provisional | SmPC, NHS | yes |
| senna_constipation_adult | fixed (clause labelled); avoid_in_pregnancy ✓ | Provisional | Boots PIL, NHS ×2 | yes |
| senna_constipation_child_12to17 | fixed (same); avoid_in_pregnancy ✓ | Provisional | Boots PIL, NHS ×2 | yes |
| misoprostol_incomplete_abortion_before13wk | fixed (confirm gate + warning); pregnancy_only ✓ | Verified | MSF ×2, WHO | yes (if lead accepts the gate; else remove confirm_condition, the warning stays) |
| misoprostol_incomplete_abortion_13to22wk | **fixed (WHO misattribution; "same precautions" confirmed in this section)**; pregnancy_only ✓ | Verified (main dose); scar alternative MSF only, labelled | MSF ×2, WHO | yes (same note) |
| misoprostol_missed_abortion_before13wk | pass + gate; pregnancy_only ✓ | Provisional (600 vs 800 sublingual) | MSF ×2, WHO | yes (same note) |
| misoprostol_missed_abortion_13to22wk | **fixed (scar alternative wording)** + gate; pregnancy_only ✓ | Verified (main); alternative MSF only, labelled | MSF ×2, WHO | yes (same note) |
| mifepristone_missed_abortion | pass + gate; pregnancy_only ✓ | Verified | MSF ×2, WHO | yes (same note) |
| tranexamic_acid_heavy_periods | pass + additions; avoid_in_pregnancy ✓ | Provisional | Evana PIL, NHS | yes |
| fluoxetine_depression_adult | fixed ([unverified] resolved, additions); avoid_in_pregnancy ✓ | Provisional | SmPC ×2, mhGAP | yes |
| fluoxetine_depression_adolescent | fixed (same); avoid_in_pregnancy ✓ | Provisional | SmPC ×2, mhGAP | yes |
| nicotine_patch_24h_adult | fixed (child warning) | Provisional | DBTH, NHS Highland, MedlinePlus | yes |
| nicotine_patch_16h_pregnancy | fixed (child warning) | Provisional | DBTH, NHS Highland, MedlinePlus | yes |
| nicotine_lozenge_adult | fixed (child warning) | Provisional | DBTH, NHS Highland, MedlinePlus | yes |
| nicotine_mouth_spray_adult | fixed (Highland sentence, child warning) | Provisional | DBTH, NHS Highland, MedlinePlus | yes |

Status: 5 Verified, 15 Provisional, 0 Unverified (unchanged). Fail: none. I checked the pregnancy flags on all 20, and all are correct:
- The 5 miscarriage entries and amoxicillin-chlamydia are pregnancy_only.
- Senna, TXA and fluoxetine are avoid_in_pregnancy.
- The NRT entries have no flag. The 16-hour patch is also for postnatal use, and the 24-hour patch points to it.

confirm_condition: clindamycin (allergy) and the 5 misoprostol/mifepristone entries (new).

## Pages opened (20)
UNMC open-fracture PDF; UTH orthopaedics; CDC chlamydia; MSF Essential drugs erythromycin oral; lactulose SmPC (emc 25597); NHS lactulose; Boots senna PIL; NHS senna how-and-when; NHS senna who-can; MSF ONC 2.1 ×2; WHO abortion-care executive summary; Evana TXA PIL; NHS TXA; fluoxetine SmPC (emc 100982) ×2; MedlinePlus 007438 (from today's search); mhGAP 2.0 (afro.who.int, first 100k characters); DBTH NRT guideline; NHS Highland F105. **Not re-opened:** NHS fluoxetine page (budget). Its claims have no dose numbers and rest on the drafter's and vetter A's reads.

## Candidate new entries (not drafted)
- CDC neonatal chlamydia: ophthalmia and infant pneumonia with erythromycin 50 mg/kg/day in 4 doses for 14 days; pneumonia alternative azithromycin 20 mg/kg/day once daily for 3 days. MSF EssDr neonatal conjunctivitis 12.5 mg/kg 4 times daily agrees.
- MSF septic-abortion oral step-down: amoxicillin/clavulanic acid, or amoxicillin + metronidazole, to complete 5 days (10 days if very severe). Check the live entries first.

## Sites needing approval
None.

## Sweep 1: tests that may be needed
- Pin the confirm gate: a misoprostol or mifepristone use-text request returns confirm, and the id returns the dose.
- Erythromycin at 44 kg gives 550 mg ×4 (pins the no-cap decision).
- Every NRT dose carries the child-poisoning warning.

## Sweep 2: possible inaccuracies relied on
- All reads are fetch-tool excerpts, several from stored copies (MSF EssDr is a paraphrase).
- The MSF scar-reduction scope ("covers both regimens") is the fetch tool's reading of the layout.
- The WHO source is the executive summary only, not the full guideline.
- MedlinePlus was read as a paraphrase, and its article title was not captured.
- These are writer or vetter adaptations: the confirm gate wording, the rupture symptom list, and "start with the period" (TXA).
