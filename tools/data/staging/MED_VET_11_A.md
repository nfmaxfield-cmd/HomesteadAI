# Medicine vetter A, round 11 (2026-12-24)

I vetted this on my own and did not read MED_VET_11_B.md. I did **not** edit round11.json, round11_build.py or drug_doses.json (md5 7b0aabcc… unchanged; round11.json md5 361c61b0… unchanged). Everything below is for the merge script.

**Web:** 12 of 14 page fetches, 8 of 10 searches. Before every fetch I grepped the domain in cards/approved_sites.txt: cdc.gov, aafp.org, medicalguidelines.msf.org, who.int (extranet), medicines.org.uk, msdmanuals.com, nhs.uk (sps.nhs.uk), health.mil (jts.health.mil) and ncbi.nlm.nih.gov (pmc). Each URL was fetched exactly as a search returned it. No prompts, refusals or redirects. Every read is a fetch-tool summary with short quotes. Several came back as stored copies.

**Checks:** `round11_build.py --validate-only` gave no errors and 22 smoke calls. My extra calls are in `/home/claude/scratch/r11vA/run.py`, `run2.py` and `calc_run.txt` (not committed). AL band edges behave as intended: 4.99 kg → 2–<5, 5 → 5–<15, 15 → 15–<25, 25 → 25–<35, 35 → 35 kg and over, 1.9 kg refused. Dexamethasone at 40 kg goes to the child entry, which has the 4 mg cap. Acetazolamide at exactly 100 kg goes to the adult entry with its alternative. **Bug: the nifedipine prevention gate** (see N2).

## Priority asks
- **CDC Table 3.5.2, child acetazolamide prevention:** confirmed in two reads. The cell reads "Pediatric: 1.25 mg/kg every 12 hours, up to 125 mg". **New:** the CDC body text gives a second figure: "The pediatric dose is 2.5 to 5 mg/kg/day in divided doses, up to 125 mg, twice a day". That is 1.25 to 2.5 mg/kg per dose (vetter arithmetic). It was missing from the entry and must be added.
- **CDC child dexamethasone and HACE:** the treatment row's Indication cell is "AMS, HACE treatment". Its single Dose cell holds three lines: "AMS: 4 mg every 6 hours" / "HACE: 8 mg once, then 4 mg every 6 hours" / "Pediatric: 0.15 mg/kg/dose every 6 hours up to 4 mg". The pediatric line has no use label of its own, so it covers the row: both AMS and HACE. That reading rests on the table layout. AAFP gives a child dose for AMS only. So the child HACE entry has a single source and stays **Provisional**.
- **AL 2–<5 kg:** this band is no longer single-source. PMC12590907 (CALINA study, *Trop Med Health* 2025;53:151, peer-reviewed, Tier 1) used the same dose: two 2.5/30 mg dispersible tablets, twice daily for 3 days, for infants "< 5 kg body weight but ≥ 2 kg". Its cohort 2 was aged 1–28 days, and the youngest infant was 1 day old. It says the tablet "has been approved by Swissmedic as the first malaria medicine for newborns and young infants (2– < 5 kg body weight)". The paper also says WHO currently recommends ACT "at the same mg/kg body weight target dose as for children weighing ≥ 5 kg" and calls that "not evidence-based". **newborn_ok should be true for this band**, because sources now address newborns. CDC still says "Not recommended for infants <5 kg", so the entry stays **Provisional** (disagreement on whether to dose at all).
- **3-day AL course, Verified?** **No, keep Provisional.** Tablets per dose agree in MSF, CDC and MA091. But total course (6 vs 10 doses) is a critical fact, and a Tier 1 source (CDC Table 1) disagrees for the same use. This follows the round-10 macrogol precedent. Also, CDC's stated reasons ("immune status, and body size of U.S. travelers") describe the owner's household. **New:** CDC Table 1 does not offer the 3-day course for falciparum at all. CDC uses a 3-day AL course only in Table 2 (P. vivax) and Table 3 (P. malariae).

