# Knowledge bank gap audit (outside-in)

Date: 2026-11-05. Read-only audit: the master list was not edited.

## Premise

When the owner asked about making ammunition, the coordinator answered from memory instead of checking the bank. It missed that ammunition storage and reloading existed (K332), and that bullet casting, stockpile planning and archery were not there yet (they are now being written as K808 to K810). This audit does two things:
- adds a lookup tool, so the coordinator can check the bank before it answers
- compares the bank against independent checklists, so gaps are found without anyone relying on memory

## Method

1. **Lookup tool.** `tools/coverage_check.py "topic" ...` searches, offline, in about 1.5 seconds per run:
   - master-list rows and batch input rows
   - card CARD, ASKS and FACT lines
   - the Storage and Videos sheets
   - calculator docstrings

   It uses word stems and a hand-built synonym table. Verdicts are COVERED, PLANNED, LIBRARY ONLY or NOT FOUND. A COVERED verdict that comes only from passing card text is flagged "via card text only". `--brief`, `--json` and `--file` modes are available. Tests: `tools/test_coverage_check.py`, 12 tests, all passing.
2. **Checklists.** I ran 423 topics from 10 independent lists through the tool, plus 126 questions a family would realistically ask. I then judged every match by hand: keyword hits overstate coverage (see sweep B). Seven lists were fetched from approved sites. Three could not be fetched and were typed from memory, so treat them as weaker evidence. All 20 web searches were used.

| Checklist | Items | Source |
|---|---|---|
| Scouts BSA merit badges (142 current) | 142 | https://en.wikipedia.org/wiki/Merit_badge |
| 4-H project areas (article list only, thin) | 22 | https://en.wikipedia.org/wiki/4-H |
| IHEA-USA hunter education standards and bowhunter addendum | 42 | https://www.mass.gov/files/documents/2018/03/30/ihea-usa-hunter-education-standards.pdf ; https://www.mass.gov/doc/ihea-usa-bowstandards/download |
| Hesperian, Where There Is No Doctor (classic and new editions) | 31 | https://hesperian.org/wp-content/uploads/pdf/en_wtnd_2022/en_wtnd_2022_fm.pdf ; https://en.hesperian.org/hhg/New_Where_There_Is_No_Doctor |
| Hesperian, Where Women Have No Doctor | 31 | https://hesperian.org/wp-content/uploads/pdf/en_wwhnd_2020/en_wwhnd_2020_fm.pdf |
| Hesperian, Where There Is No Dentist | 16 | https://hesperian.org/wp-content/uploads/pdf/en_dent_2020/en_dent_2020_fm.pdf |
| US Army FM 21-76 Survival (chapters and appendices) | 28 | https://ahecdata.utah.edu/stated/data-bank/Us%20Army%20Survival%20Manual/view_all.cgi?o=AQXXAR |
| FEMA CERT Basic Training units (**from memory**; fema.gov and ready.gov fetches failed) | 10 | (not fetched) |
| WHO Model List of Essential Medicines sections (**from memory**; the iris.who.int fetch failed) | 30 | (not fetched) |
| Library of Congress Classification S, T, R and Q subclasses (**from memory**; the Wikipedia page was blocked) | 71 | (not fetched) |
| Family questions (written for this audit; 16 domains, including defence, hunting, children, elders, pregnancy, mental health, legal, money and repair) | 126 | - |

Every item, with the query used, the tool's verdict, my verdict and the rows it rests on, is in `gap_audit_items.psv`. To rerun the audit: `python3 tools/gap_audit_run.py` (the inputs are in `tools/tests_fixture/gap_audit_*.psv`).

## Results

The table below is my verdict on each item, not the tool's:

| Verdict | Checklists (423) | Family questions (126) | Total |
|---|---|---|---|
| Covered (a card exists and addresses it) | 175 | 61 | 236 |
| Partial (a card exists but is thin, or the topic is only mentioned) | 76 | 16 | 92 |
| Planned (a row exists, but there is no card) | 121 | 44 | 165 |
| Library only | 1 | 0 | 1 |
| **Missing** | 9 | 5 | **14 items, which collapse to 7 proposed rows** |
| Out of scope (for example golf, scuba, theatre) | 39 | 0 | 39 |
| Excluded by the library rule (weapon-making, explosives) | 2 | 0 | 2 |

What the results mean:
- **Breadth is good.** Only 14 of 508 in-scope items have no row at all.
- **Depth is the real exposure.** 165 items rest on rows that have no card.
- **"Planned" means nothing is held locally yet.** Downloaded = "No" on all 780 master-list rows, so for a planned item the AI has only the general ZIMs.
- **131 of the 262 P1 rows have no card.** The uncarded rows the audit leaned on most are:

