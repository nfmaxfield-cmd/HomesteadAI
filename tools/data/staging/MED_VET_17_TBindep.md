# MED_VET_17 — TB entries: independent-source check (MSF + StopTB) — 2026-12-24
Independent medicine vetter. Staging only; no live file or card edited. Fetch-tool summaries (not raw page text) unless marked as quotes.

## Sources opened
- MSF-ED-H: https://medicalguidelines.msf.org/en/viewport/EssDr/english/isoniazid-h-oral-16683911.html — MSF Essential Drugs, "Dosage", last updated June 2021
- MSF-ED-R: https://medicalguidelines.msf.org/en/viewport/EssDr/english/rifampicin-r-oral-16684593.html — "Dosage", June 2021
- MSF-ED-Z: https://medicalguidelines.msf.org/en/viewport/EssDr/english/pyrazinamide-z-oral-16684524.html — "Dosage", June 2021
- MSF-ED-E: https://medicalguidelines.msf.org/en/viewport/EssDr/english/ethambutol-e-oral-16683637.html — "Dosage", August 2022
- MSF-TB-16.3: https://medicalguidelines.msf.org/en/node/1183 — MSF Tuberculosis guideline, ch.16 "16.3 Latent tuberculosis infection treatment regimens", 16.3.2, Table 16.2 (3HR)
- MSF-TB-A13: https://medicalguidelines.msf.org/ar/node/1205 — "Appendix 13. Daily dose of TB drugs using fixed-dose combinations" (already a live source; fetch tool could not map tablet counts to bands — table garbled)
- STB-2009: https://www.stoptb.org/sites/default/files/2024-10/Interim%20Paediatric%20FDCs%20dosing%20instructions_Sept%202009.pdf — WHO "Dosing instructions for the use of currently available fixed-dose combination TB medicines for children", Sept 2009, Document 1 "Detailed information" > "Introduction" (publisher named on it is WHO, hosted on stoptb.org)
- STB-disp: https://stoptb.org/sites/default/files/imported/page/gdf_drug_sheets_dispersible_eng.pdf — GDF single-drug dispersible sheets, undated (isoniazid sheet 7 "15–20 mg/kg"; ethambutol sheet 4 "15–25 mg/kg/day")
- https://www.stoptb.org/node/15449 — landing page only, no doses.

## Independence notes
- MSF Essential Drugs and MSF TB guideline (live source guideline-1063 / node 1205 / node 1183) are the SAME publisher (MSF). MSF-ED agreement does NOT add a second independent source for the 7 single-drug entries (as vetter A already ruled for rifampicin_brucellosis).
- MSF-TB-16.3 IS a new publisher for the 3HR prevention entries (their live sources are WHO-PQ, WHO TBKSP, CDC, Canada, NICE).
- STB-2009 is WHO-authored: independent of MSF (helps the single-drug child entries), NOT independent of WHO/WHO-PQ. It is 2009 and gives no maximum daily dose ("The recommended doses are generally below the upper limit of the dose ranges").
- STB-disp: isoniazid 15–20 mg/kg is not the first-line child range in any live entry and the sheet gives no use or date — treated as a DIFFERENT USE (likely high-dose/other regimen; vetter reading, not printed), not compared.
- No adult first-line FDC dosing page found on stoptb.org (3 searches).