## Independence ruling
**The CDC Yellow Book table and the AAFP article are not two independent sources.** The two pages themselves show this. AAFP is a summary of the WMS guideline in *Wilderness Environ Med*, June 24 2019. The CDC page lists "Luks, A. M., et al. … Wilderness Medical Society clinical practice guidelines … 2024 update" among its sources. They are separate editions of the same panel's guideline, published by separate bodies. That protects against copying errors but not against an error in the shared upstream. MSD Manuals (author Andrew M. Luks, updated Jul 2026, citing WMS 2024) belongs to the same family. My test: two sources count as independent unless the page shows they come from the same upstream.

Two sources pass that test:
- **NHS SPS** "Using medicines for preventing acute mountain sickness" bases its advice on NaTHNaC/Fit for Travel and Cochrane reviews.
- **JTS (US DoD Joint Trauma System) altitude CPG infographic** (Tier 1, undated) names no basis.

Result: entries resting only on CDC + AAFP (+ MSD) become **Provisional**. Entries with an SPS or JTS agreement stay **Verified**, but only if the merge adds that source. If the merge does not add it, the entry is Provisional too.

## Per entry
| id | verdict | change |
|---|---|---|
| artemether_lumefantrine_malaria_2to4kg | **FIX** | `newborn_ok: true`. Add the CALINA source and quotes above. Drop "(MSF only)" and "single source" from indication and field notes, and say "MSF + CALINA; CDC not recommended". Keep CDC's sentence and keep Provisional. Rewrite the seek_help "get help" line to stop citing a single source. |
| artemether_lumefantrine_malaria_5to14kg | **FIX** | Common AL fixes A1–A3. Provisional stands. |
| artemether_lumefantrine_malaria_15to24kg | **FIX** | A1–A3. |
| artemether_lumefantrine_malaria_25to34kg | **FIX** | A1–A3. |
| artemether_lumefantrine_malaria_35kg | **FIX** | A1–A3. |
| acetazolamide_altitude_prevention_adult | **FIX** | Add SPS: "Use acetazolamide 125mg twice daily (off-label)". Start 1–2 days before ascent and continue at least 2 days after reaching the highest point. Give the second dose at dinnertime. Do a 2-day trial before the trip. "Avoid acetazolamide in people with a history of anaphylaxis or other severe allergy to sulphonamide." Add JTS: "acetazolamide 125mg PO BID" for rapid ascent to 2500–3500 m, started before ascent (the summary's start wording was garbled, so use a paraphrase). Add both SPS and JTS durations to the duration disagreement. Add the CDC quote "people allergic to sulfa antibiotics can take acetazolamide". Add MSD: "should not be given to patients with a history of anaphylaxis to sulfa medications". Verified stands, given SPS + JTS. The >100 kg alternative is CDC only (">100 kg body weight"), which is fine. |
| acetazolamide_altitude_prevention_child | **FIX** | Add the CDC body-text figure as a second CDC alternative: "2.5 to 5 mg/kg/day in divided doses, up to 125 mg, twice a day" (= 1.25–2.5 mg/kg per dose, vetter arithmetic). Update the disagreement: the CDC table (1.25) and CDC text disagree inside CDC; AAFP/WMS 2019 gives 2.5. Delete "Vetters: re-open…" (done). The main dose stays at 1.25 (stricter, same use and quantity). Provisional. |
| acetazolamide_altitude_treatment_adult | **FIX** | Add JTS: "Administer acetazolamide - 250mg every 12 hours" (AMS score 10–12). Add the CDC quote "the only dose studied for treatment is 250 mg". Add AAFP's label "adjunct". Verified stands only with JTS added. |
| acetazolamide_altitude_treatment_child | **FIX** | **Verified → Provisional** (CDC + AAFP only, both WMS). |
| dexamethasone_altitude_prevention_adult | **FIX** | **Verified → Provisional** (main dose from WMS family only). Add an alternative: 4 mg every 6 hours. AAFP: "Dosages of 4 mg every six hours can be considered in very high-risk situations". JTS: "dexamethasone 4mg q6h and acetazolamide 125mg PO BID" for rapid ascent to 3500 m or higher. Two sources, use "very high risk / rapid ascent ≥3500 m". |
| dexamethasone_ams_treatment_adult | **FIX** | Verified stands (JTS "dexamethasone - 4mg every 6 hours" agrees). Add JTS as a source. Add a JTS disagreement: "max of 2 doses" and "No ascent until ≥24 hours after last dose" (military field use), against CDC "rarely needed beyond 1–2 days". Add MSD "2 to 4 mg orally every 6 hours" as a labelled WMS-family reading. Keep all, not ranked. |
| dexamethasone_hace_adult | **FIX** | Add JTS "dexamethasone - 8mg followed by 4mg every 6 hours" and MSD ("may be given IM or IV"). Verified stands with JTS. Route "oral" with IV/IM in text is acceptable. |
| dexamethasone_ams_treatment_child | **FIX** | **Verified → Provisional** (CDC + AAFP only). |
| dexamethasone_hace_child | PASS | Provisional is right. Optional: add the cell-layout field note above. |
| nifedipine_hape_treatment_adult | **FIX** | Add JTS: "Extended release: 30mg orally every 12 hours" (agrees with CDC) and "Immediate release: 20mg orally every 8 hours". **New disagreement:** JTS says *immediate*-release for 20 mg every 8 h, CDC says "20 mg SR version every 8 hours". Same amount and interval, different product. Keep both, not ranked. Add the warnings: MSD "systemic hypotension is a possible complication"; MSD "Diuretics (eg, furosemide) are contraindicated" in HAPE; AAFP "descend at least 3,300 ft while minimizing exertion". Provisional stands. |
| nifedipine_hape_prevention_adult | **FIX** | **Verified → Provisional** (CDC, AAFP and MSD "sustained-release nifedipine 30 mg orally twice a day" are all WMS family). **Gate bug:** the question says "call again with 'history of HAPE' in the indication", but that call returns "No vetted Nifedipine entry" because "history" is not in the base use. Change the question to "call again with indication set to nifedipine_hape_prevention_adult". Add the hypotension warning. |
| ibuprofen_altitude_prevention_adult | **FIX** | Add the rest of the AAFP sentence: "…more effective than placebo, but a smaller study found no benefit." Add the CDC wording "not quite as effectively as acetazolamide". Provisional stands. |

**Common AL fixes**
- **A1.** MA091 4.4, as I read it: "Artemether/lumefantrine has not been evaluated for the treatment of malaria due to P. vivax". Change "Not for P. vivax, ovale, malariae or knowlesi on this label" to that quote. Mark ovale/malariae/knowlesi and the mixed-infection line **[unverified - vetter A did not see them]**.
- **A2.** Add to the course disagreement: "CDC uses a 3-day AL course only for P. vivax (Table 2) and P. malariae (Table 3); Table 1 (falciparum/unknown) gives 5 days only." Add an **inference** line: "CDC's stated reasons (immune status and body size of U.S. travelers, partial artemisinin resistance) describe a non-immune North American household. Inference from CDC footnote 5; no dose number added." Do not rank the two courses.
- **A3.** MSF's QT risk factors: "electrolyte disturbances, pre-existing cardiac or renal disorders, and older patients". Make sure the QT caution item carries all of them.

## Confirmed as drafted (word-for-word checks passed)
- **MSF AL:** every band, "2 times daily for 3 days", D1 "8 to 12 hours later", "no contra-indication", food, vomiting and dispersal.
- **CDC AL:** bands, 4 tabs adult, five-day course, footnotes 1–5, pregnancy all trimesters (Table 4, June 26 2026).
- **MA091:** bands, 6 doses, 8 h apart, 4.3 list (paraphrase), the first-trimester quote and breast milk.
- **CDC Table 3.5.2:** every adult cell. 125 / 250 if >100 kg; treatment 250 and child 2.5 mg/kg up to 250; dexamethasone 2 q6h or 4 q12h with child "not recommended for prophylaxis"; AMS 4 q6h; HACE 8 then 4 q6h, PO/IV/IM; nifedipine 30 SR q12h or 20 SR q8h.
- **AAFP:** every dose quote, the taper over 10 days, risk wording, sulfa contraindication, no pregnancy statement.
- **SmPC:** 4.1 has no altitude use; 4.3 includes sulphonamide hypersensitivity; 4.6 "should not be used in pregnancy, especially during the first trimester" and "extreme caution … lactating women". The avoid_in_pregnancy flag stands.

## Missing fields (still GAP, not holds)
- Dexamethasone and nifedipine contraindications, pregnancy and breastfeeding for altitude use. None of the 12 pages I read covers them, apart from MSD's hypotension line.
- Acetazolamide breastfeeding flag: the SmPC says "extreme caution", but there is no avoid_in_breastfeeding field (only text). The coordinator should decide whether the schema should carry it.
- Treatment lengths for acetazolamide, dexamethasone and nifedipine.
- Child nifedipine/amlodipine doses ("amlodipine is preferred in children under 50 kg", CDC).
- MA091 4.5 interactions (efavirenz, ritonavir, mefloquine and so on) appear in the source quote but not in the warnings. I did not re-confirm them (my read did not cover 4.5).

## Required changes for the merge script
1. AL 2–<5 kg: `newborn_ok=true`. Add the CALINA source, quotes and field note. Remove the single-source wording. Stays Provisional.
2. All four AL ≥5 kg bands: A1, A2, A3.
3. Status **Verified → Provisional** for acetazolamide_altitude_treatment_child, dexamethasone_altitude_prevention_adult, dexamethasone_ams_treatment_child and nifedipine_hape_prevention_adult.
4. Add the JTS source to acetazolamide_altitude_prevention_adult, acetazolamide_altitude_treatment_adult, dexamethasone_ams_treatment_adult, dexamethasone_hace_adult and nifedipine_hape_treatment_adult. Also add SPS to acetazolamide_altitude_prevention_adult. Any of the three Verified entries that can't get JTS (or SPS) added becomes Provisional.
5. acetazolamide_altitude_prevention_child: add the CDC 2.5–5 mg/kg/day alternative and update the disagreement.
6. dexamethasone_altitude_prevention_adult: add the 4 mg q6h very-high-risk alternative (AAFP + JTS).
7. Disagreements and warnings: JTS "max of 2 doses" and the 24-hour no-ascent rule; MSD dexamethasone 2–4 mg; nifedipine IR vs SR at 20 mg q8h; nifedipine hypotension; no diuretics in HAPE; HAPE descent of at least 3,300 ft; SPS and CDC sulfa quotes; ibuprofen "smaller study found no benefit".
8. nifedipine_hape_prevention_adult: change the confirm question so it tells the caller to use the entry id. Add a test that the gate can be passed.
9. Tests: pin the AL edges (4.99 / 5 / 15 / 25 / 35 kg, 1.9 kg refused, and a 2–4.9 kg newborn now allowed); the nifedipine id call returns a dose.

## Holds
None.

## Open for vetter B / coordinator
- Every read was a fetch-tool summary. The JTS page is an undated infographic, and its basis is unknown (assumed independent by my test). If B finds it is WMS-derived, the three entries that rely on it become Provisional.
- CDC cites WMS **2024**, while AAFP summarises WMS **2019**. The 1.25 vs 2.5 mg/kg child difference may be a change between guideline editions. I could not confirm this, because wms.org is not approved and the 2024 guideline was not read.
- **Sites needing approval:** none were used beyond the approved list. wms.org (WMS guideline) is still unapproved and would settle the edition question.

## Merge recommendation
Merge after vetter B, provided B agrees. Do it in one step with the changes above.
