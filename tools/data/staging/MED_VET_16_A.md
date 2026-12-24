# Medicine vetter A, round 16 (2026-12-24): 3HR TB prevention, HR 75/150

I vetted this on my own and did not read MED_VET_16_B.md. I did **not** edit round16.json, round16_build.py or drug_doses.json (sha256 e4b3a638180b8d89, the same before and after). Everything below is for the merge script.

**Web:** 9 of 10 page fetches and 4 of 6 searches. Before every fetch I grepped the domain in cards/approved_sites.txt: who.int (line 340, which covers extranet. and tbksp.), cdc.gov (line 48). Every URL was fetched exactly as a WebSearch returned it. There were no query-string PDFs, redirects, prompts, curl or mirrors. Every read is a fetch-tool summary with short quotes, and all of them were stored copies.

| Fetch | Page | What I got |
|---|---|---|
| 2 | TB068 part 4 v2 (Lupin, July 2025) | All needed sections |
| 2 | TB085 part 4 WHO-recomm (Sept 2025) | All needed sections |
| 1 | CDC MMWR RR 69(1) | Tables 3 and 4 |
| 1 | CDC LTBI regimen table page | Table is an image. Nothing read. |
| 1 | WHO TPT handbook, tbksp node 1271 | Confirm-question sentences |
| 1 | WHO TPT handbook, tbksp node 632 (section 3, "Screening for TB and ruling out TB disease before TB preventive treatment") | Symptom screen |

**Checks:**
- `round16_build.py --validate-only`: no errors, exit 0.
- My calls are in `/home/claude/scratch/r16vA/run.py`, with output in `calc_run.txt` and `calc_run2.txt` (not committed).

## 1. WHO-PQ re-read (TB068 and TB085, both read twice)

**Prevention sentence: confirmed word for word on both sheets.**
- "For prevention of tuberculosis in persons considered at risk, [trade name] is taken alone once daily for 3 months."
- "Doses are the same as those for treatment, above."

**4.1: confirmed on both sheets.**
- "indicated in patients weighing 25 kg or over for the treatment of tuberculosis due to Mycobacterium tuberculosis"
- "It is also indicated for the prevention of tuberculosis in persons at risk." TB068 prints this too. The draft calls the TB068 wording a paraphrase; it can now be a quote.

**4.2 bands: all confirmed cell for cell on both sheets.**

| Weight | Isoniazid/rifampicin | Tablets |
|---|---|---|
| "25 to less than 30 kg" | "150 mg/300 mg" | "2" |
| "30 to less than 35 kg" | "225 mg/450 mg" | "3" |
| "35 to less than 65 kg" | "300 mg/600 mg" | "4" |
| "65 kg and over" | "375 mg/750 mg" | "5" |

- "Less than 25 kg": "An alternative formulation should be used to supply the appropriate dose".
- No age limit is printed on either sheet.
- Neither sheet says active TB must be ruled out. Both reads agree; TB068 refers only to "persons considered at risk".

**4.3 contraindications: confirmed.** TB068 quotes I read:
- "Hypersensitivity to the active substances or to any of the excipients."
- "Acute liver disease, icterus or severe liver impairment."
- "previous severe adverse reactions such as drug fever, chills or arthritis with isoniazid" (shortened by the fetch tool).
- Co-administration items: "voriconazole"; "HIV protease inhibitors"; "nevirapine, rilpivirine, doravirine and etravirine"; "direct-acting antivirals for hepatitis C"; "lurasidone".
- I did not see the drug-induced hepatic disease item as a quote. Keep it as a paraphrase.
- TB085 lists the same items (paraphrase).

**4.4: confirmed, plus items the draft lacks.**
- Both sheets: "should be avoided in patients with existing hepatic impairment (ALT> 3 x ULN)". TB085 adds "due to the risk of liver toxicity".
- **Missing from draft (TB068):** "hepatic enzymes (specifically AST and ALT) should be measured when feasible before patients start therapy".
- **Missing from draft (TB068 4.2):** patients with hepatic impairment "should be closely observed for signs of toxicity".
- Alcohol and pyridoxine: confirmed.
- **Missing from draft (TB085, paraphrase):** at-risk individuals should receive preventive pyridoxine.
- Hormonal contraceptives: "may not provide adequate protection against conception when co-administered". Barrier or other non-hormonal methods should be used.

**4.5: confirmed, plus figures the draft lacks.** Both sheets: "Ethinylestradiol AUC ↓ 66%" and "Norethindrone AUC ↓ 51%", with barrier or other non-hormonal contraception advised.

**4.6 pregnancy: confirmed.** **New:** TB068 also prints "This medicine may be used during pregnancy, including for prophylaxis." The draft gives this to TB085 only.

