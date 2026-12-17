# MED_VET_4a_B — vetter B (second, independent), round4a
2026-12-17. Backup: `round4a.before_vetB.json`. All 38 source URLs in the entries were re-opened (every domain checked against `cards/approved_sites.txt`; scot.nhs.uk, cdn.who.int and pmc.ncbi.nlm.nih.gov count as subdomains of approved domains). 2 of 6 WebSearches used. Two new pages opened from search results: NHS loratadine, and BPRCOG 2019 (PMC6891248), which quotes the WHO 2017 TXA recommendation. Two search results gave no dosing and were not used: an NCBI Bookshelf captcha page and the who.int TXA landing page. All quotes came through the fetch tool, which returns quotes or summaries from stored copies.

I checked every entry myself before reading vetter A's report.

**Status: 10 Verified / 17 Provisional** (no change from vetter A). `pregnancy_only` is still set on the 7 pregnancy entries. `avoid_in_pregnancy` was added to 4 entries (see fix 2). Calculator run: `MED_VET_4a_B_calc_run.txt`, run on a merged temp copy (112 + 27 entries). validate(): 0 errors. pytest homestead_tools: 25 passed. `drug_doses.json` was not touched. Calculator pulled at head: avoid_in_pregnancy warns and does not refuse.

## Errors fixed (worst first)
| # | Entry | Error | Fix |
|---|---|---|---|
| 1 | prednisolone, hydrocortisone ×2 | Australian Prescriber 2018 (opened, Tier 1) prints doses: "oral prednisolone 1 mg/kg (maximum 50 mg) or intravenous hydrocortisone 5 mg/kg (maximum 200 mg)" for anaphylaxis with persistent wheeze, after adrenaline. The page was cited for warnings only, so these doses were missing. Under the all-information rule they have to be shown | Added as an alternative for a different or related use, neither ranked. A disagreement note explains the gap: for a child, hydrocortisone is 5 mg/kg up to 200 mg here, against MSF's 4 mg/kg up to 100 mg |
| 2 | chlorphenamine ×2, loratadine ×2 | Pregnancy-avoid wording sat in the warnings, so the calculator's pregnancy_cautions could not pick it up | `avoid_in_pregnancy: true`. The exact wording is now a contraindication: SmPC 4.6 "not to be used in pregnancy unless" a physician considers it essential, plus third-trimester reactions in the newborn; MSF loratadine "avoid during the first trimester (uncertain risk of hypospadias)", with a note that the calculator cannot tell the trimester. Run checked: pregnant adult gets the dose + pregnancy_warning + 1 caution |
| 3 | aspirin_preeclampsia | The indication said "high or moderate risk". NICE actually says high risk OR **more than 1** moderate risk factor | Indication fixed. Added the NICE 1.1.2 and 1.1.3 risk lists in place of the writer note |
| 4 | tetanus_immune_globulin_wound | Newborns were refused, but Alberta prints "all ages: 250 units" and a rule for infants under 6 months | `newborn_ok: true`. The disagreement note records MSF's "child and adult" wording (see A vs B below) |
| 5 | TXA trauma child/adult | The table was labelled "SickKids/RCPCH". The opened page (PMC4095612 table) prints no such name, only Crit Care 2014;18(4):313, "Tranexamic acid dosing in pediatric trauma" | Relabelled. Added NHS GGC's own wording: bolus "At induction / presentation", infusion "until closure or reduction of risk of haemorrhage", no 3-hour rule, "limited evidence applicable to neonates" |
| 6 | tranexamic_acid_pph | WHO's own repeat rule was missing | Added the WHO 2017 recommendation, quoted in BPRCOG 2019: 1 g in 10 ml at 1 ml/min within 3 h; second 1 g "if bleeding continues after 30 min" or "restarts within 24 h". All three repeat rules are now shown (MSF, WHO 2017, WHO 2026 card) |
| 7 | magnesium_sulfate | MSF's low-urine rule was incomplete | Added the rule for when delivery cannot happen at once: stop for 1 hour, then resume (fetch paraphrase). Added the adverse effects |
| 8 | chlorphenamine ×2 | Printed safety lines were missing | SmPC 4.9 estimated lethal dose 25–50 mg/kg; lactose intolerance; avoid alcohol and other antihistamine products |
| 9 | vitamin K ×2 | Missing | MSF: 10 mg/ml 1 ml ampoules are "for use in adults only"; the note on maternal rifampicin |
| 10 | oxytocin ×2 | Missing | MSF grand-multipara caution (30 drops/min limit); WHO card 15-minute monitoring and escalation line; WHO alternative uterotonics noted |
| 11 | rabies vaccine/RIG | Missing | CDC antibody test after the immunocompromised series, and why gluteal doses fail. MSF exposure categories, healed-wound infiltration, mucosal rinse, anaphylaxis watch. RIG indication widened to include MSF's immunocompromised rule |
| 12 | iron+folic, TIG ×2, Ringer ×2, glucose newborn | Missing printed lines | Iron: MSF interactions (2 h apart), "other forms of anaemia" contraindication, side effects. TIG: WHO, MSF, CDC and Alberta tetanus-prone definitions; Alberta precautions; 3–4 week protection; Alberta "optimal therapeutic dose has not been established". Ringer: reassessment at 3 h (children) / 6 h (infants); "monitor continuously for fluid overload" (Appendix 14). Glucose: Merck "up to 12.5%"; glucagon note |

