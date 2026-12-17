# MED_VET_5a_A2 — vetter A redo (first of two), round5a (52 entries)
2026-12-17. Backup: `round5a.before_vetA2.json`. **4 of 6 WebSearches. 33 page fetches** (25 distinct pages, some re-read with narrower questions). No fetch limit was hit. All domains are approved (msf.org, ncbi.nlm.nih.gov, cdc.gov, merckmanuals.com, hse.ie, nhs.uk [rightdecisions.scot is a subdomain], aafp.org, medicines.org.uk, dailymed.nlm.nih.gov). The fetch tool returns summaries with short quotes, not raw text.
Calculator: merged temp copy `/home/claude/scratch/vet5aA2/data`, 8 people × 52 entries → `MED_VET_5a_A2_calc_run.txt`. validate() 0 errors; 0 duplicate ids. pytest: 38 passed on live data and 38 passed on merged data. `drug_doses.json` and the other staging files were not touched.

## Errors fixed (worst first)
| # | Entry | Problem | Fix |
|---|---|---|---|
| 1 | ciprofloxacin_typhoid | No maximum, so a 50 kg teen got 750 mg ×2. No opened page prints a typhoid cap (WHO ch.6, MSF typhoid, Merck 2024, CDC). | **Vetter adaptation, labelled:** max 500 mg per dose and 1000 mg a day, taken from MSF EssDr's 15 mg/kg child cap ("max. 500 mg") and its weight table ("adults and children 36 kg and over" 500 mg ×2). MSF's 750 mg cap is for septicaemia, a different use; it is shown in the text. The 15 y row now gives 500 mg. **Vetter B: confirm or reject.** |
| 2 | gentamicin_severe_newborn_0to7d | The writer mapped WHO "low birth weight" to under 2 kg without reading WHO's definition | The same book defines it as both under 2000 g (hypothermia text, 3.11.2) and under 2.5 kg (jaundice footnote). Both are recorded. For a 2.0–2.5 kg baby: MSF gives 5 mg/kg; WHO gives 3 or 5 mg/kg depending on the definition. Not ranked. |
| 3 | ampicillin/gentamicin/cefotaxime newborn ×6 | WHO neonatal meningitis duration was missing | Added: 3 weeks for meningitis, at least 7–10 days for serious infection, and change or refer if no better in 2–3 days (WHO 3.8/3.9) |
| 4 | cefotaxime newborn ×2 | WHO section 3.9 was missing (every 12 h under 7 days; every 6–8 h after 7 days). It agrees with MSF and differs from WHO's own table. Table route is IV only. | Added both WHO statements and the route note |
| 5 | gentamicin_severe_adult | avoid_in_pregnancy was set, but MSF says "administer only if clearly needed (risk of fetal ototoxicity)", not avoid | Flag cleared, so adult and child now match. Exact wording is in both. |
| 6 | tetracycline_cholera_adult | avoid_in_pregnancy rested on CDC leaving the drug out, not on "avoid" wording | Flag cleared. The omission is kept as a contraindication line. |
| 7 | permethrin_head_lice | avoid_in_pregnancy set; MSF says "prefer dimeticone" | Flag cleared; wording kept |
| 8 | doxycycline_cholera ×2 | Pregnancy basis was weak | Flag kept (adult). Added MSF cholera 2018 §5.1.6: doxycycline in pregnant women is a "usual contraindication", relative during an epidemic. Merck "including pregnant patients" and CDC's omission are still shown. |
| 9 | tinidazole ×2 | Pregnancy not covered; alcohol warning deleted as unsourced | MSF EssDr opened. Pregnancy: no contra-indication; divide doses and avoid prolonged use. Alcohol (antabuse) warning restored with its source. Added anticoagulant, lithium and phenytoin interactions and side effects. |
| 10 | benzyl_benzoate 2–12, adult | `[unverified]` "two applications" and interval | Confirmed. MSF gives two options: 24 h apart with a rinse between, or 10 min apart (once dry) and rinse after 24 h. For the over-12 column the wording appears to span it but this is not explicit; noted. |
| 11 | cefotaxime_newborn_eye | — | Added WHO's ceftriaxone alternative with its two different WHO caps: 125 mg (table) and 150 mg (3.12.2) |
| 12 | Others | — | Added WHO typhoid second line (azithromycin 20 mg/kg/day or ceftriaxone 80 mg/kg/day, 5–7 d); Merck adult azithromycin regimen; MSF cholera "cipro only if resistant to doxycycline and azithromycin"; the cloxacillin impetigo weight table (confirms age 10 is inclusive); WHO ch.6 cloxacillin and ampicillin child regimens; HSE low-dose failure warning; NHS FV table order |

