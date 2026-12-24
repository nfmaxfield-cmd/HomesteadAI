# Medicine round 16, vetter B (independent), 2026-12-24

What I vetted: round16.json (4 entries) as of commit 671867e, with round16_build.py and MED_DRAFT_16.md. I did not read MED_VET_16_A.md. I did not edit round16.json or drug_doses.json (sha256 e4b3a638180b8d89 before and after).
Budget used: 6 of 6 searches and 10 of 10 fetches. I grepped cards/approved_sites.txt before every fetch: canada.ca (line 42), nice.org.uk (line 227), who.int (line 340; tbksp.who.int is a subdomain). Every URL was fetched exactly as search returned it. No query-string PDFs, no redirects followed, no curl, no mirrors. One fetch failed at the site (nice.org.uk/guidance/ng33/chapter/Recommendations, client_error); nothing from it is used.
Calculator check: I merged staging into a temp copy (/tmp/r16vb). `cd tools && python3 -m pytest -q` there gave **74 passed**. `round16_build.py --validate-only` gave no errors and exit 0. I made 80+ spot calls.
Every read below is a fetch-tool summary, not raw text. Quotes are as the fetch tool returned them.

## Sources I opened (none used by the drafter)
- **B1 Canadian Tuberculosis Standards, 8th ed. (2022), Chapter 6, TB preventive treatment in adults** (PHAC; page modified 2025-03-13), canada.ca/en/public-health/services/diseases/tuberculosis/health-professionals/canadian-tuberculosis-standards/preventive-treatment-adults.html, Tier 1. I read it twice with different prompts, and the reads agree.
  - Table 1, 3HR row: "Isoniazid: 5mg/kg Maximum: 300 mg Rifampin: 10mg/kg Maximum: 600 mg"; "3 months (90 doses)"; "Daily"; adverse effects "Hepatoxicity, peripheral neuropathy, drug interactions".
  - 3HR is in section 3.3.2: "The regimens described in the following sections are not recommended for general use in Canada"; "we suggest that the role of this regimen for TPT in Canada is very limited." It gives no graded recommendation, no FDC tablet and no weight bands. Paraphrase: 3HR gives no advantage in efficacy, safety or completion over isoniazid alone.
  - Active TB: "it is essential to rule out active TB disease prior to starting any TPT regimen." Paraphrase: at minimum a clinical assessment and a chest x-ray; if these are abnormal, defer TPT until sputum cultures are negative.
  - Liver (paraphrase): liver disease is not listed as a formal contraindication. These risk factors call for closer monitoring: previous drug-induced hepatitis, cirrhosis or chronic active hepatitis, hepatitis C, and hepatitis B with abnormal transaminases. Check ALT and bilirubin after 1 month for all regimens, with a CBC for rifamycin regimens. Check monthly where risk factors are present. Hepatotoxicity risk rises with age.
  - Interactions (paraphrase): rifamycins lower the levels of antihypertensives, anticoagulants, antifungals, methadone, some immunosuppressants, hormonal contraceptives and antiretrovirals. "In the case of oral contraception, an alternative form of contraception such as a barrier contraceptive" … "an intrauterine device should be used during treatment." "the dose of dolutegravir should be doubled when used with rifampin (but not rifapentine)." Paraphrase: protease inhibitors and nevirapine interact significantly; efavirenz needs no change; involve an HIV specialist.
  - Pregnancy: "Isoniazid-based regimens should be avoided until 3 months postpartum in all but exceptional circumstances"; "if tuberculosis preventive treatment is given during pregnancy, 4 months of daily rifampin (4R) is the preferred option." The first sentence names isoniazid-containing regimens in general, and 3HR contains isoniazid. Paraphrase: there are no published data on rifampin for TPT in pregnancy, and TPT is generally deferred until after delivery unless reactivation risk is very high.
  - Breastfeeding (paraphrase): isoniazid and rifampin pass into milk in small amounts, well below infant doses, and are unlikely to pose a substantial risk.
  - Pyridoxine: none stated for 3HR.
- **B2 Canadian TB Standards, Chapter 9, Pediatric tuberculosis** (modified 2025-03-13), canada.ca/…/pediatric-tuberculosis.html, Tier 1. All of the page was read, in two fetches.
  - Canadian child TPT regimens are 3HP, 4R and 9H. 3HR is mentioned only as used "in some countries" because a combination dispersible tablet exists with no age restriction.
  - There is no 3HR child dose. Treatment doses are not used here.
