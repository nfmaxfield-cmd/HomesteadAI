# MED_VET_6a1_A — vetter A (first of two), round6a1 (44 entries: infections)
2026-12-17. Backup: `round6a1.before_vetA.json`. **1 of 5 WebSearches; 15 page fetches.** All domains approved (medicalguidelines.msf.org, nice.org.uk, cdc.gov). The fetch tool returns summaries with short quotes. Several pages were stored copies dated Oct–Dec 2026. Fix script: `/home/claude/scratch/vet6a1/fix.py`.
Calculator: merged temp copy `/home/claude/scratch/vet6a1/data` (live table + 44), 7 people × 44 → `MED_VET_6a1_A_calc_run.txt`. validate() found 0 errors and 0 duplicate ids. pytest passed 38/38 on live data and 38/38 on the merged copy. round6a.json, round6a2.json and drug_doses.json were not touched.

## Errors fixed (worst first)
| # | Entry | Problem (as the page prints it) | Fix |
|---|---|---|---|
| 1 | azithromycin_shigellosis | The days 2–5 alternative had no cap, so a 50 kg child got 300 mg, more than the adult 250 mg. MSF Essential drugs prints "6 mg/kg (max. 250 mg) once daily from D2 to D5". | Added max 250 mg. The day-1 500 mg cap was a writer adaptation; it is now printed ("12 mg/kg (max. 500 mg)"). Source added. |
| 2 | 3 obstetric IV entries | The warning gave the postpartum rule (evacuate after 24–48 h of antibiotics) for septic abortion as well. MSF 2019 pp.30–31 says "Perform uterine evacuation as soon as possible, irrespective of gestational age". | Both rules are shown, each labelled with its use. MSF 11.4 adds "immediately if unstable". |
| 3 | 3 obstetric IV entries | "Give the first dose and get skilled help" was presented as MSF guidance. The MSF 2019 section says nothing about a dose before referral. | Relabelled as a WRITER ADAPTATION. |
| 4 | amoxicillin_clavulanate_pyelonephritis_40kg | Frequency was "2 to 3 times daily (by tablet ratio)". The page prints 2×500/62.5 mg **2 times daily** (8:1) and 1×875/125 mg **2 times daily** (7:1). | Frequency set to 2 times daily, with the tablet split. The field note "split not on this page" was wrong and was removed. |
| 5 | 4 ceftriaxone entries | None had a cephalosporin allergy contraindication. The lidocaine warning cited a typhoid page that was not opened. | Added from MSF Essential drugs: allergy to cephalosporins or penicillins ("cross-sensitivity may occur"), neonates with jaundice or on calcium, renal dose limit, pregnancy and breastfeeding "no contra-indication". The warning now cites the pyelonephritis page and Essential drugs. |
| 6 | gentamicin_tularemia | "Do not exceed 7.5" was presented as CDC. The CDC footnote age split was missing. | Relabelled as a writer adaptation. Added alternatives from the CDC footnote's cited reference: 7.5 mg/kg (1 month to 10 years) and 6 mg/kg (over 10). Also the CDC note on monitoring blood levels and kidney function. |
| 7 | 8 ciprofloxacin entries | The pregnancy wording came from the shigellosis page, but that page was not in the sources. The pyelonephritis entry said "see ciprofloxacin_shigellosis for cautions (tendons, QT, antacids)", which no opened page supports. | Added sources. Added the second MSF wording, "reserved for severe infections, when there is no therapeutic alternative"; both wordings are kept. Added the fluoroquinolone allergy contraindication and the adverse-effect warnings that were read. Removed the unsourced cross-reference. |
| 8 | ciprofloxacin_burn_infection | The 500 mg child cap was a writer adaptation. | It is now supported by MSF Essential drugs "15 mg/kg (max. 500 mg) 2 times daily", the same regimen. That figure is printed for shigellosis and anthrax, and the entry is labelled as borrowing it from those uses. |
| 9 | doxycycline_tularemia ×2 | The NICE NG184 tetracycline warning was cited, but NICE was not in the sources. NICE's sentence also covers children under 12. | Source added. Conflict entered: NICE says no tetracyclines under 12 (bites); CDC gives doxycycline from 1 month (tularemia). Both are kept and not ranked. |
| 10 | trimethoprim ×3 | The "first-trimester birth defects" wording was a paraphrase. | Replaced with the exact NICE wording (teratogenic risk, folate antagonist). Added NICE's note that it is "sometimes used in pregnancy when given with folic acid 5 mg daily in the first trimester". |
| 11 | ceftriaxone_pyelonephritis, ciprofloxacin_pyelonephritis_adult | The signs in infants and the admission list were not as printed. | Replaced with the page text. Added complicated pyelonephritis (obstruction, abscess, emphysematous). |
| 12 | Smaller additions | | Bites: courses can be extended to 7 days, plus the off-label/BNFC note. Tularemia: CDC says "consider starting with an aminoglycoside" (the entries said "start with gentamicin"), and the drugs are off-label (not FDA-approved). Cellulitis: full admission list, and cefalexin listed as the other option. Amoxicillin in pregnancy: NICE culture rule and the nitrofurantoin-at-term haemolysis warning. Septic abortion: malaria and STI search, iron and folic acid. |