| Row | Subcategory | Audit items resting on it |
|---|---|---|
| K160 | Hunting | 10 |
| K005 | Bites, stings and poisoning | 7 |
| K331 | Firearm cleaning and repair | 7 |
| K003 | Fractures and sprains | 6 |
| K330 | Marksmanship | 6 |
| K001 | Bleeding control and shock | 5 |
| K030 | Dentistry | 5 |
| K013 | Diagnosis without a lab | 4 |
| K036 | Childbirth | 4 |
| K055 | Life-sustaining drug dependency plan | 4 |

## Missing, ranked by harm

I ranked these by how much a family in a long breakdown would depend on the topic (for calories, water, warmth, health and security) and by the harm if it were absent. The ranking is my judgement; no scoring formula was used. The full proposed rows are in `gap_rows.psv`.

| # | Proposed row (Domain > Subcategory) | Priority | Regional | Depth needed | Form | Why it matters |
|---|---|---|---|---|---|---|
| 1 | Homestead planning and design > Realistic food sources and calorie budget | P1 | Yes | Quick card + field manual + deep text | Card + calculator | No row compares kcal and protein per acre, per animal and per labour hour across gardens, grain, livestock, fishing, trapping and hunting, or covers game depletion when many households hunt. The figures exist in pieces (K106, K580, K162, K166, K809) but nothing puts them together. |
| 2 | Governance, law and conflict > Community defence and emergency organisation | P1 | No | Quick card + field manual | Card + download | K340 covers a neighbourhood watch only. Nothing covers mutual-defence pacts, an incident-command chain for fire, medical and intruder emergencies, muster and alarm signals between farms, or written limits on force. Defensive organisation only. |
| 3 | Disasters and emergencies > Utility and fuel shutoffs | P1 | No | Quick card + field manual | Card | Propane, gas-meter and electrical-main shutoff after an earthquake, flood or fire is absent; only the water main is covered (K529). The harm is fire, explosion or carbon monoxide. |
| 4 | General and long-term medicine > Urinary tract and kidney problems | P1 | No | Quick card + field manual + deep text | Card | UTIs are common and pyelonephritis can lead to sepsis. Stones and retention in women and elders have no row. The Hesperian sources are already in the Storage plan. |
| 5 | Hunting, trapping and butchering > Small game, upland bird and waterfowl hunting | P2 | Yes | Field manual + deep text | Card | These are the realistic everyday protein. K160 is generic and has no card. |
| 6 | Wilderness survival and rescue > Safe travel between settlements | P2 | No | Field manual + deep text | Card | Avoiding, being approached, robbery and detention response, and overdue triggers (FM 21-76 chapters 20 and 22). |
| 7 | Hunting, trapping and butchering > Wildlife, bird and track identification | P2 | Yes | Field manual + deep text | Download + short card | Game ID, sexing, ageing, tracks and sign. The field guide set (K641) has plants, mushrooms and trees only. |

These are deliberately *not* proposed, because their benefit is small next to the effort, or because they are only realistic as a backup:
- archery as a primary food source (K810 already says so; P3 is right)
- bullet casting as anything more than a component backup (K808)
- trapping or foraging as a main calorie source (lean small game cannot carry a diet)
- fish ponds (K156, P3)
- lens grinding (K033), smelting ore (K259) and home-built lead-acid cells (K230)

## Realism pass (owner request)

For each major need, I checked whether the bank has a realistic primary method, a backup, and the numbers needed to plan it.

| Need | Primary | Backup | Planning numbers | Status |
|---|---|---|---|---|
| Calories | Staple crops K108 (card), potatoes and vegetables K106 (card), milling K183 (card) | K532 crop-failure reserves (card); K177 bulk storage (no card) | K106: 2,100 kcal per person and yields per 100 ft; K580: yields per acre | **Gap:** no cross-source kcal per acre or animal (row 1) |
| Protein | Poultry K132, cattle K134 (cards); goats and sheep K133, pigs and rabbits K135 (no card) | Fishing K155 (card); hunting K160 and trapping K161 (no card); archery K810 | Eggs per hen (K132), venison yield (K162), deer carrying capacity (K166) | **Partial:** no trapping or fishing yield, and no depletion under heavy harvest |
| Water | Wells K089, springs K097, rain K092 | Purification K091 (P1, **no card**) plus `bleach_dose()` | K098 water budget (card) | Mostly covered |
| Heat | Wood heat K213 (P1, **no card**) | K529 winterizing, K219 other fuels (cards) | `firewood_budget()`, K266 | **Partial:** K213 and K214 need cards |
| Medical | K013, K014, K048, K050 (all **no card**) | K054 infection care without antibiotics (card) | `drug_dose()`; K055 stock math (no card) | **Partial:** the largest uncarded cluster |
| Trauma care | K001 (TCCC source, **no card**), K002 (card) | K006 triage (no card) | - | **Partial:** "gunshot" and "penetrating" appear in no row |
| Security and community defence organisation | K335, K340, K337 (cards) | K569 negotiation, K533 neighbours (no card) | K340: one block captain per 10-15 homes | **Partial** (row 2) |
| Communications | Ham radio K360 (card) | K364, K361 (no card) | K597 frequency plan (no card) | Covered |
| Tools and repair | K243, K278, K588 (cards) | K276 (card) | K538 wear-out register (no card) | Covered |
| Fuel | K227 (card), K536 fuel stockpile (P1, **no card**) | K219 (card) | `firewood_budget()` | **Partial:** K536 needs a card |
| Legal and ethics of force | K677 (card) | K328 self-defence law, K458 (no card) | - | **Partial** |
| Morale | K063, K064, K474 (cards) | K059, K675 (no card) | - | Covered |

