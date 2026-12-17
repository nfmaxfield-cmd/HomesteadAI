# MED_VET_5b_B: vetter B (second, independent) for round5b
2026-12-17. Backup: `round5b.before_vetB.json`. Edit script: `/home/claude/scratch/vet5bB/edit.py` (scratch). Calculator run: `MED_VET_5b_B_calc_run.txt`.

**Status: 10 Verified / 15 Provisional / 0 Unverified.** The writer had 4 V; vetter A had 3 V.

**Fetching.** 30 pages were opened. All domains were checked against `cards/approved_sites.txt`; subdomains of approved domains count. 5 of 6 WebSearches were used. Every new URL was fetched exactly as the search returned it. All quotes came through the fetch tool, and several are summaries.

**Checks.**
- Merged temp copy (live 191 + 25): validate() 0 errors, no duplicate ids.
- `pytest -q homestead_tools`: 38 passed, both merged and live.
- `drug_doses.json` and the other staging files were not touched. `round5c.json` has someone else's uncommitted changes in the tree; they were left alone.

**Pregnancy flags.** `pregnancy_only` stays on the 3 PPH entries. `avoid_in_pregnancy` stays only on levonorgestrel:
- WHO: "should not be given to pregnant women".
- Plan B: "do not use if already pregnant (because it will not work)".

No other opened page says to avoid in pregnancy:
- Cetirizine SmPC: "caution".
- Diphenhydramine labels: "ask a health professional".

## Errors fixed (worst first)
1. **methylergometrine.**
   - The contraindication lines had no source on this entry.
   - Rewritten from MSF and the FDA Methergine label (fda.gov, NDA 006035):
     - hypertension (FDA: any hypertension; MSF: severe)
     - toxemia
     - hypersensitivity
     - sepsis (MSF: contraindication; FDA: caution)
     - liver/kidney caution
     - coronary artery disease
     - CYP3A4 inhibitors
   - Vetter A's `[unsupported]` line was replaced.
   - New disagreement shown: the FDA label allows IM "after delivery of the anterior shoulder"; MSF says "Do not administer during delivery or labour".
2. **honey.**
   - The drafter's contraindications (perforation, sepsis, honey allergy) are not on NCPC or CMAJ. A search of the NCPC page found no "sepsis", "allergy" or "contraindicat". They were removed.
   - Sourced NCPC conditions added:
     - child "able to swallow"
     - hearing-aid exception
     - commercial honey
     - "Do not worry about the exact dose or timing"
     - do not delay removal
3. **ergometrine.**
   - The contraindication wording is now the printed SmPC text:
     - 4.3: before delivery of the anterior shoulder
     - 4.4: in multiple births, not until the last child is delivered
   - The liver/kidney `[unverified]` mark is confirmed: severe impairment is a 4.3 contraindication on both emc listings.
   - The `[unsupported]` ergot-allergy line was replaced by SmPC hypersensitivity.
   - Added: uterine inertia, Raynaud's/occlusive vascular disease, coronary disease, "No data" in children.
4. **tetanus under-7.**
   - min_age 0.16 was chosen. It is now 0.115, from the printed 6 weeks:
     - Infanrix FDA label: "6 weeks through 6 years (prior to the seventh birthday)"
     - CDC Pink Book: "age 6 weeks through 6 years"
   - 6/52.18 = 0.115 is vetter arithmetic.
5. **glucagon ×3.**
   - Hypersensitivity is printed on BOTH labels, not Fresenius only.
   - Added: glucagonoma (when used for diagnosis), IV "ONLY under medical supervision", and Fresenius "new kit" for the repeat dose.
6. **carbetocin.**
   - The contraindications GAP is closed from the Pabal SmPC (emc). The SmPC lists:
     - pregnancy/labour before delivery, and induction
     - carbetocin/oxytocin allergy
     - hepatic or renal disease
     - serious CV disorders
     - epilepsy
   - Strength: 100 micrograms/1 ml. Single dose only ("No further doses"). Storage below 30 °C.
7. **levonorgestrel.**
   - MSF's enzyme-inducer list is restored to the full printed list: rifampicin, rifabutin, efavirenz, nevirapine, lopinavir, ritonavir, phenobarbital, phenytoin, carbamazepine, griseofulvin.
   - Plan B label lines added.
   - The `[unsupported]` "sex without consent" seek_help line was removed (no source).
8. **tetanus ×2.**
   - The `[unsupported]` storage line was replaced by sourced storage from Infanrix, Boostrix and WHO PQ: 2–8 °C, do not freeze, discard if frozen. WHO PQ: up to 37 °C for 7 days, as an excursion only.
   - Label contraindications added.
9. **salbutamol inhaler.** NHS lines added:
   - AIR/MART inhalers (a different inhaler): 1 puff every 1–3 min, up to 6
   - follow your action plan
   - sit up
   - MSF single-puff technique

## Priority items
- **Methylergometrine "max. 1 g".**
  - Re-read verbatim: "Adult: 0,2 mg every 2 to 4 hours if necessary (max. 1 g)".
  - The FDA Methergine label prints NO maximum number of injection doses. Its only "maximum" is for tablets: "for a maximum of 1 week".
  - The injection maximum stays a GAP.
  - The tablet dose was added as an alternative: 0.2 mg 3–4 times a day, at most 1 week. max_daily 0.8 mg is vetter arithmetic.
