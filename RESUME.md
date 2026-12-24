# Resume log

## 2026-12-17 rebuild start
- Lost on workspace replacement (only copy was in the cloud): 575 cards (46 V / 515 P / 11 U), drug_doses.json (90 entries, round 3 merged 19 Nov), calc_safety.py (age bands, _over_max, sibling pointer, max_weight_kg, covers_outside_main alternatives, whole-word indication fallback), calc.py (incl. ammo_stockpile), server.py, coverage_check.py, 6 test files, DOWNLOAD_KIT.md + download_list.csv (527 rows) + resolve_links.py, Homestead_Knowledge_Master_List.xlsx (791 rows), approved_sites.txt (615).
- Survived (copied here): docs/build_instructions.md, docs/EXCLUDED_TOPICS.md, planning/GAP_AUDIT.md, planning/gap_rows.psv, planning/regions.psv, planning/add_year.psv, planning/add_expert.psv, planning/add_r5.psv, recovered/ (anchor check, independent review of master list, saturation test round 5, one approval list).
- cards/approved_sites.txt restored: 221 domains (66 owner-approved 19 Nov + the surviving approval list).
- Plan (owner agreed by creating this repo): 1) back up here after every step; 2) rebuild dose calculator + tests; 3) rebuild master list; 4) P1 cards (268), then P2/P3.
- 11:25 12-17: batch R1 writers G1-G7 (H001-H049, H037 merged into H024) + master list rebuild (planning/master_list.psv, H050+) running; med drafts rebuild_A1/A2 running. Next owner turn: first vets R1, med vets A1/A2.
- 11:35 12-17: owner: AI will NOT run on nixpc (the linked PC); nothing from the library was ever downloaded. Master list rebuilt (787+1 rows; H788 bullet casting restored). R1 writers done (48 cards). Running: R2 writers W1-W7 (H050-H098), R1 first vets V1-V7, med A1 vetA, med A2 vetA. Fixed calc frequency parsing ('twice daily'). Owner questions pending: master-list Qs (overlapping pairs, top-40 print set), amox ear same-use?, pneumonia 40 vs 50-80, ibuprofen both-and-notate?
- Med table needs (from R2 W3): honey for button batteries, antihistamine (cetirizine/diphenhydramine), rabies vaccine + RIG, doxycycline Lyme, plus round-3-era list (oxytocin, TXA, vit K newborn, glucose, TIG, Lyme, first-line antibiotics, vitamins C/D/niacin/thiamine/iodine, pelvic infection, ceftriaxone, clotrimazole, methanol antidote, dextrose for lambs is vet - skip). Automation plan done (docs/SOFTWARE_AUTOMATION_PLAN.md, H789-H806, downloads/software_downloads.csv); bullet casting renumbered H807.
- 11:50 12-17: R2 (49) and R3 (49) written. Med A1+A1b passed vet A and vet B (ready to merge after owner Qs); A2 vet B running. Calc fixes: small-dose rounding, KI 18-y band (chosen, cautious). Owner approved 19 more (301 domains). Running: R1 second vets S1-S3, R2 first vets Y1-Y7, A2 vet B, R4 writers Z1-Z4 (H148-H175). Next: R3 first vets, R2 second vets, R4 vets, refill round (USDA calories, NCHFP canning guide, Hesperian), med round for missing entries.
- 11:55 12-17 OWNER 'yes to all': split overlapping pairs (H004/H035, H010/H033, H017/H034); amoxicillin ear = MSF main; pneumonia lowest (40-45) main; ibuprofen lower main; charcoal MSF 25 g main. A1+A1b MERGED (25 entries). Note: hourly web-fetch limit hit by a writer — throttle parallel agents.
- 12:00 FETCH LIMIT: hourly web-fetch cap hit by Z1 and S3; S3 second vet incomplete (H038 H039 H040 H044 H046 H047 H007 sources not reopened) — redo S3 next hour. Launching R5 writers in a smaller wave.
- 12:00 Y7 partial (fetch limit): H093 H096 Provisional; H092 H094 H095 H097 H098 need source re-open (redo). Owner A2 decisions resent to correct agent (first went to Y7 by mistake).
- Med round 4 needs (cumulative): oxytocin, TXA, vit K newborn, glucose/dextrose, TIG, rabies vaccine+RIG, antihistamine, honey (button battery), prednisolone, hydrocortisone, nebulised epinephrine, Ringer lactate/IV fluids, ceftriaxone, clotrimazole, nitrofurantoin/fosfomycin, doxy Lyme, pelvic infection, brucellosis/Q fever regimens, vitamins C/D/B1/niacin/iodine, methanol antidote, amitriptyline, carbamazepine, calcium, magnesium sulfate (eclampsia), insulin storage (not dose).
- Med needs add: nystatin, dicloxacillin/flucloxacillin (mastitis), cephalexin for mastitis, erythromycin (mastitis), tetracycline eye ointment (newborn), misoprostol PREVENTION of PPH, ergometrine.