## Partial items: a row exists but is thin

Proposed changes to existing rows (to widen Covers or add a card):

| Row | Proposed change |
|---|---|
| K001 / K520 | Name gunshot and penetrating trauma in Covers and give it a card. A family question about a gunshot wound to the leg finds nothing by that wording. |
| K003 / K435 | Hip fracture in elders: non-operative care, traction, nursing and long bed rest. |
| K160 | P1 and cited by 10 audit items, but has no card. Add firearm shot placement and range, game recovery and blood-trailing (K810 lists blood-trailing as a GAP), field carries, and elevated-stand safety (only K518 covers that now). |
| K161 / K155 | Expected yields (catch per trap-night, per net-day) feed row 1. |
| K166 | Covers carrying capacity, but not what happens when every household hunts the same range. |
| K331 | Misfire, hangfire, squib and barrel obstruction (from the hunter education standards). |
| K332 | Shotshell reloading specifics. |
| K779 | Light, smoke and noise discipline (FM 21-76 camouflage). |
| K358 / K564 | Searching collapsed buildings, cribbing and casualty carries (FEMA CERT light search and rescue unit). |
| K014 | Headache and migraine. |
| K025 | Parkinson's disease. |
| K015 | Heart failure: salt, fluid and diuretic stock. |
| K030 | Thrush and mouth sores. |
| K023 | Long-term loss of HIV treatment (low prevalence). |
| K282 | Drafting clothing patterns. |

## Sweep A: new tests that may now be needed

1. **Coordinator check test.** For a set of questions, assert that the coordinator calls `coverage_check.py`, or reads its output, before it answers. This is the failure that started the audit.
2. **Golden regression set.** Rerun `tools/gap_audit_run.py` after each card batch and diff the verdicts against `gap_audit_items.psv`. Expect PLANNED to move to COVERED, and MISSING to move once `gap_rows.psv` rows are added.
3. **Tool precision test.** Sample about 50 of the tool's COVERED verdicts and record how many a person agrees with. Here the tool gave 300 strict COVERED verdicts on the checklists; I judged 175 as covered (about 42% over-credit). Set a target and track it. A design of experiment is not needed for this; a fixed hand-labelled sample is enough.
4. **False-friend tests.** Add cases for "row covers" against rowing, "instrument" against music, and "conditioning" against skin conditions, alongside the existing ones for nut shell, insulin cartridge and compass arrow.
5. **New-folder test.** Assert that cards in any future `cards/batchNN` folder are found. The glob was widened from `batch0*` during this audit.
6. **Wording test.** "tire repair" against K587 ("plugging and patching") and "gunshot" against K001. Both show the tool misses paraphrases. Decide whether Covers wording or the synonym table should carry these.

## Sweep B: possible inaccuracies

- **Keyword matching both over-credits and misses.** All query words must match (AND), with a hand-built synonym table. Broad words pull in unrelated rows, and the tool calls an item COVERED if any matched row has a card, even when that card is on another subject. Paraphrases are missed. Every verdict above was therefore checked by hand, by one reviewer: me.
- **The synonym groups, the library keyword map and the stemmer are chosen, not derived.** Two examples: Wikipedia and Gutenberg are deliberately given no keywords, so they never turn a gap into LIBRARY ONLY; and the stemmer still leaves "boxes" as "boxe". A different table would move some verdicts.
- **Three checklists were typed from memory:** CERT, the WHO EML and the LCC subclasses. The fetches failed or were blocked, so these are not independent of anyone's memory in the way the other seven are. To fix: fetch them when the approved fetch works (the FEMA CERT participant manual, the WHO EML 2023 PDF, the LOC classification outline) and rerun.
- **Fetched lists passed through a summariser.** The merit badge count matches the article's 142; the Hesperian lists match the table-of-contents pages. Names could still have been dropped or altered.
- **The 4-H list is thin.** It is only the project names in the Wikipedia article, not the full national project catalogue.
- **I wrote the 126 questions myself,** so they lean toward what I expected the bank to hold. A family-written question set would be a stronger test.
- **The harm ranking and the out-of-scope calls are judgement.** A two-axis scoring rubric (dependence 1 to 3, harm 1 to 3) applied by a second reviewer would make the order reproducible.
- **The bank changed during the audit.** Cards K808 to K810 and the `ammo_stockpile()` calculator appeared mid-run, and the results reflect the state on 2026-11-05.
- **"Downloaded = No" on every row** may mean the column is not maintained, rather than that nothing is downloaded. If it is stale, the "planned means nothing local" reading above overstates the exposure.
