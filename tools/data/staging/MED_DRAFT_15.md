# Medicine round 15, drafter (2026-12-24): WHO-PQ HR 75/150 continuation bands on the 4 adult HR entries

**MERGED 2026-12-24** after med vet A (0 PASS / 4 FIX) and B (3 PASS / 1 FIX) via `round15_merge.py` -> `round15_final_patch.json` (60 appended items, 0 live fields changed; backup `drug_doses.before_15merge.json`). The drafter text below is kept; merge fixes are listed under "Merge fixes". Files: `round15_build.py`, `round15_live_patch.json`, this note.
Lead ruling applied: the WHO-PQ HR bands go on as an ALTERNATIVE, and adult use is labelled as an inference.

**Web:** 3 searches, 6 fetches. who.int is approved (cards/approved_sites.txt line 340, grepped before each fetch). Every URL was fetched exactly as a search returned it. No redirects, no curl, no mirrors. All reads are fetch-tool summaries; the second read of each HR sheet gave per-cell quotes.

**Build:** `--validate-only` gives 4 patches, no errors, **0 live fields changed**, 52 items appended, live hash 9e176dfc165d70e0 unchanged. Guards are round 14's B1–B8 copied: a `set` or a stray key (`apend`) is refused by `check()` (spot-checked). pytest: 70 passed.

## Rows read (each sheet twice, two prompts; all four reads agree)
| Printed band | mg isoniazid/rifampicin | TB068 v2 (Lupin, Jul 2025) | TB085 WHO-recomm (Sep 2025) |
|---|---|---|---|
| Less than 25 kg | "An alternative formulation should be used…" | — | — |
| 25 to less than 30 kg | 150 mg/300 mg | 2 | 2 |
| 30 to less than 35 kg | 225 mg/450 mg | 3 | 3 |
| 35 to less than 65 kg | 300 mg/600 mg | 4 | 4 |
| 65 kg and over | 375 mg/750 mg | 5 | 5 |

- Both sheets say "patients weighing 25 kg or over" in 4.1, "taken once daily", and "used alone" for the continuation phase. TB068 adds "normally given for a total of 4 or 6 months, depending on the regimen".
- In 4.1–4.2, "adults", "children", "paediatric" and "elderly" do not appear (TB068 read 2; TB085 says the same for "adolescent" too).
- For the inference I re-read once each: TB070 (Lupin, Jul 2022) and TB090 (Mar 2026) section 4.2. Both say "…adults and children weighing more than 25 kg:", with 25–29.9: 2, 30–34.9: 3, 35–64.9: 4, 65 and over: 5. That matches the live HRZE entries.

## Patches (append only; one alternative per entry, clipped to the entry's band)
| Entry | Live main | WHO-PQ alternative | Agreement or conflict |
|---|---|---|---|
| hr_..._25to29kg | WHO 5.7: 2 (age-gated 19.99) | 25–<30 kg: **2**, covers_outside_main **True** | Conflicts with MSF/PIH 3. Agrees with WHO 5.7 (2) and SHINE (2) |
| hr_..._30to34kg | MSF/PIH: 2 | 30–<35 kg: **3** | Conflicts with MSF/PIH 2 and SHINE 2. Agrees with WHO 5.7 (3) |
| hr_..._35to54kg | MSF/PIH: 3 | 35–<55 kg (row 35–<65): **4** | Conflicts with MSF/PIH 3, and with SHINE 2 at 35–36.9 kg. Agrees with WHO 5.7 (4) |
| hr_..._55kg | MSF/PIH: 4 | 65 kg and over: **5** (min 65) | Conflicts with MSF/PIH 4. Agrees with WHO 5.7 (5). **55–<65 kg: 4 = MSF/PIH 4, recorded as a warning with no alternative** |

Each entry also gets:
- 1 disagreement;
- 1 or 2 warnings: the applies-to-adults note or the 55–<65 kg agreement, plus the labelled **inference** (facts 1 and 2);
- 4 sources: TB068 and TB085 hold the counts; TB070 and TB090 are tagged "inference support only, no HR count";
- 5 field notes (7 after merge: + vetter A V0, vetter B M3): the reads, the tier and one-publisher rule (R1/R2), the band edges (printed as "to less than", so no drafter choice), the prevention lead, and the append-only statement.