- **B3 NICE NG33 Tuberculosis** (last updated 16 February 2024), nice.org.uk/guidance/ng33/resources/tuberculosis-1837390683589, Tier 1. I read characters 0–100k twice and 100k–197k once. Paraphrase only.
  - 1.2.4.2: for people under 65 with latent TB who were close contacts of drug-sensitive pulmonary or laryngeal TB, offer "3 months of isoniazid (with pyridoxine) and rifampicin" or 6 months of isoniazid (with pyridoxine), including people with HIV.
  - 1.2.4.3: offer 6 months of isoniazid if "interactions with rifamycins are a concern" (for example HIV or transplant).
  - 1.2.5.1: adults aged 35 to 65 get drug treatment only if hepatotoxicity is not a concern.
  - Liver: severe liver disease (Child-Pugh B/C) is managed with a specialist team. Non-severe liver disease, abnormal liver tests, or alcohol or drug misuse call for caution and close monitoring of liver function.
  - Latent TB is treated only after assessment for active TB is negative (1.2.1.1, 1.2.3.7). The guideline gives no doses.
  - **The two reads disagree on the 1.2.4.3 under-35 clause.** One says "if hepatotoxicity is a concern"; the other says "when hepatotoxicity is not a concern". That clause is NOT carried; it needs a re-read.
  - I did not see the children's regimen section or any pregnancy recommendation for latent TB.
- **B4 WHO TPT operational handbook, section 6.1 Drug safety and adverse drug reactions**, tbksp.who.int/en/node/1272, Tier 1, characters 0–100k. Same publisher as WHO-PQ.
  - Hepatitis risk factors: "daily alcohol consumption, underlying liver disease or risk for liver disease", age over 65, and other drugs metabolised by the liver.
  - Isoniazid: "Treatment need not be interrupted or changed unless there is anorexia, malaise, vomiting or clinically evident jaundice." Paraphrase: protracted vomiting, mental changes or bleeding signal impending acute liver failure, and the drug must be stopped. Liver tests are advised if levels were raised before, or with regular alcohol use.
  - Hepatitis is "more likely when rifampicin is combined with isoniazid". The fetch tool also reported that rifampicin and rifampicin-plus-isoniazid regimens had lower hepatotoxicity than isoniazid alone. These two statements pull against each other; both are kept.
  - Pregnancy, on 1HP or 3HP: consider "an alternative TPT regimen such as 3HR".
  - Pyridoxine: "administer 10–25 mg of vitamin B6 (pyridoxine) daily" for prevention. This is for the vetting of the live pyridoxine entry only; it is not added here.
  - Boosted PIs and nevirapine are not to be given with rifamycins. Dolutegravir goes to 50 mg twice daily with rifampicin; efavirenz needs no change.
  - The 3HR dose tables (5–7) are images.
- **B5 WHO operational handbook Module 5 (children and adolescents), section 3.3.5.1 Implementation considerations**, tbksp.who.int/en/node/2066, Tier 1. Paraphrase only.
  - 3HR is better tolerated and more child-friendly than 6H/9H. National programmes "could consider" scaling up 3HR for children of all ages.
  - **Over 25 kg: 3HR using the adult rifampicin/isoniazid FDCs.** This supports giving these 4 entries to children of 25 kg and over (same publisher, so it does not count toward Verified).
  - Under 25 kg: the dispersible isoniazid 50 mg/rifampicin 75 mg FDC. The fetch tool said "two dispersible tablets", which may be a summary artefact.
  - Children with HIV on lopinavir/ritonavir, dolutegravir or nevirapine: 6H is the most suitable option.
- **B6 Module 5, section 3.3.5.2 Dosages**, tbksp.who.int/en/node/2067. Table 3.2 is an image (GIF) with no text. No child dose was read. Lead only; nothing drafted.

Not reached: WHO consolidated guidelines Module 1 itself (who.int publication pages 9789240096196 and 9789240001503 were returned by search but not fetched; the budget went to B1–B6). The WHO handbook dosing annex is an image on every tbksp page tried.