## Table
| entry id | live dose | MSF figure + URL | StopTB figure + URL | verdict | recommendation |
|---|---|---|---|---|---|
| isoniazid_tb_child_under30kg | 7–15 mg/kg once daily, max 300 mg | "Child under 30 kg: 10 mg/kg (7 to 15 mg/kg) once daily"; "Do not exceed 300 mg daily" (MSF-ED-H) — same publisher | "isoniazid: 10 mg/kg/d (10 to 15 mg/kg/d)", no max (STB-2009, WHO, children) | MSF agree. StopTB/WHO DISAGREES on lower bound: same use (child first-line TB treatment), WHO 2009 range 10–15 vs MSF 7–15; target 10 mg/kg same in both | Add WHO 2009 range as alternative/disagreement, labelled 2009 WHO interim; status stays Provisional (range disagrees; max single-publisher) |
| isoniazid_tb_30kg_adult | 4–6 mg/kg, max 300 mg | "Child 30 kg and over and adult: 5 mg/kg (4 to 6 mg/kg) once daily"; max 300 mg (MSF-ED-H) — same publisher | not covered ("Children over 30 kg should follow adult guidelines", STB-2009) | agree (MSF only) | No change: Provisional |
| rifampicin_tb_child_under30kg | 10–20 mg/kg, max 600 mg | "Child under 30 kg: 15 mg/kg once daily"; "Do not exceed 600 mg daily" (MSF-ED-R; no range printed) — same publisher | "rifampicin: 15 mg/kg/d (10 to 20 mg/kg/d)", no max (STB-2009) | agree (range and target) | Range now has 2 independent agreeing Tier 1 sources (MSF/PIH + WHO 2009). Max 600 mg still MSF-only -> Verified only if lead accepts a second publisher for the max (e.g. a WHO page already in the table); otherwise stays Provisional |
| rifampicin_tb_30kg_adult | 8–12 mg/kg, max 600 mg | "Child 30 kg and over and adult: 10 mg/kg once daily"; max 600 mg (MSF-ED-R) — same publisher | not covered | agree (MSF only) | No change |
| pyrazinamide_tb_child_under30kg | 30–40 mg/kg, max 2000 mg | "Child under 30 kg: 35 mg/kg (30 to 40 mg/kg) once daily"; "Do not exceed 2 g daily" (MSF-ED-Z) — same publisher | "pyrazinamide: 35 mg/kg/d (30 to 40 mg/kg/d)", no max (STB-2009) | agree | As rifampicin child: range 2 independent sources; max single-publisher -> Provisional unless max second-sourced |
| pyrazinamide_tb_30kg_adult | 20–30 mg/kg, max 2000 mg | "Child 30 kg and over and adult: 25 mg/kg (20 to 30 mg/kg) once daily"; max 2 g; renal impairment "25 mg/kg 3 times weekly" (MSF-ED-Z) | not covered | agree (MSF only) | No change. Note: renal-impairment schedule (MSF-ED-Z) not in live entry — candidate field note |
| ethambutol_tb | 15–25 mg/kg child and adult, max 1200 mg | "Child and adult: 15 to 25 mg/kg once daily"; "Do not exceed 1200 mg daily"; renal "15 to 25 mg/kg 3 times weekly" (MSF-ED-E) | child: 15–25 mg/kg/d (STB-2009 Document 2 comparison table); 15–25 mg/kg/day (STB-disp sheet 4) | agree | Child range: 2 independent sources (MSF + WHO 2009; GDF sheet a third, undated). Adult range and max MSF-only -> stays Provisional for adults; lead may split or keep. Renal schedule candidate field note |
| hrze_fdc_tb_intensive_25to29kg | 2 HRZE tablets | not found on MSF pages opened (A13 garbled) | not covered (2009 doc uses superseded formulations; tablet counts not extracted) | not covered | No change |
| hrze_fdc_tb_intensive_30to34kg | 2 tablets | A13 (same book as live source): counts rise from 30–34 kg — band count not readable | not covered | not covered | No change |
| hrze_fdc_tb_intensive_35to39kg | 2 1/2 tablets | A13 not readable for this band | not covered | not covered | No change |
| hrze_fdc_tb_intensive_40to54kg | 3 tablets | A13 not readable for this band | not covered | not covered | No change |
| hrze_fdc_tb_intensive_55kg | 4 tablets | A13: "reaching 4 tablets at 55 kg and above" (same book, fetch summary) | not covered | not covered independently (same-book re-read agrees) | No change |
| hr_fdc_tb_continuation_25to29kg | 2 HR tablets | not found | not covered | not covered | No change |
| hr_fdc_tb_continuation_30to34kg | 2 tablets | A13: "2 tablets at 30-34 kg" (same book) | not covered | not covered independently (same-book agrees) | No change |
| hr_fdc_tb_continuation_35to54kg | 3 tablets | A13 not readable for this band | not covered | not covered | No change |
| hr_fdc_tb_continuation_55kg | 4 tablets | A13: "4 tablets at 55 kg and above" (same book) | not covered | not covered independently (same-book agrees) | No change |
| hrz_fdc_tb_child_3to3_9kg | 0.75 tablet | Treatment: A13 "no band" under 4 kg. Different use (3HR prevention, MSF-TB-16.3): under 4 kg "2 ml per kg" of HR 50/75 dispersed in 10 ml (10 mg/kg H, 15 mg/kg R) | not covered | not covered (MSF figure is a different use: prevention) | No change; MSF neonate 3HR figure is for a different use — do not merge |
| hrz_fdc_tb_child_4to7_9kg | 1 tablet (HRZ / HR) | Different use (3HR prevention, Table 16.2): 4 to 7.9 kg "1 tab" HR 50/75 | not covered | not covered for treatment; same HR count for prevention | No change; may cite as different-use corroboration only |
| hrz_fdc_tb_child_8to11_9kg | 2 tablets | Prevention Table 16.2: 8 to 11.9 kg "2 tab" | not covered | not covered (different use agrees) | No change |
| hrz_fdc_tb_child_12to15_9kg | 3 tablets | Prevention Table 16.2: 12 to 15.9 kg "3 tab" | not covered | not covered (different use agrees) | No change |
| hrz_fdc_tb_child_16to24_9kg | 4 tablets | Prevention Table 16.2: 16 to 24.9 kg "4 tab" | not covered | not covered (different use agrees) | No change |
| hr_fdc_tb_prevention_3hr_25to29kg | 2 HR 75/150 tablets daily, 3 months | Table 16.2: 25 to 29.9 kg "2 tab" HR 75/150; once daily 3 months (MSF-TB-16.3) | not covered | agree | Add MSF-TB-16.3 as independent source (new publisher vs WHO-PQ/CDC/Canada). Tablet count now WHO-PQ + MSF agree -> candidate Verified if no other critical fact is single-source |
| hr_fdc_tb_prevention_3hr_30to34kg | 3 tablets | Table 16.2: 30 to 34.9 kg "3 tab" | not covered | agree | Same as above: candidate Verified |
| hr_fdc_tb_prevention_3hr_35to64kg | 4 tablets | Table 16.2: "≥ 35" kg "4 tab" | not covered | agree | Same as above: candidate Verified |
| hr_fdc_tb_prevention_3hr_65kg | main: H 300 mg + R 600 mg daily (CDC, Canada); alternative WHO-PQ 5 tablets | Table 16.2: "≥ 35" kg "4 tab" HR 75/150 — no upper band; 4 x 75/150 = 300/600 mg (vetter arithmetic) | not covered | agree with main (stricter) figure; disagrees with WHO-PQ 5-tablet alternative (already shown) | Add MSF as third source for the main figure. MSF PRINTS a tablet count covering 65 kg+ (4 tablets of HR 75/150) — this answers the live note "No HR 75/150 tablet count is printed for this figure"; recommend lead adds "4 tablets (MSF Table 16.2, ≥35 kg band)" and closes the round-16 owner policy question as source-settled |

## Gaps seen (not in live table)
- MSF-TB-16.3 covers 3HR under 25 kg (dispersible HR 50/75: <4 kg 2 ml/kg; 4–7.9 1; 8–11.9 2; 12–15.9 3; 16–24.9 4 tab). Live 3HR entries start at 25 kg -> candidate new prevention entries (writer task).
- MSF-ED-H also gives isoniazid with rifapentine (3HP/1HP) doses — out of scope here.
