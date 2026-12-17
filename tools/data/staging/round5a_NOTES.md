# round5a — staging notes (writer, 2026-12-17)

These are staging entries only and have not been merged. There are 52 entries. They need vetter A and vetter B before merge. I used 12 of the 12 WebSearches in my budget. Every page I fetched either came back from a search or was linked from a page that did (the MSF "injectable drugs", "external use" and "oral drugs" index pages). The fetch tool returns a model summary, not the raw page, so quotes are marked "[fetch-tool excerpt]". **Vetters: re-open every quote.** Several MSF pages were served from stored copies dated Oct 2026 (ciprofloxacin, cloxacillin injectable, permethrin 5%, nystatin, erythromycin, shigellosis).
**WHO Pocket Book neonatal table (pp. 69-72):** the fetch tool said the table text was GARBLED and read the cells "from the layout". Every WHO neonatal figure is shown only as an alternative and carries that flag. Vetters must check it against the printed table.
**Validation on a merged temp copy** (`/home/claude/scratch/m5a/data`, 112 + 52 = 164 entries): validate() gave 0 errors. pytest passed 25/25, both on the live data and with HOMESTEAD_TOOLDATA pointing at the merged copy. Calculator run: `round5a_calc_run.txt`, which covers the 7 profiles plus 2 extra newborn rows for newborn entries. I did not touch drug_doses.json. No controlled substances are included.
**Status: 16 Verified, 36 Provisional.**

## Entries
| Group | ids | Status | Sources |
|---|---|---|---|
| Ciprofloxacin, shigellosis | child 1 m–17 y (15 mg/kg ×2, max 500 mg, 3 d); adult | V / P | MSF EssDr + MSF CG (1 source), WHO PB |
| Ciprofloxacin, typhoid | child only (15 mg/kg ×2, 7–10 d) | P | WHO PB; MSF CG and CDC warn about resistance |
| Azithromycin, typhoid (added: MSF first line) | child, adult | P | MSF CG |
| Cholera (single doses) | doxycycline <12 / 12+; azithromycin <12 / 12+; ciprofloxacin <12 / 12+ (only if resistant) | all V | CDC 2010, Merck, MSF cholera guideline |
| Cholera, 3-day courses | erythromycin and tetracycline, child and adult | P | CDC 2010 only |
| Ampicillin IV/IM | newborn 0–7 d, 8–28 d; child; adult | P | MSF, WHO PB |
| Gentamicin IV/IM | newborn 0–7 d (2 kg+, alternatives under 2 kg), 8–28 d; child; adult | P, P, V, P | MSF, WHO PB |
| Cefotaxime IV/IM | newborn ×2, child+adult, newborn gonococcal eye (100 mg/kg IM once) | P | MSF, WHO PB |
| Cloxacillin IV | newborn ×2 (alternatives under 2 kg); child; adult | P, P, V, P | MSF, WHO PB |
| Cloxacillin oral, impetigo | over 10 y, adult | P | MSF |
| Mastitis | flucloxacillin (V), clindamycin (V), cefalexin (P), dicloxacillin (P), clarithromycin (P) | | HSE, NHS Forth Valley, AAFP 2008 |
| Nystatin, oral thrush | infant incl. newborn; 1 y+ (1 ml ×4 main) | V / V | MSF, emc SmPC, DailyMed, WHO PB |
| Tetracycline 1% eye ointment | newborn, once at birth | V | MSF, WHO PB |
| Permethrin | 5% scabies 2 m+ (V); 1% head lice (P) | | MSF, CDC |
| Benzyl benzoate, scabies | under 2, 2–12, 13+, pregnancy only | P | MSF |
| Ivermectin, scabies | 15 kg+, 0.2 mg/kg | V | MSF, CDC |
| Amoebic dysentery | metronidazole child (WHO 10 mg/kg main, MSF 15 alternative) / adult; tinidazole child / adult | P | WHO PB, MSF CG + EssDr |

## Conflicts recorded (all figures kept)
- Gentamicin, newborn 8–28 d: MSF gives 5 mg/kg and the WHO table gives 7.5 mg/kg. I made MSF main because it is stricter for the same use; WHO is shown. Under 2 kg in week 1: MSF gives 5 mg/kg every 36 h and WHO gives 3 mg/kg daily (low birth weight). Both are shown, not ranked.
- Cefotaxime and ampicillin, newborns: MSF and the WHO table give different frequencies, and in the 0–7 d band the two sources swap which is more frequent. MSF is main. Cefotaxime for child meningitis: WHO every 6 h, MSF every 8 h, so MSF is main.
- Ampicillin, child: MSF 50–100 mg/kg every 8 h and WHO 50 mg/kg every 6 h are shown NOT ranked, because neither is stricter on both per-dose and daily totals.
- Metronidazole, amoebic: WHO 10 mg/kg and MSF 15 mg/kg, both 3 times a day for 5 days. WHO is main because it is stricter.
- Nystatin: MSF and SmPC give 1 ml ×4, WHO 1–2 ml, DailyMed infants 2 ml and children/adults 4–6 ml. The 1 ml dose is main because it is stricter. The SmPC newborn prophylaxis dose of 1 ml once daily is a different use and is given in the text.
- Cefalexin for mastitis: AAFP 500 mg ×4 is main (stricter); NHS Forth Valley 1 g ×3 is shown.
- Flucloxacillin and clindamycin for mastitis: the lower dose that both sources include is main; the HSE upper dose is shown.
- Cholera, doxycycline in pregnancy: CDC 2010 omits it and MSF prefers azithromycin, while Merck gives it "including pregnant patients". All three are shown, and avoid_in_pregnancy is set (the calculator warns).
- Ciprofloxacin in pregnancy: MSF EssDr says reserve it; MSF CG says avoid but use if ceftriaxone is unavailable; Merck gives it for cholera. All three are shown.
- Typhoid: whether ciprofloxacin should be used at all is disputed. WHO 2013 gives it first line; MSF 2024 says resistance is endemic in Asia; CDC says no fluoroquinolones as empiric treatment.
- Ivermectin: MSF says take on an empty stomach, CDC says with food; MSF repeats at 1 week, CDC at 7–14 days.