On 25to29 a warning says the old sentences "the MSF/PIH Appendix 13 row (no age limit printed) is the only row read that is not limited to children/adolescents" (warnings[15]), "only dose read… not limited to children/adolescents" (warnings[16]) and "the MSF/PIH row as the dose" (warnings[17]) are superseded. The old text is kept (warnings[15] added at merge: vetter A V2 = vetter B M1).
**Status: all 4 stay Provisional.** WHO-PQ and WHO 5.7 count as one publisher, and MSF/PIH differs.

## Calculator (patched temp copy, generic continuation indication, ages 15 and 40)
- **Age 40, 25–29.99 kg:** main dose withheld; MSF/PIH 3 and WHO-PQ 2 are both given on the first call.
- **Age 40, 30–54.99 kg and 65+ kg:** WHO 5.7 shows applies False; WHO-PQ shows applies True.
- **55–64.99 kg:** WHO-PQ shows applies False (agreement, by design).
- **Age 15:** same as age 40, except that WHO 5.7 also applies.
- **24.99 kg:** an error, as before (the sheets say an alternative formulation should be used below 25 kg).

## Decisions for the lead and vetters
1. **25to29: the alternative was added, not only a warning,** even though its count equals the main dose. The main dose is age-gated, so for age 20 and over WHO-PQ is not a duplicate: it is the only WHO row with no age gate. This follows the merged round-14 HRZE 25to29 precedent. Under 20 it shows as a second "2". To make it a warning only, drop alternative_doses from that patch.
2. Tier 1 for the WHOPARs, as ruled in round 14 (R1).

## Not drafted
- **TB prevention:** both HR sheets also indicate the tablet "for the prevention of tuberculosis in persons at risk", "taken alone once daily for 3 months" at the treatment doses. This is a different use and outside the brief, so it is recorded as a lead field note only and no dose was added.
- **WHO Table A4.1:** still not read; it stays a GAP, and no search was spent on it.

## Sweeps
- **New tests (for the merge):**
  - age 40 at 27 kg with the generic indication gets 2 doses (MSF/PIH and WHO-PQ);
  - age 40 at 32 and 37 kg: WHO-PQ applies True;
  - 60 kg: False; 65 kg: True;
  - no WHO-PQ alternative is doubled at the edges 30, 35, 55 and 65 kg.
- **Possible inaccuracies:**
  - Every read is a fetch-tool summary.
  - TB085 names no maker, so it may be WHO's template rather than a second product.
  - Adult use rests on an inference, not on printed text.
  - SHINE is still an unverified copy.
  - "Total of 4 or 6 months" is printed for the whole treatment, not the continuation phase alone. The duration field now labels "total for both phases" as a reading, not printed (vetter A V1 = vetter B M2, applied at merge).

## Merge fixes (2026-12-24, `round15_merge.py`; append only, staged items corrected before merging)
- **A V0 (all 4):** vetter A field note appended (rows confirmed cell for cell; TB085 is WHO-PQ recommended text).
- **A V1 = B M2 (all 4):** the alternative's `duration` now reads: "'Treatment is normally given for a total of 4 or 6 months, depending on the regimen' (WHO-PQ TB068 and TB085 section 4.2, …). The sheets do not say whether this total includes the intensive phase; reading it as the total for both phases is a reading, not printed (drafter round 15; relabelled vetter A round 15)." B M2 credited.
- **A V2 = B M1 (25to29):** the supersede warning also names warnings[15] ('Who the main dose is for'); warnings[15]-[17] themselves not edited.
- **A O1 (all 4):** the inference warning says "TB090 and TB070 both say" the intensive phase is generally followed by isoniazid and rifampicin.
- **A O2 (all 4):** TB085 source text adds "header 'WHO-recommended information for HCP'; product name a bracketed placeholder".
- **B M3 (all 4):** field note appended: no second publisher found this round.
- No count, band, gate or status change; all 4 stay **Provisional**. Tests: 74 pass (4 new round-15 tests). Grid: `round15_merge_calc_run.txt` (56 cases; 24.99 kg refused at all ages; 0 cases at 25 kg or over with no dose).