## 2026-12-17 afternoon (lead)
- R6 writers all done: H211-H252 (42 cards), all pushed. Library: 293 cards.
- Med round 4a (27 entries) and 4b (59 entries) drafted in tools/data/staging/, NOT merged; need 2 independent vets each.
- Calculator: new `pregnancy_only` field + `pregnant=` argument; pregnancy-only entries refuse unless pregnant=True (closes 4a issue: oxytocin/TXA-PPH/MgSO4/aspirin/calcium/iron-folic gave doses to 1- and 5-year-olds). misoprostol_pph marked in live table; the 7 round4a entries marked in staging. Test added; 24 pass.
- 4a gaps: cetirizine, diphenhydramine, asthma/croup steroids, adult 10% glucose IV, non-dehydration shock boluses. Suggested `dose_unit` field (IU, ml/kg) - not built.
- Owner questions added: doxy Lyme min age; amox Lyme CDC vs NICE; metronidazole PID 500 vs 400 mg; tetanus IG 250 vs 500 IU (shown both); burial distance H241.
- To-do: rebuild homestead-tools MCP server (lost) before laptop build.
- Site requests for next box: arrl.org fcc.gov cobra.com ohio.gov wyoextension.org wisconsin.gov maine.gov michigan.gov nols.edu tewhatuora.govt.nz health.vic.gov.au ambulance.qld.gov.au funerals.org cpw.state.co.us nrel.gov
- 12:57 12-17 OWNER 'go'. Wave A launched (11 agents): med vet A on round4a / round4b1 / round4b2 (4b split into 4b1 = first 25, 4b2 = 34); S3+Y7 redo; R6 first vets V1 (H211-H224) V2 (H225-H238) V3 (H239-H252); R7 writers W1 (H253-H257) W2 (H258-H262) W3 (H263-H268) W4 (H269-H272, H797, H799, H804). CARD_BRIEF now has a HARD RULE on approved sites. Wave B ~13:45: med vet B x3, second vets of high-risk R2-R5 cards, update round. Search budget this owner message ~200 (wave A ~100).
- 13:15 Calculator: new `avoid_in_pregnancy` field — refuses when pregnant=True (closes 4b1 vet A finding: pregnant adults got doxycycline). Vet B to set it only where a source contraindicates in pregnancy. 25 tests pass. Wave B part started 13:05: R2 second vets T (H060-H068) and M (H086-H091,H093,H096); update U1 (USDA calories, H042 Microsoft) and U2 (overlap splits + H010 WEDC). 4b1 vet A done (14 fixes).
- 13:25 Done: 4b1 vet A (14 fixes), 4b2 vet A (30 fixes), R6 V1 (H211-H224), R7 W1 (H253-H257), W2 (H258-H262), W4 (H269-H272, H797, H799, H804). Launched: vet B 4b1 + 4b2, R2 second vets W (H050-H059), P (H069-H077), G (H078-H085).
- Interim rule given to vet B (owner to confirm): two books from the same publisher (e.g. 2 MSF guides) count as ONE source toward Verified.
- Owner Qs added: tornado-in-vehicle FEMA vs CDC (H215); same-publisher rule; benzodiazepine taper % on H261 (A keep labelled / B remove).
- Med needs add: salbutamol inhaler (NHS), levonorgestrel, cefoxitin, refeeding (thiamine, B co-strong, K, PO4, Mg), ReSoMal.
- Site requests add: redcross.org psnet.ahrq.gov dcp-3.org lifesavingsociety.com redcross.ca dnr.state.mn.us gf.nd.gov parachute.ca toronto.ca foodsafety.gov esasafe.com bchydro.com
- 13:50 MERGED round4b1 (25) + round4b2 (34) after 2 independent vets each: live table 112 entries; backups drug_doses.before_4b1merge.json / before_4b2merge.json. 25 tests pass. Calculator: avoid_in_pregnancy now WARNS (pregnancy_warning + pregnancy_cautions) and still shows the dose, per owner all-information rule (sources say e.g. "avoid 2nd/3rd trimester", "avoid except if clearly needed", carbamazepine must not stop suddenly); pregnancy_only still refuses unless pregnant=True. U2 splits done (H004/H035, H010/H033 [H010 rewritten from WEDC TB34 on ircwash.org], H017/H034). R6 first vets done; redo S3/Y7 done. Remote URL now HomesteadAI.git.
- 14:05 MERGED round4a (27) after 2 vets: live table 139 entries. R7 first vet A done. Med round 5a/5b/5c drafts + canning update launched 14:00.
- 14:20 Med needs for round 6 (not in 5a/5b/5c): hydralazine, calcium gluconate, chlorhexidine cord care, septic-abortion antibiotics, ORS IMCI age-band amounts (Plan A), glucagon/levothyroxine in 5b/5c. Approvals to add: statpearls.com aaaai.org. Medicine-link pass needed after checks (many cards say 'pending round 4' — now live).
- 14:45 ALL second vets done: R2-R5 high-risk (122 cards), R6 high-risk (13), R7 high-risk (18), R1 S3 redo. Canning: H073 updated + new H073b (fruit/tomato/jam/pickle tables). Owner approved 61 domains 13:23 (406 total). Running: med round 5a/5b/5c drafts, medicine-link pass (R1-R6, writes tools/data/MEDICINE_NEEDS.md).
- Round 6 needs add: MSF severe-malnutrition child doses for paracetamol and albendazole are LOWER than table entries -> add malnutrition variants; refeeding thiamine/B/K/PO4/Mg, ReSoMal, malnutrition amoxicillin course; phenobarbital, valproate, levetiracetam; miconazole, griseofulvin, itraconazole, mupirocin; naloxone; dental lidocaine/antibiotics; hydralazine, calcium gluconate, chlorhexidine cord; TB regimen; permethrin, ivermectin; Td vaccine; vitamin A routine 6-59 m.
- Owner Qs open: animal doses on cards (A label 'veterinary, not in dose table' / B separate table); diazepam for tetanus spasms (A widen exception / B no); creams on cards (A/B); same-publisher counts as one?; location.
- Site requests next box: statpearls.com aaaai.org tn.gov datcp.wi.gov gov.scot dli.mn.gov anu.edu.au in.gov dpi.nsw.gov.au
- 13:40 FETCH LIMIT hit (hourly, shared) at ~13:35: R8 G1 (only H274 drafted), G3 (all skeletons) stopped; round 6a/6b drafters stopped by lead before fetching. Relaunch R8 rewrites + round 6 after reset (~14:40). Lesson: after a wave of ~20 vets reopening every source, launch at most ~6 new fetch-heavy agents in the same hour. Link pass done (189 TOOL lines live-linked; MEDICINE_NEEDS.md: 80 human needs, 63 undrafted).
- MCP server rebuilt (no web): tools/homestead_tools/server.py (stdlib JSON-RPC stdio; optional --sdk via mcp 2.x), cards.py, build_index.py, test_server.py (+ fixture cards test_data/cards), docs/MCP_SERVER.md. 38 tests pass. Still lost and not rebuilt: calc.py (incl. ammo_stockpile), coverage_check.py.
- 14:00 MCP server rebuilt (tools/homestead_tools/server.py, 4 tools, stdlib default, 38 tests pass; docs/MCP_SERVER.md). Lint+coverage tools built (tools/lint_cards.py, coverage_check.py): 135 long records split, P1 271/271 carded, P2 52/389, P3 0/146; 492 long WARN/STOP etc. need hand splits; H106 [7], H215 [6] missing SRC; 8 TOOL records with no id (H254-H256, H272); H089 IV volumes outside TOOL. Owner approved 22 more domains 13:44 (428). H073b added to master list. H081 no-meter rule added.
- 15:55 MERGED round5a (52) after vet A2 + vet B: live table 191 entries. Waiting: vet B 5b, 5c; R8 rewrites G2+G4, G6.
- 16:05 MERGED round5c (29 of 31) after vet A + vet B: live 220. HELD furosemide_oedema_adult/_child (UK SmPC figures added by vet B only - need a second check). Lead set avoid_in_pregnancy (warns) on metformin and furosemide per printed wording.
- 16:10 MERGED round5b (25) after 2 vets: live 245. Owner Q: levonorgestrel lowest age (10 chosen; Plan B label prints none).
- 19:10 MERGED round6a2 (43) + round6b (36) after 2 vets each: live 326. HELD doxycycline_leptospirosis(+_adult) (new by vet B; needs a second vetter). Waiting: vet B 6a1; R8 second vet water/fire/mushroom. R8 second vet medical/disaster done (H278, H281-H283 not fully re-checked).
- 19:15 MERGED round6a1 (44): live 370. All round 6 merged except doxycycline_leptospirosis(+adult).
- 21:50 12-17 END-OF-DAY STATE: cards 366 written (P1 271/271 + H073b; P2 R8 49 + R9 42 of 49 - H329-H335 NOT written: writer stopped by server restart while blocked on a permission prompt). All P1 + R8 + R9(42) first-vetted; all high-risk through R8 second-vetted; R9 second vets of 15 high-risk cards running (no-search). Dose table 372 live (rounds 4a/4b/5a/5b/5c/6a/6b all merged after 2 vets each). MCP server rebuilt (tools/homestead_tools/server.py). Lint/coverage tools built. Approved sites 428.
- WebSearch budget for owner message 13:47 SPENT. On Nick's next message: write H329-H335; batch R10 (next 49 P2); medicine round 7 from tools/data/MEDICINE_NEEDS.md (TB regimen, open-fracture antibiotics, fluconazole, hep A, salbutamol done?, nifedipine, vitamin K1, B12, riboflavin, etc.); second vets of remaining R9; send approval box (18 sites).
- Owner decisions pending: document libraries (A allow SuSanA/SSWM/NCBI Bookshelf/Gutenberg credited to publisher | B originals only); levonorgestrel min age 10 (A keep | B other); animal doses on cards (A labelled | B separate table); diazepam for tetanus (A widen exception | B no); creams on cards (A allow | B calculator only); same-publisher = one source?; homestead location; P2 order.
- 08:20 12-23 (EST) STATE: R9 49/49 written + first-vetted; R10 49/49 written + first-vetted, high-risk second-vetted (vetting2_a/b); R11 49/49 written (H420-H468) + first-vetted (vetting_a-e). Dose table 397 live (round 7 merged 07:3x after 2 vets). Round 8a (20 entries) staged + vet A done; vet B running; live patch staged (TB child pointers, ceftriaxone gonorrhoea include-all). Calculator: weekly/monthly frequencies return None (no daily total). Lint: new error tool_dose_pregnancy_flag (pregnancy_only id called without pregnant=True); fixed H453, H454, H468. Approved sites 479. Batch R12 input built (H469-H517; 190 P2 left before it). Gap rounds running: update_gaps_1223b.psv (R9/R10 leftovers), batchR11/gaps_1223.psv. Lesson 12-23: after a server restart, RESUME a stopped agent by SendMessage — G3 H434-H440 was written twice because a replacement was launched while the original resumed.
- Next: if 8a vet B fit -> back up, merge round8a + apply round8a_live_patch.json, tests, push. Second vets of R11 medical H448-H468 (3 groups). R12 writers (7 groups; women's health, library upkeep, governance, mental health, orchards, bees, death care). Round 8b meds from MEDICINE_NEEDS (R11 writer needs).
- Owner Qs added 12-23: household roles/schedule writer choices (H434/H435); search triggers 1 h/3 h and kit checks (H442/H445); skills/site scales (H431-H433); 8a ages (STI 18+, azithro child 45 kg, TB no newborns); vasectomy/tubal no surgical steps (H466).
- 10:55 12-23 STATE: R12 49/49 written (H469-H517) + first-vetted (vetting_a-g); R12 second vets done for H469 H472 H474 H480 H491 H493 (vetting2_a) and H470 H471 H497 H501 H505 H506 H510 (vetting2_b). Dose table 432 live: round 8a (20 + 12-patch live patch) and round 8b (15) merged after 2 vets each; HELD 5 misoprostol/mifepristone miscarriage entries (staging/round8b_held.json, confirm_condition + live-pregnancy warning) pending owner decision. Calculator: confirm_condition gate (allergy-only open-fracture entries, miscarriage entries); weekly frequencies no daily total. Lint: tool_dose_pregnancy_flag rule. Approved sites 492. Batch R13 input built (H518-H566; 141 P2 left before it). H528 (anaesthesia/sedation: ketamine/ether) = EXCLUDED_TOPICS -> recognition/referral only.
- Owner Qs added: miscarriage-care medicines in table (5 held); ceftriaxone gonorrhoea split; writer-chosen numbers on H486/H487/H498/H500/H503; boatus.org approval.
- 13:00 12-23 STATE: R13 49/49 written (H518-H566) + first-vetted (vetting_a-g); R13 second vets done: medical a (H528-H531, H533-H536 minus H532) and children b (H544 H547 H549 H552 H553 H554). Round 9 (18 entries + iron live patch) staged, vets pending. cards_index.json rebuilt (569 cards; 494 Provisional, 73 Unverified, 2 Verified) - it is gitignored, rebuilt by build_index.py. Approved sites 514. Batch R14 input built.
- Owner Qs added 13:00: vaccine used after a temperature excursion when no one can be reached (A never / B last resort for rabies-tetanus labelled family policy / C other); vaccine schedule ages on cards (lead call: allowed, labelled).
- Dose-table gaps found by vetters: iron_anaemia_adult lacks antacid spacing (round9_live_patch.json); ciprofloxacin_cholera(_adult) lacks antacid/iron/zinc spacing.
- 15:00 12-23 STATE: R13 fully done (all 49 written + first-vetted; all high-risk second-vetted: vetting2_a-d). R14 49/49 written (H567-H615); first-vetted a-d (H574-H601); 2nd vet a (H577 H578) done. Running: first vets e (H602-H608), f (H609-H615), g (H567-H573); second vets b (H585 H581 H586 H583 H584 H575), c (H590 H589 H588 H594 H595 H599), d (H600 H596 H601 H597 H598 H591). Dose table 450 live (round 9 merged). Approved sites 514.
- Next after R14 vets: medicine round 10 (erythromycin newborn eye/pneumonia split, doxycycline epididymitis pregnancy flag, child metronidazole/omeprazole H. pylori, levofloxacin renal, TB 25-29.9 kg, laxatives <7, cream rule); R15 (last 43 P2 rows), then P3 (146). Unsourced cards to redo: H567, H605, H608, H610. Still-unsourced STOPs: hemlock on H568-H573 (vet g on it).
- Site requests box: csuveterinaryhealth.org mdc.mo.gov marines.mil mhcc.pressbooks.pub trojanbattery.com rollsbattery.com ttb.gov umt.edu tpub.com (lead advises skipping the last two: copies of military manuals).
- Owner Qs added: livestock vaccine after freezing/overheating (extend last-resort rule?); wear-out register planning horizon (2 or 10 years); animal doses on cards (now on H577, H581, H585).
- 16:35 12-23 STATE: R14 49/49 written + first-vetted + all high-risk second-vetted (vetting2_a-g). Dose table 465 live: round 10 (17 entries + 6-change live patch, 2 merged chlamydia entries retired) merged after 2 vets; calculator refusal now names nearest matched entry (new test; 50 pass). R15 (H616-H642, H807, H789-H806; input cards/batchR15_input.psv): 28 written (H616-H622, H630-H642, H807, H789-H795). Running: writers H623-H629 (12V, batteries, lifting, firearms care, ammo storage), H796-H806 (automation); first vets a (H616-H622), d (H637-H642, H807). Approved sites 531.
- Next: first vets b (H630-H636), c (H789-H795), e/f (H623-H629, H796-H806); second vets of R15 high-risk (H617 H618 H621 H630 H631 H640 H641 H807 + flagged); med round 11 (WHO Table 5.7 35 kg+ rows, MSF/PIH App. 13 22-29 kg, levofloxacin 2nd kidney source/750 mg; calculator: show days for infants, long H. pylori confirm list); then P3 (146 rows).
- Owner Qs added: homestead location now blocks law cards H630/H631; H640 drive-if-no-911 (lead: labelled inference); approvals box: nyu.edu sparkfun.com adafruit.com pypa.io hse.gov.uk ncsl.org (+ globalsecurity.org, lead: skip).
- 17:40 12-23 STATE: R15 43/43 written + all first-vetted (vetting_a-f); R15 second vet a (H640 H641 H617 H618) done. Running: second vets b (H628 H629 H627 H807), c (H630 H631 H621 H795), d (H802 H800 H801 H796 H798); gap fill H599 (Trojan) + H626 (NIOSH tables). Batch R16 input built (first 49 P3 rows H643-H691; cards/batchR16_input.psv); 97 P3 left after it. Key finding: Home Assistant cannot start a restore offline (quote on H802) -> recover by SD image; owner to test.
- Next: R16 writers (7 groups); then second vets of R15 remaining flagged (H626, H791, H805); med round 11; R17/R18 (rest of P3).
- R16 cautions for writers: H666 archery for hunting (lawful hunting only), H681 fuel siphoning (salvage from own/abandoned with permission; CO/fire/ingestion STOPs), H689 defending the site (design only, no traps, no tactics), H672 brewing (legal notes), H663 reindeer (regional).
- Med round 11 add: acetazolamide (altitude illness prevention/treatment, CDC Yellow Book/WMS), dexamethasone for HACE (different use from croup/asthma), nifedipine for HAPE (different use) — from H643.
- 18:45 12-23 STATE: R15 fully done (all high-risk second-vetted: vetting2_a-d; gap fill H599/H626). R16 written so far: H643-H649, H664-H670. Running: R16 writers H650-H656 (resumed after restart), H657-H663 (permission prompt), H671-H677, H678-H684, H685-H691; first vets a (H643-H649), d (H664-H670).
- Med round 11 add: CDC Yellow Book altitude headache ibuprofen amount exceeds the table adult single-dose max — review ibuprofen_oral_adult alternatives (both kept, different source/use) — from H643 first vet.
- 19:50 12-23: R16 49/49 written; first vets a, d(resumed, permission), e, f, g done or running; second vet a done. Writer G2 disclosed a fetch to an unapproved mirror (kolibri.teacherinabox.org.au) that failed and gave nothing; reminder added to vet prompts. Batch R17 input built (next 49 P3).
- 20:55 12-23 STATE: R16 49/49 written; first vets a,c,d,e,f,g done (b H650-H656 resumed after restarts); second vets a-f done except d (H664 H666 H669 H668 H670, permission prompt). R17: H699-H705 written; H692-H698 resumed after restart; running writers H706-H712, H713-H719 (H713 hard limits), H720-H726; first vet b (H699-H705). Owner Q added: settlement rules copy rights (fair hearing, notice, no cruel punishment)? (H699). H703 needs a sourced wax flash point. To-do for owner: save US Constitution and Canadian Charter texts offline by hand.

## State 2026-12-23 ~22:15 (lead)
- R17 all 49 written (H692-H740). First vets done: b, c (H706-H712), d (H713-H719), e. Running: a (H692-H698), f (H727-H733), g (H734-H740). Second vet A running: H709 H707 H713 H715 H718. Still to second-vet: H700 H703 H704 H710 H722 H723 + H729 H730 H733 + H693-H696 + casting (H739) + any flagged.
- R16 second vets d (waiting on owner permission prompt, MN DNR page) and g still running.
- R18 input built: cards/batchR18_input.psv (H741-H788, 48 rows). Writers not launched yet (pacing).
  Care rows: H778 reloading = process/safety only, NO load data; H753 industrial chemicals = obey EXCLUDED_TOPICS (no chlorine gas, sulfuric acid making, electrolysis cells); H781 requests to die = palliative care, communication and law only, no methods; H741/H743 metal only, no weapons.
- Med round 11 candidate added: an antimalarial (none in table; from H695).
- New owner ASK: may the offline AI keep the OpenStax Calculus PDF as a reading document (licence bars LLM training without permission)? (H728)
- dea.gov added to needs_approval (H718).

## State 2026-12-23 ~22:00 (lead)
- R16 second vets all closed: d (f79ec72; only H664 re-checked, H669 lowered to Unverified), g (b9b8d6f; H656 H651 not re-opened).
- R16 re-pass needed (fetches lost to restarts/budget): H666 (MN DNR treestand), H668 (ice/40F), H669 (Tier 1/2 milling + OSHA lockout), H670 (soy boil/tofu), H656 (UC Davis/LSU rice, FDA arsenic), H651 (2nd outlet source). Leads listed in vetting2_d.psv / vetting2_g.psv.
- R17 second vet B done (05577a3: H729 H730 H733). Running: second vet A (H709 H707 H713 H715 H718), C (H739 H738 H737); first vet a (H692-H698, waiting on permission).

## State 2026-12-23 ~22:10 (lead, check-in)
- R17 second vets done: B (05577a3: H729 H730 H733), C (400c349: H737 H738 H739). Running: A (H709 H707 H713 H715 H718), D (H700 H703 H704 H710 H722 H723). First vet a (H692-H698) waiting on owner permission prompt.
- R18 writers launched: G1 H741-H747, G2 H748-H754 (cards/batchR18/). Remaining R18 groups: H755-H761, H762-H768, H769-H775, H776-H782, H783-H788.
- Still to second-vet after first vet a: H693 H694 H695 H696 (likely).
- Carry add-lye-to-water (Illinois DRS, Arizona RLSS pages, now on H722 [3][4]) to H601 in the next re-pass.

## State 2026-12-23 ~22:40 (lead, check-in)
- R17 second vet D done (1b40c4a). R18 first vet a done (858e234: H741-H747 all Provisional, all need 2nd vet).
- Running: R17 second vet A (resumed after restart), R17 first vet a H692-H698 (waiting on owner permission), R18 writer G2 H748-H754 (resumed), R18 second vets E (H741-H743) and F (H744-H747), R18 writer G3 H755-H761.
- Next: R16 re-pass; R18 writers H762-H768, H769-H775, H776-H782, H783-H788; first vets of G2/G3; second vet of H693-H696 after first vet a.

## State 2026-12-23 ~23:10 (lead, check-in)
- R17 fully vetted (second vets A 8984833, D 1b40c4a, G 2c4aa91). R18 done so far: H741-H747 (2nd vets E 86b7e5e, F 58aa058), H755-H761 (1st c 1e9e1a6, 2nd h 091e14a for H755-H759).
- Running: R18 first vet b H748-H754 (waiting on owner permission), writer G4 H762-H768 (resumed), writer G5 H769-H775, re-pass (H715 NIOSH, H601 lye carry, H669 H666 H668 H656 H670 H651).
- Next: second vet of H748 H749 H753 (+H750) after first vet b; R18 writers H776-H782 (care: H776 unarmed self-defense, H778 reloading process/safety NO load data, H781 requests to die = palliative/communication/law, no methods) and H783-H788; first vets of G4/G5.
- Medicine round 11 candidates also: antimalarial (H695).

## State 2026-12-23 ~23:45 (lead, check-in)
- R18 all 48 written (H741-H788). First vets done for all groups except b (H748-H754: stuck on owner permission prompt, resumed twice). Second vets done: E, F, h, i (H762 H764 H768). Running: j (H771 H774 H775), k (H785 H786 H787), l (H781 H778 H776 H779), re-pass 2 (H697 H780 H776 H670 H651 H784).
- Next: second vet of H748 H749 H753 (+H750) once first vet b finishes; medicine round 11 (antimalarial, altitude meds, list in earlier entries); Tier 1/2 milling source (H669), rice source (H656), lens grinding (H771).
- New owner ASKs: faith preference (H783, H785); holidays kept (H784). EXCLUDED_TOPICS reloading row now points to H778.

## State 2026-12-24 ~00:40 (lead)
- Med round 11 MERGED (84dcdec): live 465 -> 482. Verified: AL 5-14/15-24/25-34/35+ kg, acetazolamide prevention adult; 12 Provisional. Lead rulings: CDC/AAFP/MSD = one WMS line; NHS SPS independent; JTS not counted. AL 2-<5 kg newborn_ok=false pending OWNER decision (MSF/WHO/CALINA/Swissmedic vs CDC/FDA). Backup drug_doses.before_11merge.json. Tests 50 pass.
- NEXT: add TOOL drug_dose records for the new ids to H695 (malaria) and H643 (altitude); re-pass 3 (H669 milling, H656 rice, H752 pedal power MIT PDF, H754 plastics USU, H750 pressure relief); WMS 2024 direct read needs wms.org approval.
- R18 all second vets done (incl. m 69930ed). R16-R18 complete through second vet except re-pass items above.

## State 2026-12-24 ~01:20 (lead, check-in)
- Re-pass 3 done (1a776bb): TOOL records for round 11 ids on H695 and H643; H754 -> Provisional; H669 H656 improved; H752 no figures; H750 not reached.
- 28 Unverified cards in R14-R18 (69 library-wide). Running: re-pass 4A (H576 H592 H605 H608 H611 H614 H635), 4B (H637 H642 H645 H648 H652 H679 H789), med round 12 drafter (live patches: WHO 5.7 >=35 kg, PIH App 13 22-29 kg, levofloxacin renal 2nd source).
- Next: re-pass 4C (H692 H698 H735 H736 H740 H762 H763 H766 H767 H776 H780 H784 H752 H656 H750); round 12 vetters A/B.

## State 2026-12-24 ~01:50 (lead)
- Med round 12 MERGED (f9971d3): 12 live entries patched (appends only), still 482 entries, tests 50 pass. WHO child/adolescent alternatives gated at max_age 19.99 (WHO M5 definitions). MSF 13.1 mislabel corrected by appended notes on 7 entries. Tularemia US 750 mg kidney rows allowed (inference labelled; IV GAP).
- Round 13 candidates: apply the same 19.99 gate to the live WHO alternatives on hrze/hr 30to34kg and the WHO main doses on hrze/hr 25to29kg (edits live items -> needs 2 vets); WHO adult table Module 4 Annex 4 A4.1 (image only); MSF 14-22 kg rows; optional calculator confirm_condition on alternatives.
- Re-pass 4A-4D done (9559b1b, 046f251, b1f5896, cd710d1). Still Unverified in R14-R18: H608, H692, H752, H766, H767, H784 (+ check others).

## State 2026-12-24 ~02:15 (lead)
- Med round 13 MERGED (7de8218): age gate 19.99 on live WHO 25-34 kg TB rows; MSF/PIH child rows 12-22 kg; build-script bugs B1-B5 fixed with 8 tests; calculator C1 (first call takes entry whose covers_outside_main alternative covers the person) + regression test; 51 tests pass; 482 entries.
- Round 14 candidates: WHO Module 4 Annex 4 Table A4.1 adult TB weight bands (text in 2025 accessible handbook PDF on tbksp.who.int, offset ~1,000,000; a search returned it) — may change what adults see at 25-35 kg; age gate for child dispersible TB entries 3-25 kg (40-year-old at 24 kg gets child dose; no printed age limit — SHINE enrolled 0-16, needs a sourced approach or owner policy); Table 8.6 source URL not recorded.
- Owner Qs added: fetch rule for download links on opened approved pages (A allow same site / B search only); newborn malaria band.

## State 2026-12-24 ~02:20 (lead, check-in)
- Master list fully batched: all 807 rows are in batch inputs (H073b already exists in batchR2).
- 45 cards Unverified library-wide. Running: re-pass 5A (R1: H005 H010 H014 H015 H023 H024 H025 H036), 5B (H286 H289 H311 H312 H320 H335 H336 H342), med round 14 drafter (WHO A4.1 adult TB bands).
- Remaining re-pass groups: R9 H343 H354 H369; R10 H377 H391 H407 H410 H412 H417 H419; R11 H421 H432 H433 H444; R12 H479; R13 H519 H522 H525 H556 H557 H559; R2-R6 H098 H141 H180 H213; R18 H752 H766 H767 H784.
- Owner Q added: age limit for child TB entries under 25 kg (A under-20 owner policy / B open with warning).

## State 2026-12-24 ~03:00 (lead)
- Med round 14 MERGED (18a40c4): WHO-PQ TB090 (+TB070 same publisher) adult HRZE bands as alternatives on 5 intensive entries; SHINE disagreements; HR continuation lead (TB068/TB085) as note only; build guard fixes B6-B8 + 8 tests; 3 calculator tests; 70 tests pass; 482 entries, all Provisional.
- Round 15 candidates: HR continuation alternatives from WHO-PQ TB068/TB085 (adult use = labelled inference, lead to rule); WHO A4.1 still image-only (owner fetch-rule Q); child TB age gate (owner Q).
- Re-pass 5A done (963df52: H005 H023 H025 -> Provisional). Running: 5B (waiting on owner permission), 5C (R9-R10).

## State 2026-12-24 ~03:25 (lead, check-in)
- Re-pass 5B done (d187e92: H289 -> Provisional), 5E done (fab3469: H525 -> Provisional). Running: 5C (waiting on owner permission), 5D (resumed after restart), 5F (H014 H015 H098 H141 H180 H213 H320 H335), med round 15 drafter.
- Lead ruling round 15: WHO-PQ HR 75/150 continuation bands (TB068/TB085) allowed as an alternative on the 4 adult HR entries, adult use labelled inference (no age limit on sheet + companion HRZE sheet says adults, same band scheme).
- New owner Q: planning cards (A Provisional when all safety facts sourced and planning choices labelled / B stay Unverified). Document-library ruling now blocks several R8-R9 cards.

## State 2026-12-24 ~03:55 (lead)
- Med round 15 MERGED (01c7b38): WHO-PQ HR 75/150 continuation alternatives on 4 adult HR entries (adult use = labelled inference), 74 tests pass, 482 entries, all Provisional.
- Re-pass 5C (712ef01: H369 H354 -> Provisional), 5F (71122c2: H141 H320 -> Provisional) done. 5D waiting on owner permission.
- Still Unverified, not yet reached: H213, H335, H377, H407, H410 (+ others still Unverified after passes). Leads: NBK613096 (A4.1 text), stoptb.org / msf.org approval for an independent TB source; HR prevention entry (PREV15 lead).
- Permission-prompt pattern: stalls coincide with direct PDF downloads / redirects (e.g. research.fs.usda.gov PDF).

## State 2026-12-24 ~04:30 (lead, check-in)
- Library status counts (CARD line): 36 Unverified, ~768 Provisional, 3 Verified (grep "status X" on CARD lines).
- Re-pass 5G resumed after its permission prompt was withdrawn (told: no PDFs, no off-domain hosts). 5D still waiting on owner permission prompt.
- Most remaining Unverified cards wait on owner decisions (document libraries, planning cards). Next optional work: HR TB prevention entry (PREV15), retry NBK613096 (WHO A4.1).

## State 2026-12-24 ~05:00 (lead, check-in)
- Re-pass 5G done (58f82bc: H213 H377 H407 -> Provisional; H335 OSHA fall rules; H410 not reached). 5D done (55f0e62: no upgrades; H421 WHO Vol 4 PDF lead).
- Permission-prompt cause nearly confirmed: direct PDF downloads with query strings (apps.who.int/iris/bitstream/...pdf?sequence=5&isAllowed=y) and off-host redirects.
- Running: med round 16 drafter (3HR TB prevention new entries, staging only).
- Remaining Unverified worth a pass when unblocked: H410, H412, H417, H419, H421 (needs WHO Vol 4 PDF), H432, H433, H444, H335 framing.

## State 2026-12-24 ~05:35 (lead, check-in)
- Med round 16 (3HR TB prevention, 4 new entries): drafted (671867e), vetted A (395bc2a) and B (1697a3f); merge running with calculator safety fixes (prevention entries need a prevention token; negation guard for confirm keywords, whole-table before/after diff). Lead rulings: 65 kg main = CDC/Canada 300/600 mg in mg only; no tablet-count equivalent (owner Q).
- New owner Qs: no chest x-ray -> decline 3HR? (A decline / B show Canada's requirement); tablet count for CDC dose at >=65 kg (A labelled arithmetic / B mg only, current).
- Running: re-pass 5H (H410 H412 H432 H433 H444).

## State 2026-12-24 ~06:00 (lead)
- Med round 16 MERGED (a105263): 4 3HR TB prevention entries, 486 live; calculator: prevention token required, treatment words excluded, negation guard on all gated entries (96 negated calls dose->confirm on old table, all intended).
- Confirm use-text bypass FIXED (4800e6a): own use text no longer counts as confirmation; 66 calls dose->confirm, all intended; 84 tests pass.
- Re-pass 5H done (752160a: H444 -> Provisional). H433 still unsourced.
- Known calculator limits (fail safe): nifedipine HAPE prevention confirms only by id or part of its indication; extra words after full indication match nothing.

## State 2026-12-24 ~06:35 (lead, upkeep check-in)
- Re-pass 5I done (2e7d045, d8c382d): H433 and H335 -> Provisional. nc.gov and awc.org added to approval box (H335 stairs/nailing/bracing/design values).
- Upkeep: lint 0 errors; 84 tests pass; 30 cards Unverified library-wide. Remaining work waits on owner decisions/approvals. Check-ins are upkeep-only until the owner replies.

## State 2026-12-24 ~07:10 (lead)
- Owner 06:50: approved 124 sites (c57fb67; westmarine/globalsecurity not approved); rulings in CLAUDE.md (423e2e3): document-library copies count as original publisher; planning cards may be Provisional; location shortlist New England/NY/MI.
- Done today: doc-library marks (b6e5de6, fef5ac3), planning rule (66e3df8), second-vet H343/H421/H559 (17eb817), regional law (31179aa) + first vet (42ec679), regional climate (94a1ff4), regional hazards incl. new H808 (304e4f4) + first vet (1d9c33e), second sources water/building (59ff9eb..320c3ed) + first vet (dad6d8e), goats/sanitation (67d30e5, 4cbe44c), method re-pass 6 (9c2e165, 9c0a10e, 97fd795), second vet H010/H024 (c3b59d6), TB independent check (0fc286d), med round 17 draft (b6c7e9a).
- Unverified now 7: H286 H098 H180 H014 H015 H412 H391. Lint 0 errors; 94 tests pass (84 + 10 staging round-17).
- Running: med round 17 vetters A and B. Next: merge round 17 if both approve.
- Queued for next owner message (search budget ~used): second vets H776/H630/H778 (NH 627:4 III(b)(c) possible reversed sense), H808/H065, H559 (stock hazards), 7 water/building cards; re-open un-reopened CDC/USFWS/Maine/NWS pages.
- New approval box: malegislature.gov mi.gov nysenate.gov rilegislature.gov vermont.gov iccsafe.org ri.gov uri.edu healthvermont.gov vtfishandwildlife.com leevalley.com finewoodworking.com ccohs.gc.ca mtu.edu stlouisfed.org iko.com (rcfp.org not recommended).
- Owner Q new: round 17 newborn <4 kg 3HR liquid band allowed while 4 kg+ entries refuse newborns.

## State 2026-12-24 ~07:40 (lead)
- Med round 17 MERGED (1f8fbd1): 491 live (+5 child 3HR prevention entries, MSF Table 16.2; 5 live entries appended). Lead rulings: newborn_ok true on 4-7.9 kg band (inference); tablets-per-10 ml stays GAP (owner Q); MSF not independent of WHO-PQ (no Verified). 994/5438 calc calls changed, all intended. 99 tests pass.
- Known calculator gap (pre-existing, C1): no weight-for-age plausibility check (grams/pounds land in adult bands). Round 18 queued for next owner message.

## State 2026-12-24 ~08:00 (lead) — MARKS PASS
- Owner 07:54: "Finish all cards within 6 hours" = option 1: Unverified to 0 and resolve all open marks (1,019 marks on 398 cards; second-vet high-risk only; GAPs stay); continue with the rest (second-vet every card) if finished. Search cap lifted to ~900 for this job, pace ~125 pages/hour, stop ~14:00.
- Brief: /home/claude/scratch/marks/BRIEF.md (copy in cards/marks_pass/BRIEF.md); batches /home/claude/scratch/marks/batch01..20.txt; logs cards/marks_pass/batchNN.psv.
- Repass7 done (331399c, 3acd8f9, d3d2cd1): H412, H015 -> Provisional. Unverified 5: H014 H180 H098 H286 H391.

## State 2026-12-24 ~08:25 (lead, check-in)
- Marks pass: batches 02-06, 09-11, 15, 16 done (10/20). Running: 01, 07, 08, 12-14, 17; Unverified agent (H014 H180 H098 H286 H391; H075 dropped to Unverified in batch 03).
- Round 18 weight-for-age guard: drafted (d31f674), vetted A (7d796c4) and B (5d37f30), merger running with lead rulings (gate+confirm for 5-17 and adults >95th; >=10x ceiling not confirmable; exact-clause confirm phrase; reject NaN/inf (also a live bug); low-weight warning >5y; smoothed 95th; infant caution).
- Hunting/trapping 8 states done (4136014, ab71102). te.com awaiting approval.

## State 2026-12-24 ~08:57 (lead, check-in)
- Marks pass: 13/20 batches done (02-06, 09-11, 15-18, 20); running 01, 07, 08, 12, 13, 14, 19. Real open marks library-wide ~219.
- Round 18 MERGED (bce7c53) + ruling 6 reverted (6acf7b6): weight-for-age guard live; 309 tests. Known misses: light people entered in lb. Owner Q: round 19 require weight unit.
- Second-vet pass (151 cards, cards/vet2_pass/v00-v12): v00, v02-v06 done; running v01, v07, v08, v09.
- Lint 0 errors; Unverified 6 (H014 H180 H098 H286 H391 H075).

## State 2026-12-24 ~09:30 (lead, check-in)
- Marks pass: 17/20 batches + sweeps s0-s2 done; running 07, 12, 14. Unverified batch U done (H014 H180 H098 H286 H391 -> Provisional). Leftovers L1 running (H075 food storage still Unverified).
- Second-vet pass: 12/13 done; v01 running.
- Verified push (cards/verify_pass, 111 high-risk cards, p00-p11): p00 done (0 Verified; H274 3 items short, H172 1 item short); p01-p04 running.
- Sites waiting: te.com pa.gov.

## State 2026-12-24 ~10:00 (lead, check-in)
- Marks pass: 19/20 batches + sweeps done; batch 12 running. Second-vet pass 13/13 + vR done. Unverified 0. Verified: H274 (new) + 3 old; H068 back to Provisional (rule: include all).
- Verify wave 1 (p00-p11) and wave 2 (q00-q06) done except p01, p07 running. Dose-fix (4bfa232): 54 dose items moved off 6 cards into tools/data/MEDICINE_NEEDS.md -> next medicine round, H472 first (owner Q).
- Search budget (~900 for the job) nearly spent; no new web agents.
- Lead rulings pending owner: publisher families (NIH one; StatPearls separate), dose timings/tapers -> dose table, "background" figures non-critical, safety leads don't lower status, MSKCC Tier 2, same-publisher redirects OK, single-protocol Verified rule (owner Q).

## State 2026-12-24 ~11:20 (lead) — "finish all cards" job COMPLETE
- 808 cards: Verified 6 (H068 H149 H152 H172 H274 H614), Provisional 802, Unverified 0. Open vetter marks on record lines: 0. Every card has a VET2 (second vet). Lint 0 errors; 309 tests pass.
- Sites: owner approved 19 more at 10:53 (db3038f). Waiting: drugs.com.
- Next (owner Qs): medicine round for the 54 items moved to tools/data/MEDICINE_NEEDS.md (H472 first); round 19 weight-unit field; lead rulings to confirm (publisher families, dose timings/tapers -> dose table, background figures, safety leads, MSKCC Tier 2, same-publisher redirects, history-line edits); single-protocol Verified rule.

## 2026-12-24 ~11:40 check-in
- Done since 11:20: gap-fill g0–g3 (18 cards) + first vet + second vet (H729 parsnip fixed, H046/H091/H756 fixed, ~55 marks still open; H019 untouched); round 20a/20b drafted + vets A/B; round 19 drafted + vet A (R1 double-read, R2 SDK schema, R3 under-5 floor: adopt vet A floor; R4 lb confirm adopted by lead, owner may overturn).
- Running: round 20a merger (live drug_doses.json mid-merge, tests transiently failing), round 20b merger (waits for MED_MERGE_20a.md), round 19 vet B. Then round 19 merger (after round 20).
- Search budget for 11:04 message spent. Open marks + diazepam intervals + gap-fill dose items need next message's budget.
- Counts: 808 cards, Verified 6, Provisional 802, lint 0 errors.

## 2026-12-24 ~12:15 check-in
- Round 20a merged (8eb67db, 491→496), round 20b merged (94d33f2, 496→509). 484 tests pass, lint 0 errors at those merges.
- Round 19 vets A and B done (MED_VET_19_A/B). Round 19 merger running (waits for 20b, then archives calc_safety/server, migrates tests and cards incl. H088/H240/H461/H511, docs, lint rule).
- Open for later rounds: live zinc <6 m edge 0.5 overlap; oxytocin PPH entries no min age; benzylpenicillin wound prophylaxis not gated; EC keyword tweak needs a `set` round; Merck IV wording/daily, drop factor, child pen G line.

## 2026-12-24 ~12:46 check-in
- Round 19 merged (0e60ea9): weight_unit required; 517 tests. Card-edit vet + quicklime consistency done (4511aed): 394 TOOL lines run, 0 differences; H030/H063/H131/H661 now carry all three quicklime methods from H753.
- Running: round 21 drafter (set-capable: zinc 6 m edge, oxytocin PPH min age, benzylpenicillin wound gate, EC keywords, refuse boolean weight). Then two vets and merge.
- Dose table 509 entries (117 Verified, 392 Provisional). Cards 808 (6 Verified).

## 2026-12-24 ~13:17 check-in
- Round 21 drafted (6bfc6c3, staging): zinc edge, oxytocin PPH min age, benzylpenicillin wound gate, EC main use, bool weight guard. 529 tests.
- Lead leanings sent to vets: no hard under-12 refusal for oxytocin PPH (review 20b min-age-12 entries too); fix zinc edge in code (exclusive "under X" bound) instead of 0.499; fix bool on SDK path and age_years.
- Running: round 21 vets A and B. Then merger.

## 2026-12-24 ~13:48 check-in
- Round 21 vet A done (9b782c3): merge c1/c2, d1, e; drop a1, b1, b2. Fix age-band edges in code (max_age_exclusive; ~100 band gaps across the table); EC lead with 3 mg when an enzyme inducer is named; age display 4 sig figs under 1 y. Later set round: pelvic-infection antibiotics under-12 refusal; prophylaxis main-use widening.
- Running: round 21 vet B.

## 2026-12-24 ~14:20 check-in
- Round 21 vet B done (a596530): live holes found — bool age/strength read as numbers on all paths; SDK fallback path coerces pregnant "yes"/1 and weight_confirmed "true" into True. "no wound" still gives prophylaxis dose.
- Round 21 merger running with lead rulings (merge c1/c2, d1, bool/type guard on all 4 paths, max_age_exclusive for zinc/vitamin A (+vit D/levothyroxine where pure arithmetic), EC 3 mg lead for inducers; drop a1/b1/b2; vet B chain-check test).

## 2026-12-24 ~15:22 check-in
- Round 21 MERGED (45c1190): bool/type guard all 4 paths (SDK no longer coerces pregnant/weight_confirmed), benzylpenicillin wound gate, "no wound" veto, EC inducer lead 3 mg + threw up, max_age_exclusive (zinc, vitamin A, vitamin D rickets <3 m). 555 tests, 0 dose-number changes. Oxytocin PPH min age stays null.
- Running: post-merge independent check (POSTCHECK_21.md), incl. the 441 EC age refusals.
- Next set round list: MED_MERGE_21.md "open for next set round".

## 2026-12-24 ~16:24 check-in
- Post-merge check of round 21 done (d286771): P1 EC "no rifampin/no inducers" no longer LEADs; P2 strength must be finite > 0 (was -54 tablets / crash). 599 tests, lint 0 errors. Open: "stopped rifampin" and other unrouted EC phrasings, "no wound infection" wrong veto, girl 10-<16 inducer lead.
- Running: independent review of the d286771 code fixes (REVIEW_POSTCHECK_21.md).

## 2026-12-24 ~16:50 — no-web work COMPLETE, idle
- Review of post-check fixes (f3adf54): P1 hole fixed (clause-level negation for EC lead); P2 sound. 627 tests pass, lint 0 errors.
- Done today since 11:04: medicine rounds 20a/20b/21 merged (491→509 entries), round 19 weight_unit merged, gap-fill g0–g3 + two vets, quicklime consistency, post-merge checks.
- Open, needs web budget: ~55 open card marks; Verified push; diazepam rectal intervals + DailyMed limits; gap-fill dose items (H091 inversion/late PPH/TXA, H046 trimethoprim/folic, H063 albuterol); source re-read for 0.49 and newborn age bands.
- Open, set/code round (no web): MED_MERGE_21.md list + EC unrouted phrasings ("stopped rifampin", 4-week window), "no wound infection" veto, girl 10–<16 inducer lead, under-12 AGE CHECK for pregnancy-only entries, strength floor (owner policy).