## Gaps (not entered)
- **Cefazolin and cefoxitin:** there is no MSF Essential Drugs page (not on the injectable index), and I had no search budget left for WHO, NICE or DailyMed.
- **Erythromycin for mastitis:** none of the opened sources gives it. MSF's erythromycin page lists neither skin infection nor mastitis. NHS Forth Valley uses clarithromycin instead, so I entered that.
- **Flucloxacillin, oral, for children's skin infections; dicloxacillin, US label:** not opened.
- **Ciprofloxacin for typhoid in adults:** no source gives a dose. The calculator refuses adults with "get help"; azithromycin_typhoid_adult covers them.
- **Ciprofloxacin for cholera, CDC:** not in the CDC 2010 document. The current CDC cholera page was not found (the unt.edu archive copies were empty).
- **Second-line shigellosis (MSF azithromycin 12 → 6 mg/kg; cefixime 8 mg/kg) and cefixime for typhoid:** read in the text but not entered.
- **Tetracycline eye ointment for conjunctivitis or trachoma** (twice daily, 7 days or 6 weeks, MSF): not entered.
- **WHO Pocket Book Annex 2 (cholera ciprofloxacin and erythromycin doses):** not reached within the fetched text.
- **Crusted scabies multi-dose ivermectin schedules (CDC):** text only.
- **Lice other than head lice:** the MSF page covers head lice only.

## Owner questions
Substantive: none. Every conflict is shown under the 12-17 rule.
Other (policy that sources cannot settle):
- Mastitis entries start at 12 years so that a breastfeeding teenager is not refused. Is that acceptable?
- Newborns and cholera: CDC covers "under 12 months" with no lower limit, but no source names newborns, so newborns are refused. Should that stay?

## Sites needing approval
None. All domains used were already approved: msf.org, who.int (NCBI), ncbi.nlm.nih.gov, cdc.gov (stacks), merckmanuals.com, hse.ie, nhs.uk (rightdecisions.scot.nhs.uk counted as a subdomain; vetters should confirm), aafp.org, dailymed.nlm.nih.gov, medicines.org.uk, unt.edu. Search results also listed gpnotebook.com, gtfcc.org and bhs.org.au. They were not opened and are not logged as needed.

## New tests that may now be needed
- Newborn band edges: 0.0218/0.0219 (7/8 days) and 0.0829/0.083 (newborn/child). Under 2 kg alternatives at 1.99/2.0 kg.
- **Calculator gap:** at 3 days and 1.5 kg, calling a *_8to28d entry returns "No vetted dose covers this person". The sibling 0–7 d entry covers the baby only through an alternative (main min_weight 2 kg), and the sibling pointer ignores alternatives. The pointer should also look at alternatives with covers_outside_main.
- Calling the medicine without an indication should return a choose list (gentamicin, cefotaxime, ciprofloxacin, azithromycin now have several uses).
- Benzyl benzoate with pregnant=True should pick the pregnancy entry (entry order dependent). Test it at 15 y pregnant.
- Fixed-dose topical entries: the calculator text should not show "mg a day" (permethrin, benzyl benzoate, nystatin units).
- gentamicin every 36 h: doses_per_day 0.667 shows "0.67 doses a day". Check that the wording is understandable.

## Possible inaccuracies relied on
- All quotes are fetch-tool summaries. WHO neonatal table cells were read from garbled text. Several MSF pages show no update date.
- Chosen or derived numbers (a source would settle these; a design of experiment would not help): newborn band edges 0.0218/0.0219/0.0829; max_age 17.99 / min_age 18 as the child/adult split where MSF says only "child/adult"; cholera split at 12 years (from Merck, applied to CDC and MSF); mastitis min_age 12; benzyl benzoate edges 1.99/12.99/13 and pregnancy min_age 12; permethrin 0.167 (2 months); nystatin infant/child split at 1 year; ivermectin 0.2 mg/kg (unit conversion of 200 µg/kg).
- WHO "low birth weight" was mapped to under 2 kg to match MSF. WHO usually defines it as under 2.5 kg, but I did not read that on the page.
- No maximum dose for ciprofloxacin_typhoid or metronidazole_amoebic in children: none of the opened sources gives one for those uses.
- Writer knowledge not read on any page: the tinidazole alcohol warning (marked in the entry); flucloxacillin and clindamycin brand names; the "Tetracycline" / "Ascabiol" / "Lyclear" / "Nix" alternative names.
- The CDC cholera source is the Haiti outbreak brochure from 2010 and may be out of date. Merck (June 2024) agrees on doxycycline and azithromycin.
- The emc nystatin SmPC is for a product marked discontinued (SmPC dated July 2023).