## Second-source result for the doses
- **Adult mg/kg and maxima:** B1 (Canada) agrees exactly with CDC 2020: isoniazid 5 mg/kg (max 300 mg) + rifampin 10 mg/kg (max 600 mg), daily, 3 months, 90 doses. The CDC alternative now rests on two independent Tier 1 sources for adults.
- **Tablet counts and weight bands:** no source outside WHO prints them. B1, B2 and B3 print no tablet counts. B5 (WHO) says ">25 kg: adult FDC" with no counts. **All 4 entries stay Provisional.** Status is correct.
- **Duration:** 3 months daily, 90 doses. WHO-PQ, CDC and B1 agree; B3 says "3 months".
- **Children's 3HR guidance (not drafted):** WHO B5 supports the adult FDC for 25 kg and over, and the dispersible H50/R75 FDC for under 25 kg (dose table is an image). Canada B2 does not use 3HR for children. CDC's child mg/kg was already read by the drafter.

## Rulings
**R1. 65 kg and over (WHO-PQ 375/750 mg a day vs CDC + Canada maxima 300/600 mg a day): same use, same quantity, so the stricter figure is named as main.**
- Same use: 3HR TB prevention in all three sources.
- Same quantity: the daily mg of each drug for a person of 65 kg or more. A printed daily maximum caps exactly that quantity, so no arithmetic is needed to see the conflict: 375 > 300 and 750 > 600, all printed numbers.
- The stricter figure now has two independent sources (CDC 2020 and Canadian TB Standards 2022). Under the owner rule, **CDC/Canada is named as the main figure on hr_fdc_tb_prevention_3hr_65kg**, and WHO-PQ's 5 tablets moves to a fully shown, labelled alternative.
- The drafter's point that "CDC prints no tablet count" is handled in R2. It is not a reason to keep the higher figure as main.
- The stricter main is written in printed mg only. Under R2 it gets no tablet count.
- Lead may overrule this. The owner rule allows "both and notate the difference" only if the owner chooses it. Nothing here asks the owner to pick a source.

**R2. Tablet-count equivalent: NOT allowed.**
- "300 mg/600 mg = 4 tablets of 75/150" is arithmetic. The CDC/Canada maximum is printed in mg for separate isoniazid and rifampin products; no source prints "4 tablets" for 65 kg and over.
- CLAUDE.md says "no new numbers and no medicine doses by inference" and "Never write a number that was not read on an opened page". The count may not be written on the 65 kg entry, and not as an "inference" either.
- The entry may say, as fact, that WHO-PQ prints 4 tablets = 300 mg/600 mg for the 35 to <65 kg band (a printed row). It must not say that this applies at 65 kg and over.

**R3. Other bands: no stricter-as-main swap.**
- At 25–64.99 kg, any comparison with CDC/Canada mg/kg needs per-weight arithmetic. It also runs in both directions: adult mg/kg gives less than the band at the low end of a band, while CDC's child rifampin 15–20 mg/kg gives more.
- Both figures stay shown, with no ranking. Add a no-number note (change 6).

**R4. Pregnancy: Canada is stricter (same use), so set avoid_in_pregnancy true on all 4 entries and keep every view.**
- WHO-PQ TB085 says "may be used during pregnancy, including for prophylaxis". The WHO handbook says rifampicin is safe and that 3HR is an alternative to 3HP in pregnancy (B4).
- Canada B1 says isoniazid-based regimens "should be avoided until 3 months postpartum in all but exceptional circumstances", and 4R is preferred.
- Applying B1 to 3HR rests on 3HR containing isoniazid. Label that as "inference (3HR contains isoniazid; B1 names isoniazid-based regimens generally)".
- The flag only adds a pregnancy_warning; the calculator still shows the dose. 4R is not in the table (GAP).

## Verdicts
| id | verdict | one line |
|---|---|---|
| hr_fdc_tb_prevention_3hr_25to29kg | **FIX** | Calculator band edges are correct; Provisional is correct. Needs the gate-wording fix (change 1), the B1/B3/B4 additions (changes 2–5, 7) and avoid_in_pregnancy (R4). |
| hr_fdc_tb_prevention_3hr_30to34kg | **FIX** | As above. |
| hr_fdc_tb_prevention_3hr_35to64kg | **FIX** | As above. Its "equals the CDC maxima" warning is fine; add "and the Canadian TB Standards maxima". |
| hr_fdc_tb_prevention_3hr_65kg | **FIX (important)** | As above, plus the R1 main restructure (change 8). No tablet count for the stricter figure (R2). |

Counts: **PASS 0, FIX 4, HOLD 0.** Every fix is a sourced addition, a flag, a wording fix to the indication, or a restructure that adds no new number.