**4.6 breastfeeding: confirmed, plus two missing items.**
- "breast-feeding should not be discouraged" (both sheets).
- Infant and mother pyridoxine (both sheets).
- **Missing from draft (both sheets):** "Concentrations in breast milk are too low to be relied upon for adequate tuberculosis prophylaxis or therapy for nursing infants." A breastfed infant is not protected through the milk.
- **Missing from draft (TB068):** "Rifampicin may result in discoloration of the milk."

**WHO TPT handbook (node 1271): confirmed.**
- "TB disease should be excluded with all available tools before TPT is initiated." This is in **section 5.6**. The draft's source label says 5.1; fix it.
- "once TB disease has been reliably ruled out according to a national protocol" is in **section 5.7.1**.
- 3HR wording for children of all ages and for adults (3HP preferred; hepatotoxicity "as high as with 6H or 9H"): confirmed.
- RH 75/50 for those under 25 kg: confirmed (paraphrase).
- 3HR dose table (Table 4) is an image and was not read. Still a GAP.

## 2. CDC/NTCA 2020, Table 4 (read once; agrees with the drafter's two reads)

- **3HR:** 3 months, daily, 90 doses.
- **Adults:** isoniazid 5 mg/kg, 300 mg maximum; rifampin 10 mg/kg, 600 mg maximum.
- **Children:** isoniazid 10–20 mg/kg, 300 mg maximum; rifampin 15–20 mg/kg, 600 mg maximum.
- **Footnotes:**
  - Isoniazid 100 mg and 300 mg tablets; rifampin 150 mg and 300 mg capsules.
  - AAP footnote on the child isoniazid cell: 10–15 mg/kg daily.
  - The AAP rifampin 20–30 mg/kg footnote belongs to the 4R row, not 3HR. Do not carry it.
- "Children" has no age definition for this row.
- **Table 3:** 3HR is Preferred and Conditional, with "very low" evidence for HIV-negative and **"low" for HIV-positive persons**. The draft has only the HIV-negative grade; add the second.
- Exclusion sentence: confirmed. Hepatotoxicity sentence: confirmed. No pregnancy statement.

## Ruling 3: the conflict at 65 kg and over

**Same use? Yes.** Both are 3HR (isoniazid + rifampicin, daily, 3 months) to prevent TB or treat latent TB infection.

**Same quantity? Yes.** Both figures are milligrams of each drug per day for the same person. WHO-PQ gives 375/750 mg a day. CDC caps the daily dose at 300/600 mg for adults, and also in its child row. A dose compared with a ceiling is still the same quantity: the CDC maximum directly rules out the WHO-PQ figure.

**So CDC must be named main.** The owner rule's condition is met, and this library's convention (round 11, child acetazolamide) makes the stricter figure main. The drafter's reason for keeping WHO-PQ ("CDC prints no tablet count; a swap would mix sources") does not override the owner rule. WHO-PQ's 5 tablets stays as a fully sourced, labelled alternative. Nothing is dropped.

**Is a mg main dose allowed?** Yes: "isoniazid 300 mg + rifampicin 600 mg once daily for 3 months".
- 300 and 600 are printed numbers.
- That the cap applies at 65 kg and over is arithmetic: 5 mg/kg and 10 mg/kg at 65 kg or more reach or pass the maximums. This is the same mg/kg-with-cap step the calculator does by design.
- It is not an inference and adds no new number. Label it "(CDC maximums; vetter arithmetic that they apply at 65 kg and over)".

**Is a tablet-count equivalent allowed?** Only as labelled arithmetic tied to a printed row, never as a bare count.
- 300/600 mg is the content of 4 HR 75/150 tablets. WHO-PQ itself prints the pair "300 mg/600 mg" | "4", for 35 to <65 kg. So "4" was read on an opened page.
- But no source prints 4 tablets for 65 kg and over. That makes it a combination of two sources, not a printed dose.
- My ruling: it may appear in the main text as "(= the contents of 4 HR 75/150 tablets, the amount WHO-PQ prints as '300 mg/600 mg' | '4' for 35 to <65 kg; vetter arithmetic, not a count printed for 65 kg and over)".
- **Lead/owner:** this is a policy point (can a labelled arithmetic tablet equivalent stand in a main dose?), not a source conflict. If it is refused, the main dose stays in mg only. A household holding only the FDC would then need the WHO-PQ alternative or a separate-drug product.

**Other bands (no swap).**
- WHO-PQ band doses differ from CDC's adult mg/kg dose. At 30 to <35 kg and at 35 to <60 kg they give more than 5 and 10 mg/kg (vetter arithmetic).
- That is a dose against a dose, with no ceiling crossed. At 35 to <65 kg, 300/600 equals the CDC maximums.
- By the round-15 precedent ("a tablet count, not a limit"), these are not ranked. Add one disagreement line saying so, with no new number.