**WHO newborn table (ch.3 §3.14, clean NCBI HTML):** all 8 WHO alternatives match the writer's cells:
- ampicillin 50 mg/kg every 12 h / every 8 h
- gentamicin 3 mg/kg (low birth weight) or 5 mg/kg in week 1; 7.5 mg/kg in weeks 2–4, with no low-birth-weight split
- cefotaxime every 12 h (premature) / every 8 h / every 6 h
- cloxacillin 25 or 50 mg/kg every 12 h / every 8 h

"Not re-verified" was removed from all 8. The brief said 9; there are 8 WHO alternatives. The 9th "WHO" figure, gentamicin 5 mg/kg for normal weight, sits in the disagreement text and is also confirmed. The WHO PDF now returns a captcha, so source URLs were moved to the ch3 HTML.

## Status (52): 15 Verified, 37 Provisional
Verified (two independent opened sources agree on the main dose):
- cholera: doxycycline, azithromycin, ciprofloxacin (child and adult for each)
- gentamicin_severe_child, cloxacillin_iv_child
- flucloxacillin_mastitis, clindamycin_mastitis
- nystatin ×2
- tetracycline_eye_newborn, permethrin_scabies, ivermectin_scabies

ciprofloxacin_shigellosis stays Provisional: MSF EssDr and MSF CG are one publisher, and the WHO dysentery chapter was not opened. All newborn entries stay Provisional because their alternatives are single-source figures that differ from the main dose.

## Not re-opened
- WHO Pocket Book chapter 5 (diarrhoea): WHO metronidazole 10 mg/kg (main of metronidazole_amoebic), WHO ciprofloxacin for dysentery, WHO nystatin 1–2 ml (the label now says "not re-opened")
- WHO annex 2: the page holds only PDF links
- General-advice warnings (washing bedding, Loa loa, syringe mixing, CDC sulfur) were not checked one by one. Every dose, band, route, duration and contraindication was checked.

## Open issues for vetter B
1. ciprofloxacin_typhoid 500 mg cap is a vetter adaptation. Accept it, or refuse children over a weight.
2. No tetracycline pregnancy source has been opened (MSF EssDr tetracycline oral is the likely one). The flag is now off; the CDC omission is shown as text.
3. Flags now follow "opened source says avoid":
   - set: ivermectin (MSF "avoid"), ciprofloxacin ×5 (MSF shigellosis "should be avoided"), doxycycline_cholera_adult (MSF "usual contraindication")
   - off: gentamicin, tetracycline, permethrin 1%
4. Benzyl benzoate over-12 interval wording spans columns; this is inferred.
5. Owner policy, carried over: mastitis entries start at 12 y; newborns are refused for cholera.
6. Brand and alternative names are still unsourced writer additions.

## Sites needing approval
None.

## New tests that may now be needed
- ciprofloxacin_typhoid at 34 kg and 50 kg: cap 500 mg.
- gentamicin week 1 at 2.2 kg: main 5 mg/kg; the WHO low-birth-weight alternative should not apply (alternative max 2 kg). Decide whether the 2.0–2.5 kg band needs the WHO 3 mg/kg shown.
- With pregnant=True: gentamicin_severe_adult, tetracycline_cholera_adult and permethrin_head_lice should no longer warn, and the contraindication text should still show.

## Possible inaccuracies relied on
- All reads are fetch-tool summaries with short quotes. The WHO table was read from HTML that the tool summarised; the cells matched on two separate reads.
- The ciprofloxacin typhoid cap borrows MSF's cap for a different use (labelled).
- The "low birth weight" cut-off used by the calculator alternative is still 2 kg (chosen). WHO prints both 2 kg and 2.5 kg.
- Several MSF pages were served from stored copies dated Oct 2026. The CDC cholera source dates from 2010 (Haiti) and the AAFP article from 2008 (AAFP notes a newer article exists).
- Band edges 0.0218/0.0219/0.0829, 17.99/18 and the 12 y cholera split are chosen. A source would settle them; a design of experiment would not help.