Checks that passed with no change:
- Ids do not clash with live ids or with each other. The build asserts `id not in LIVE`, and validate() on live + round 16 gives no errors.
- The stored round16.json equals the built output, and the build never writes drug_doses.json (hash asserted).
- The bands are contiguous, from 25 kg to open-ended. doses_per_day is [1,1]. No controlled substances. The name and alternative_names are copied from the live HR entries.
- Contraindications as printed by WHO-PQ 4.3 (acute liver disease, jaundice, severe liver impairment, past drug-induced liver disease, PIs/nevirapine and others) are present on all 4 entries.

## Build findings (round16_build.py)
- Clean: no id clashes, live file untouched, schema valid, and the self-check (bands contiguous, status Provisional, fixed_dose not starting with "Adult") passes.
- **Gate keyword bug (fails safe):** 3 of the 4 confirm keywords cannot be reached by normal phrasing.
  - `'TB prevention, TB disease ruled out'`, `'TB prevention, active TB excluded'`, `'TB prevention, TB disease excluded'` and `'latent TB, TB disease excluded'` all return "No vetted HR fixed-dose combination entry".
  - Cause: the whole-word fallback needs every content word in the base use, and "disease" and "excluded" are not in it. Only "active tb ruled out" works, and that is the phrase the question asks for.
  - This is the same class of bug as round 11 change 11, though here it refuses rather than doses. Fixed by change 1, which I tested.
- **Tool-level negation weakness (all gated entries, not only round 16):** `'TB prevention active TB ruled out? no'`, `'active TB ruled out: no'`, `'… ruled out - no'` and `'… ruled out (no)'` all return the dose.
  - Cause: "no" is under 3 letters and is ignored, and the keyword is matched as a substring.
  - `'active TB not ruled out'` and `'TB disease not excluded'` correctly return the confirm question.
  - Recommendation for the coordinator (tool change, needs its own tests): refuse confirmation when the indication carries a negating or doubting token next to the keyword (no, not, unsure, unknown, maybe, "?"). This does not block round 16.
- **Misdirection (safe):** indication `'active TB'` returns the PREVENTION confirm question, because "active" is in the base use. The question says plainly "If active TB is possible, this is NOT the dose" and names the treatment entries, so this is acceptable. After change 1, `'TB disease'` behaves the same way; before change 1 it returned an error.
- **The id path bypasses the question by design** (`indication='hr_fdc_tb_prevention_3hr_65kg'` returns the dose). The same holds for every gated entry. A partial id (`hr_fdc_tb_prevention_3hr`) returns the confirm question.

## Calculator results (temp copy, indication "TB prevention, active TB ruled out")
- Ages 15, 20 and 40, each at 24.99 / 25 / 29.99 / 30 / 34.99 / 35 / 64.99 / 65 / 80 kg:
  - 24.99 kg is refused, naming the 25to29kg nearest entry.
  - 25 and 29.99 kg: 2 tablets. 30 and 34.99 kg: 3. 35 and 64.99 kg: 4. 65 and 80 kg: 5.
  - The result is the same at every age, and the CDC alternative shows with applies = True.
- pregnant=True at 28, 60 and 70 kg: the dose is shown with **no pregnancy_warning**, because avoid_in_pregnancy is unset. After R4 a warning will be added and the dose still shown.
- Gate:
  - `'TB prevention'`, `'latent TB infection'`, `'3HR'`, `'prevention'`, `'preventive therapy'` and the partial id all return CONFIRM, listing all 4 ids.
  - `'tuberculosis'`, `'tuberculosis treatment'`, `'TB'` and no indication return CHOOSE (3 uses), never a prevention dose.
  - `'tuberculosis continuation phase'` is unchanged (hr_fdc_tb_continuation_55kg).
  - `'tuberculosis active TB ruled out'` and the bare `'active TB ruled out'` return the prevention dose. That is acceptable, because the caller has stated the condition.
- Names: "RH", "2FDC" and "isoniazid-rifampicin" behave the same as the main name.
- "Isoniazid" and "Rifampicin" as the medicine name with "TB prevention" return "No vetted entry" (they are single-drug entries for other uses). No bypass.
- After change 1 (tested on a second temp copy, HOMESTEAD_TOOLDATA=/tmp/r16vb/fixdata):
  - All 4 keyword phrasings return the dose.
  - The "not ruled out" and "not excluded" phrasings return CONFIRM.
  - tuberculosis, treatment and continuation calls are unchanged. pytest: 74 passed.