## Ruling 4

**(a) "only once active TB ruled out" in the indication: allowed.** The wording is sourced from WHO handbook 5.6 and 5.7.1, and it makes the keyword call match. Calculator side effects I found:
- "tuberculosis active TB ruled out" returns a prevention dose. That is acceptable, because the caller has asserted the exclusion.
- **"TB treatment active TB ruled out" also returns a prevention dose.** "treatment" is a stopword. The call contradicts itself, but the merge must cover it:
  - Add to the confirm question: "Do not add this phrase for anyone being treated for TB disease."
  - Add a test that pins this behaviour, so a later calculator change is noticed.
- No call without a keyword ever returns a prevention dose (see the results below).

**(b) The symptom screen in seek_help: now sourced, but reword it.** WHO TPT handbook section 3 (node 632, fetch-tool summary):
- "exclusion of TB disease before initiating TPT is a critical step"
- giving TPT to a person with TB disease "can delay resolution of disease and lead to emergence of drug resistance"
- Adults and adolescents with HIV, aged 10 and over: "any one of cough, fever, night sweats or weight loss"
- Child close contacts under 15: "any one of cough, fever or poor weight gain"
- Children with HIV under 10: "cough, fever, weight loss or lack of weight gain and reduced playfulness"
- Infants and children with HIV: "any one of current cough, fever, poor weight gain or close contact with someone with TB"
- HIV-negative adults: the page says only "any TB symptom" and lists none.
- "A positive symptom screen or screening test (CXR, CRP or mWRD) should always be followed by a confirmatory diagnostic test."
- Chest X-ray is optional: "Symptom screening without the addition of CXR should nevertheless be acceptable."

Required rewording:
- Drop "for weeks". WHO says "any one of cough", not a duration.
- Use the WHO lists, each labelled with the group it is for.
- Applying the four-symptom list to HIV-negative adults is an **inference** ("any TB symptom" plus the WHO four-symptom list). Label it.
- "stop prevention if symptoms appear during the course" is a writer adaptation. Keep that label.

**(c) Adult use as a labelled inference: sound, keep.**
- Both sheets print "patients weighing 25 kg or over" with no age limit (re-confirmed this round).
- The prevention doses "are the same as those for treatment".
- CDC Table 4 prints adult 3HR doses, and the WHO handbook discusses 3HR in adults.
- The TB070 quote was not re-opened by me either. It is cited only for the inference and labelled; that is acceptable.

**(d) No age limits and `newborn_ok: false`: correct.**
- Neither sheet prints an age limit, and no newborn weighs 25 kg.
- Age 15 is dosed the same as age 40 at every band (results below).

## Per entry
| id | verdict | change |
|---|---|---|
| hr_fdc_tb_prevention_3hr_25to29kg | **FIX** | Common C1–C8. Provisional stands. |
| hr_fdc_tb_prevention_3hr_30to34kg | **FIX** | C1–C8. |
| hr_fdc_tb_prevention_3hr_35to64kg | **FIX** | C1–C8. Note: 300/600 equals the CDC maximums. |
| hr_fdc_tb_prevention_3hr_65kg | **FIX** | C1–C8, plus the main swap (M1–M3). |

**Common fixes (all four entries)**
- **C1. Breast milk.** Add to warnings (TB068 and TB085 4.6): "Concentrations in breast milk are too low to be relied upon for adequate tuberculosis prophylaxis or therapy for nursing infants." Also add TB068's "Rifampicin may result in discoloration of the milk."
- **C2. Liver.** Add "(ALT> 3 x ULN)" to the TB085 liver quote. Add TB068 4.4: "hepatic enzymes (specifically AST and ALT) should be measured when feasible before patients start therapy". Add TB068 4.2: patients with hepatic impairment "should be closely observed for signs of toxicity".
- **C3. Contraception.** Add "Ethinylestradiol AUC ↓ 66%" and "Norethindrone AUC ↓ 51%" (WHO-PQ 4.5), and that barrier or other non-hormonal methods should be used.
- **C4. Pregnancy.** Credit "This medicine may be used during pregnancy, including for prophylaxis" to TB068 as well as TB085.
- **C5. Pyridoxine.** Add the TB085 4.4 paraphrase that at-risk individuals should receive preventive pyridoxine.
- **C6. Symptom screen.** Replace the seek_help symptom line as set out in ruling 4(b), with the WHO section 3 source (tbksp node 632) added to sources. Add the "followed by a confirmatory diagnostic test" quote.
- **C7. Confirm question and sources.**
  - Add "Do not add this phrase for anyone being treated for TB disease."
  - Fix the handbook section label: 5.6 for the "excluded with all available tools" sentence, 5.7.1 for the "national protocol" sentence.
  - Change the TB068 4.1 prevention sentence from paraphrase to quote.
  - Quote the 4.3 isoniazid-reaction and co-administration items as read.