## Checked and match
MSF Shigellosis (every dose and cap). MSF Cystitis (every figure, plus nitrofurantoin last month). NICE NG109 (every child band, the 200 mg trimethoprim max, adult and pregnancy rows; no cefalexin max). MSF Pyelonephritis (ceftriaxone 50 mg/kg, adult 1 g, ciprofloxacin, cefixime). MSF Cellulitis (25 mg/kg under 40 kg, both ratios). NICE NG184 (doxycycline 200 then 100–200, metronidazole 400 three times a day, co-trimoxazole bands). MSF Burns (all four doses; no duration or max). CDC Tularemia (every row and cap). MSF EONC 2019 and ONC 11.4 (all IV doses, every 8 h, gentamicin 5 mg/kg).

## Child caps (adaptations)
- azithromycin: now printed (500 / 250 mg).
- ciprofloxacin_burn: printed for the same regimen in another use.
- **Still adaptations:** ceftriaxone_pyelonephritis 1 g. No pyelonephritis child max is printed. Other uses print shigellosis max 1 g daily and Essential drugs max 4 g, with 50 kg and over taking the adult 1–2 g; these are in the entry. **cefazolin_burn_infection 2 g:** no MSF Essential drugs cefazolin page is on an approved domain (search returned only msf.org lists and unicat).

## Pregnancy flags
- pregnancy_only stays on the 3 obstetric entries and on the cefalexin and amoxicillin pregnancy entries.
- avoid_in_pregnancy kept, with exact wording: ciprofloxacin (MSF "should be avoided" plus Essential drugs "reserved for severe infections…"), trimethoprim (NICE), doxycycline (NICE).
- In the calculator run, all 7 adult entries with the flag warned for a pregnant adult.
- Not set: levofloxacin (no opened page says avoid) and gentamicin (CDC is silent).

## Status (44): 0 Verified, 44 Provisional
No entry has two independent Tier 1/2 publishers. MSF CG and MSF Essential drugs count as one source.

## Not re-opened
None. Every drafter URL was re-opened. Extra pages opened: MSF Essential drugs for ciprofloxacin, ceftriaxone and azithromycin.

## Open issues for vetter B
- Co-trimoxazole 120/240/480 mg: NICE does not say whether these are the combined SMX+TMP amount. The "combined" reading is still writer knowledge (BNFC would settle it; it is not approved).
- The NICE NG184 "children under 12" clause is a fetch-tool paraphrase; it needs the exact sentence.
- The gentamicin age-split edge 10.99/11 is a vetter conversion of "≤10 / over 10 years".
- The CDC child gentamicin range (7.5 mg/kg at 50 kg = 375 mg) is above the adult 6 mg/kg (300 mg). Both are printed and kept.

## Sites needing approval
None.

## Owner questions (other; policy)
These are carried from the drafter: (1) keep the "child cap = the page's adult dose" rule (it now applies only to ceftriaxone_pyelonephritis and cefazolin_burn)? (2) Should pregnancy-only entries start at 12 years?

## Sweep 1: new tests that may now be needed
- azithromycin_shigellosis at 41/42 kg: the days 2–5 cap starts biting at 250 mg.
- gentamicin_tularemia at age 10.5 and 11: alternative switch.
- pregnancy_only entries with pregnant=True at 15 y.
- ciprofloxacin_burn at 34 kg: the cap starts at 500 mg.

## Sweep 2: possible inaccuracies relied on
- Every read is a fetch-tool summary. NICE NG184 and CDC came back as paraphrases, though every figure matched the drafter's.
- The NICE NG109 and NG184 PDFs are stored copies with no retrieval date.
- Chosen numbers that a source would settle (a design of experiment would not help): band edges 0.083/17.99/18, min_age 12 for pregnancy entries and 16 for adult cystitis, 10.99/11, and the 1 g and 2 g caps.