## Checked, matches (re-opened)
Every dose, frequency, maximum, band, route and duration matches the printed figure in these entries: oxytocin ×2, TXA ×3, vitamin K ×2, glucose ×3, MgSO4, aspirin, calcium, iron+folic, TIG ×2 (250 IU; MSF 500 IU at more than 24 h; WHO 500 units at more than 12 h, heavy contamination or over 90 kg — both trigger sets shown, neither ranked), rabies ×2 (including the CDC 40 IU/kg re-infiltration ceiling), chlorphenamine ×2, loratadine ×2, prednisolone, hydrocortisone ×2, Ringer ×2. No number was changed. All fixes above add lines or correct wording.

**TXA PPH under 15 (vetter A's worst fix):** confirmed. MSF prints "Adolescent under 15 years: 15 mg/kg (max. 1 g)". The WHO card and WHO 2017 print 1 g with no age. Both are shown as labelled alternatives. Calculator, pregnant 14 y 45 kg: MSF 675 mg and WHO 1 g both apply. Not pregnant: refused.

## Disagreements with vetter A, resolved against the pages
- **TIG newborns:** vetter A kept newborns refused, because MSF says "child and adult". I enabled newborns: Alberta prints "all ages", CDC prints no age, and MSF's line does not exclude newborns. Both readings are noted in the entry.
- **Australian Prescriber:** vetter A used it "for warnings only, not doses". The page prints doses, so under the 12-17 rule they now appear, labelled as a different use.
- **"SickKids table":** vetter A kept the label; the opened page does not print it. Relabelled.
- **Rabies MSF ID table (vetter A asked me to re-check):** my fetch reads "2 doses each on D0, D3 and D7, one in each arm". This agrees with 2-2-2.
- **WHO TXA guidance "not opened":** now opened, via BPRCOG 2019.

## Ready to merge
Yes: all 27 entries, with the statuses below. P = Provisional, V = Verified.
| Entry | Status | Why |
|---|---|---|
| oxytocin_pph_prevention | V | 10 IU IM in MSF + WHO |
| oxytocin_pph_treatment | P | Drip time differs; 60 IU max only in MSF |
| tranexamic_acid_pph | P | 1 g at 15 y+ in 3 sources; under-15 15 mg/kg only in MSF |
| tranexamic_acid_trauma_child | V | MSF + GGC + Crit Care table agree on the loading dose; GGC + table agree on 2 mg/kg/h |
| tranexamic_acid_trauma_adult | P | The 8-hour 1 g appears only in the table |
| vitamin_k ×2 | V | MSF + CPS |
| glucose ×3 | P | One publisher, or speed differs |
| magnesium_sulfate_eclampsia | V | MSF + NICE |
| aspirin_preeclampsia_prevention | V | MSF + NICE |
| calcium | P | BJOG restates WHO |
| iron+folic | P | WHO and MSF figures differ |
| TIG wound | P | Owner rule: both, neither ranked |
| TIG treatment | V | MSF + CDC (+ Alberta) |
| rabies vaccine, RIG | V | CDC + MSF |
| chlorphenamine adult | V | NHS + SmPC |
| chlorphenamine child | P | SmPC only |
| loratadine ×2 | P | Child mg doses only in MSF; NHS confirms adult 10 mg |
| prednisolone, hydrocortisone ×2 | P | Sources are for different uses and do not agree |
| Ringer ×2 | P | Both MSF; Plan C table has no explicit WHO attribution on the page |

## Still open
- Hydrocortisone "up to 3 or 4 times": per day or in total? The page is ambiguous; the entry assumes 3–4 doses a day.
- GAPs: adult 10% glucose dose; kidney-impairment doses for TXA and MgSO4; chlorphenamine for ages 1–5; steroids for asthma and croup; shock fluids; TXA for injured pregnant women (MSF says only "not indicated for bleeding during pregnancy"); glucagon dose.
- `avoid_in_pregnancy` warns in every trimester, but MSF loratadine says avoid in the first trimester only. The text says so.

## New tests that may now be needed
- Pregnant adult: chlorphenamine and loratadine return pregnancy_warning with the caution text.
- TIG wound, newborn 3 kg: returns the 250 IU text.
- Prednisolone 70 kg: the Australian Prescriber alternative is capped at 50 mg. Hydrocortisone 70 kg: alternative capped at 200 mg.

## Possible inaccuracies relied on
- Every quote came through the fetch tool's summary or quote. The MgSO4 rule "stop for 1 hour, then resume" and the NICE risk lists are paraphrases.
- I could not read the authors of BPRCOG 2019. It quotes WHO 2017; the WHO document itself was not opened (captcha page).
- Alberta is the only source for newborn TIG.
- Australian Prescriber's link between 1 mg/kg and the "2-day course" is a fetch summary.

No sites need approval. No controlled substances.