- **C8. CDC and disagreements.**
  - Add "low (HIV positive)" to the CDC Table 3 evidence grade.
  - Add the dose-vs-dose disagreement line (WHO-PQ band doses against CDC's adult 5 and 10 mg/kg; not ranked; no number added).
  - Make sure the CDC alternative does not carry the 4R rifampin footnote (it does not now; keep it that way).
  - Append to field_notes: "Vetter A round 16 (2026-12-24): TB068 and TB085 4.1–4.6 re-read in two fetches each; prevention sentence, all five rows, no age limit, no active-TB exclusion printed: confirmed. CDC Table 4 3HR re-read: confirmed. WHO TPT handbook 5.6 sentence confirmed."

**65 kg and over only**
- **M1. Main fixed_dose becomes CDC:** "65 kg and over: isoniazid 300 mg + rifampicin 600 mg once daily for 3 months, 90 doses (CDC/NTCA 2020 Table 4 adult maximums '300 mg maximum', '600 mg maximum' - the STRICTER figure, same use and same daily quantity; vetter arithmetic that 5 mg/kg and 10 mg/kg reach these maximums at 65 kg and over)". Add the tablet-equivalent parenthesis from ruling 3 only if the lead or owner accepts it.
- **M2. WHO-PQ 5 tablets becomes an alternative_doses item:** label "WHO-PQ TB068/TB085: 5 HR 75/150 tablets (375 mg/750 mg), printed band dose (above the CDC maximums)", min_weight_kg 65, with both quotes. Do not drop it.
- **M3. Update the 65 kg disagreement:** replace "Main dose kept as WHO-PQ ... Lead/vetters: decide" with the ruling. Keep both figures and their sources.

## Calculator results (temp copy, live untouched)

**Band edges with the keyword "TB prevention active TB ruled out", ages 15 and 40 (same result at both ages):**

| Weight | Result |
|---|---|
| 24.99 kg | Refused ("None of the 4 ... covers this person"); seek_help[0] carries the "alternative formulation" wording |
| 25 and 29.99 kg | 2 tablets |
| 30 and 34.99 kg | 3 tablets |
| 35 and 64.99 kg | 4 tablets |
| 65 and 80 kg | 5 tablets |

There is no gap or double match at any edge.

**Other calls:**
- "TB prevention" and "latent TB infection" → confirm question, with or without the pregnant flag.
- Pregnant flag with the keyword → dose shown, no pregnancy warning (correct; avoid_in_pregnancy is not set).
- "tuberculosis", "tuberculosis treatment" and no indication → `choose`, never a prevention dose.
- "TB treatment" → error "No vetted ... entry" (behaviour the table already had).
- "tuberculosis continuation phase" → the continuation entries, unchanged (35to54kg and 55kg).
- **"TB treatment active TB ruled out" → prevention dose** (see ruling 4a).
- "RH", "isoniazid-rifampicin" and the entry id all work.
- The CDC alternative shows applies=True at 70 kg.

## Required changes for the merge script
1. C1–C8 on all four entries.
2. M1–M3 on hr_fdc_tb_prevention_3hr_65kg (CDC 300/600 mg as main, WHO-PQ 5 tablets as alternative). The tablet equivalent goes in only if the lead or owner accepts the policy point.
3. Tests:
   - the confirm gate;
   - a keyword call at 24.99 (refused), 25, 29.99, 30, 34.99, 35, 64.99, 65 and 80 kg;
   - "tuberculosis" and "tuberculosis treatment" → `choose`;
   - "TB treatment active TB ruled out" pinned;
   - the continuation entries unchanged;
   - at 65 kg the main dose is CDC 300/600 and the WHO-PQ alternative is present.
4. Status: all four stay **Provisional**. The tablet counts come from one publisher, and CDC prints mg/kg only.

## Holds
None.

## Open for vetter B / lead
- Owner policy point: may a labelled arithmetic tablet equivalent appear in a main dose (ruling 3)?
- All reads are fetch-tool summaries. My CDC read was a single fetch; it agrees with the drafter's two.
- I did not see the drug-induced hepatic disease item (4.3) as a quote.

## Sweeps
- **New tests:** listed in item 3 above.
- **Possible inaccuracies:**
  - Every quote came through a fetch-tool summary.
  - Node 632's symptom lists are for named groups; HIV-negative adults are covered by inference only.
  - Comparing a CDC maximum with a WHO band dose rests on my reading of "same quantity".
  - The WHO handbook's 3HR table (an image) may print figures that would settle the 65 kg question. It is unread.