## Required changes for the merge script
1. **Indication (all 4):** change the USE text to `TB prevention (tuberculosis preventive therapy 3HR; latent TB infection; only once active TB disease ruled out or excluded)`. This makes all 4 keywords reachable. In the confirm question, add after "call again with 'active TB ruled out' in the indication": "(or with indication set to the entry id)".
2. **Confirm question (all 4):** append the independent sources: "Canadian TB Standards 2022: 'it is essential to rule out active TB disease prior to starting any TPT regimen' (at minimum a clinical assessment and chest x-ray; if abnormal, defer until sputum cultures are negative - paraphrase). NICE NG33: treat latent TB only after assessment for active TB is negative (paraphrase)." Add the same two sources to the "Active TB disease not ruled out" contraindication line.
3. **Warnings (all 4), regimen standing:** extend the "Adults (WHO TPT handbook)…" line with: "Canadian TB Standards 2022 (Ch. 6): 3HR is among regimens 'not recommended for general use in Canada'; 'the role of this regimen for TPT in Canada is very limited' (no advantage over isoniazid alone - paraphrase). Ch. 9: Canadian child regimens are 3HP, 4R, 9H; 3HR used 'in some countries'. NICE NG33 1.2.4.2: 3 months isoniazid (with pyridoxine) and rifampicin is an option for people under 65 who were close contacts of drug-sensitive pulmonary/laryngeal TB, including HIV; 6 months isoniazid if rifamycin interactions are a concern (HIV, transplant); adults 35-65 only if hepatotoxicity is not a concern (paraphrase). All kept, none ranked." Update DIS_ADULT to list Canada and NICE as well.
4. **Warnings (all 4), liver:** add: "WHO TPT handbook 6.1: hepatitis risk higher with daily alcohol, underlying liver disease, age over 65, other liver-metabolised drugs; hepatitis 'more likely when rifampicin is combined with isoniazid'. Canadian TB Standards: check ALT and bilirubin after 1 month (and CBC for rifamycin regimens); monthly if risk factors (previous drug-induced hepatitis, cirrhosis/chronic active hepatitis, hepatitis C, hepatitis B with abnormal transaminases) (paraphrase). NICE NG33: severe liver disease (Child-Pugh B or C) - specialist team; non-severe liver disease, abnormal liver tests, alcohol or drug misuse - caution and close liver monitoring (paraphrase)." Replace the "drafter adaptation" label on the seek_help liver line with: WHO TPT handbook 6.1 "Treatment need not be interrupted or changed unless there is anorexia, malaise, vomiting or clinically evident jaundice"; protracted vomiting, mental changes or bleeding mean impending liver failure, so stop the drug (paraphrase). Keep the "yellow skin or eyes, dark urine…" wording as a labelled adaptation.
5. **Warnings (all 4), interactions:**
   - Contraception line: add "Canadian TB Standards: use a barrier method or an intrauterine device during treatment".
   - HIV line: add "Canadian TB Standards: dolutegravir dose 'should be doubled when used with rifampin'; efavirenz no change; PIs and nevirapine significant interactions; involve an HIV specialist (paraphrase). WHO Module 5: children with HIV on lopinavir/ritonavir, dolutegravir or nevirapine - 6H most suitable (paraphrase)."
   - "Other rifampicin interactions" line: add "Canadian TB Standards: rifamycins lower levels of antihypertensives, anticoagulants, antifungals, methadone, some immunosuppressants, hormonal contraceptives, antiretrovirals (paraphrase)". Keep the WHO-PQ 4.5 GAP.
6. **Disagreements (all 4):** add "CDC 2020 and Canadian TB Standards 2022 (independent, agree) give adult mg/kg with maxima; WHO-PQ gives fixed band doses. A per-kg comparison needs arithmetic and is not computed here (no doses by inference); differences can run either way by age and weight. Both shown, not ranked (vetter B R3)." In the CDC alternative, set the label to "CDC/NTCA 2020 and Canadian TB Standards 2022 (adults): 3HR mg/kg doses (separate drugs)" and add to its quote the B1 Table 1 cell "Isoniazid: 5mg/kg Maximum: 300 mg Rifampin: 10mg/kg Maximum: 600 mg"; "3 months (90 doses)". Children's figures stay CDC-only.
7. **Pregnancy (all 4, R4):**
   - Set `avoid_in_pregnancy: true`.
   - Add the contraindication: "Pregnancy and first 3 months after delivery (Canadian TB Standards 2022: 'Isoniazid-based regimens should be avoided until 3 months postpartum in all but exceptional circumstances'; 'if tuberculosis preventive treatment is given during pregnancy, 4 months of daily rifampin (4R) is the preferred option'; TPT generally deferred until after delivery unless reactivation risk is very high - paraphrase). inference: applies to 3HR because it contains isoniazid. 4R is not in the dose table (GAP)."
   - Pregnancy warning: keep WHO-PQ and the WHO handbook, add WHO 6.1 "consider an alternative TPT regimen such as 3HR" in pregnancy on 1HP/3HP, and mark it "WHO and Canada differ (same use); Canada is stricter; both kept".
   - Breastfeeding: add the Canadian line (small amounts, unlikely substantial risk - paraphrase).
   - Add a disagreement line for the pregnancy conflict.