- **Ergometrine repeat interval and maximum.** None is printed on the WHO card or on either SmPC (GAP). The writer's "check for retained placenta… before another injection" was not in my fetch. It is kept and marked unconfirmed.
- **Tetanus 0.5 mL second source.**
  - Infanrix FDA label (DTaP).
  - Boostrix FDA label (Tdap). The WHO PQ Boostrix insert is the same manufacturer, so it is counted once.
  - Age range differs: Boostrix US 10+ vs WHO PQ 4+; CDC: Tdap or Td from 7. All shown.
- **Glucagon.**
  - Both labels' splits are kept and labelled: Mylan-source DailyMed 20 kg; Fresenius 25 kg / age 6.
  - New finding: Fresenius prints "More Than 25 kg" and "Less Than 25 kg", so exactly 25 kg is in neither band. The table puts 25.0 kg in the adult entry; this is a writer choice.
- **NHS salbutamol ×2.** Re-opened; all numbers match.

## Levonorgestrel age
The Plan B One-Step DailyMed label (setid 5b7f49c5…) prints **no age wording**; its only population wording is "for women". MSF and WHO also print no lower age. **The lower age of 10 stays CHOSEN and labelled.** The owner still needs to confirm it.

## Re-opened and matching
- MSF asthma: all salbutamol, prednisolone and dexamethasone figures. My fetch did not show "complete 5 days"; vetter A read it verbatim.
- BTS/SIGN children's page.
- NHS Highland croup (age "about 6 months to 6 years").
- MSF levonorgestrel and WHO PQ levonorgestrel.
- Cetirizine SmPC and NHS how-and-when.
- All 3 diphenhydramine labels.
- WHO PPH card.
- Both hameln SmPCs.
- MSF methylergometrine.
- NCPC and CMAJ.
- CDC clinical guidance, CDC vaccine recommendations, Pink Book ch.21 and MSF tetanus.
- Both glucagon labels.

**Not re-opened (fetch budget):** BMJ CE croup, NHS cetirizine who-can/cannot, WHO 2025 PPH news item, CDC hypoglycaemia page, NHS hypos page. These are supporting sources only; no dose rests on them alone, except BMJ CE's 0.6 mg/kg croup alternative, which vetter A re-opened.

## Disagreements with vetter A and how they were resolved
- **MSF inducer list.** Vetter A's re-read was shorter. My fetch returned the full printed list, so the union is now on the entry.
- **Honey.** Vetter A set it to Provisional because they could not re-open its sources. I re-opened both: Verified restored.
- **Vetter A's `[unsupported]` and `[unverified]` marks.** All resolved as described above.
- **Prednisolone taper.** Vetter A added "MSF 3 weeks" for tapering. It was not in my fetch summary and is not contradicted. Left as is.

## Status changes (from vetter A)
| Entry | Change | Reason |
|---|---|---|
| methylergometrine | P → V | MSF + FDA label agree: 0.2 mg IM every 2–4 h |
| carbetocin | P → V | WHO card + Pabal SmPC agree: 100 mcg, after birth |
| honey | P → V | NCPC + CMAJ |
| tetanus ×2 | P → V | 0.5 mL from MSF + FDA label; wound rule from CDC + MSF; ages printed |
| glucagon under20 and 25+ | P → V | **Vetter B judgment:** these are separately approved labels from different manufacturers whose texts differ. Coordinator may reverse this. |

glucagon 20–25 kg stays Provisional: the labels disagree.

## Ready to merge
**Yes, all 25**, with these caveats:
- Levonorgestrel's chosen age 10 is labelled and needs the owner's confirmation.
- Max/repeat GAPs on ergometrine, methylergometrine and croup steroids are labelled.

## Notes for other entries (not in this file)
- **tetanus_immune_globulin_wound (live).**
  - The Pink Book as fetched says "A single intramuscular dose of 500 units is generally recommended".
  - CDC clinical guidance: 250 IU.
  - MSF: 250 IU, or 500 IU for wounds more than 24 h old.
  - All three should be shown.
- **misoprostol_pph (live).** On the WHO card, the writer read "Misoprostol 400-600 µg PO" on the prevention line; my fetch placed it under initial treatment. Re-check before adding 400 to the live alternative.

## New tests that may now be needed
- Glucagon at exactly 25.0 kg → 25kg_adult entry. Document the Fresenius wording gap.
- Tetanus under-7: refused at 0.11 y, given at 0.115 y. The refusal message rounds 0.115 to "0.12 years"; make the display precision clearer.
- Levonorgestrel 10–15.9 y: the enzyme-inducer double dose is not offered (it is not covers_outside_main). Decide whether it should be.
- Methylergometrine tablet alternative shows only with pregnant=True.

## Possible inaccuracies relied on
- Many quotes are fetch-tool summaries: the FDA Methergine label, Boostrix, WHO PQ Boostrix, the Pink Book and both SmPCs.
- Stored copies were used: the WHO card, MSF asthma, the glucagon labels, Pabal and Infanrix.
- The Pabal SmPC says "Store below 30°C" as fetched. This was not checked against the heat-stable carbetocin product.
- The Pink Book TIG "500 units" may be the treatment dose rather than the wound dose.

No sites need approval. No opioids or controlled substances.