8. **hr_fdc_tb_prevention_3hr_65kg main (R1, R2):**
   - fixed_dose → "65 kg and over: STRICTER figure (CDC 2020 and Canadian TB Standards 2022, two independent sources, same use): isoniazid 5 mg/kg, maximum 300 mg, plus rifampin 10 mg/kg, maximum 600 mg, once daily for 3 months (90 doses). No HR 75/150 tablet count is printed for this figure. WHO-PQ TB068/TB085 print 5 tablets (isoniazid/rifampicin 375 mg/750 mg a day) for this band - shown as the alternative; it is above both maxima."
   - Add the alternative {label "WHO-PQ TB068/TB085 4.2: 5 tablets (HR 75/150)", when "65 kg and over, 3HR TB prevention, HR 75/150 FDC (WHO-PQ product sheet; above the CDC/Canada maxima)", fixed_dose "5 tablets of isoniazid 75 mg/rifampicin 150 mg once daily, taken alone, for 3 months (daily dose 375 mg/750 mg)", frequency "once daily", duration as now, min_weight_kg 65, covers_outside_main false, source_url U68, quote = the '65 kg and over' row}. The CDC/Canada alternative is removed from this entry, because it is now the main.
   - Replace the drafter's 65 kg disagreement with the R1 ruling text. Field note: "Vetter B round 16 R1/R2: same use, same quantity, stricter named as main; no tablet equivalent of 300/600 mg written (arithmetic, not printed)."
   - **Coordinator check after the merge:** confirm the calculator still returns this entry at 65 kg, shows fixed_dose and lists the WHO-PQ alternative with applies = True.
9. **New merge tests:**
   - the confirm gate on 'TB prevention';
   - each of the 4 keyword phrasings returns a dose (after change 1);
   - 'active TB not ruled out' returns confirm;
   - the band edges 24.99/25/29.99/30/34.99/35/64.99/65 kg;
   - 'tuberculosis' and 'tuberculosis treatment' never return a prevention dose;
   - the continuation call is unchanged;
   - pregnant=True returns pregnancy_warning AND the dose;
   - the 65 kg main text contains "300" and "STRICTER" and has no "4 tablets".

## Questions for the owner (sources cannot settle these)
- Ruling out active TB at a homestead: the sources require a clinical assessment plus a chest x-ray at minimum (Canada), "all available tools" (WHO) and a negative assessment (NICE). With no x-ray, should the offline AI treat active TB as NOT ruled out and decline 3HR? Needs an owner-policy DECIDE line.

## Sites needing approval
None.

## Next round (from this vet)
- Re-read NICE NG33 1.2.4.3 (the two reads conflict on the under-35 hepatotoxicity clause) and its children's latent-TB section.
- Read WHO Module 1 consolidated guidelines (who.int, 9789240096196) for the recommendation wording and strength on 3HR.
- Module 5 Table 3.2 (children's 3HR doses) and the handbook dosing annex are images. A text source (for example a WHO-PQ sheet for the H50/R75 dispersible FDC used for prevention) is needed before any under-25 kg entry.
- Source the active-TB symptom screen (seek_help is still drafter wording).
- Tool: the negation guard for confirm keywords (see build findings).

## Sweep: possible inaccuracies this vet relied on
- Every read was a fetch-tool summary. The Canadian pregnancy, contraception, dolutegravir and Table 1 text came as quotes in the second read; the rest of B1 is paraphrase.
- B3 (NICE) is paraphrase only, and its reads disagreed on one clause, which is not carried.
- B5's "two dispersible tablets" may be a summary artefact; the dosing table itself is an image.
- R4 applies Canada's "isoniazid-based regimens" sentence to 3HR by inference.
- R1 treats a printed daily maximum and a printed band dose as the same quantity. Lead may read the rule differently.
