"""Round 13 medicine DRAFTER build script (2026-12-24). STAGING ONLY - NOT merged, NOT vetted.

Round 13 patches EXISTING live entries only (no new entries, nothing removed). Unlike round 12 it also
EDITS LIVE LIST ITEMS (item 1, the age gate), so the patch format adds 'set_items':

  per entry id:
    'set'       : {field: new value}  - replace a live scalar field
    'set_expect': {field: old value}  - required for every 'set' key; the set is refused unless the live
                                        value equals it (type-strict) (merge fix B3, vetter B round 13)
    'set_items' : [{'field': list field, 'index': i, 'expect': old value (string) or {key: old value},
                    'set': {key: new value} (dict items) | 'replace': new string (string items)}]
                  - edit ONE live list item in place; 'expect' must match the live item first
    'append'    : {list field: [items]} - add items at the end (as rounds 10-12)

It writes tools/data/staging/round13_live_patch.json, applies it to a TEMPORARY deep copy of the live
table, validates it (homestead_tools/test_structure.validate), prints EXACTLY which live fields change
(old -> new) and asserts that this equals the declared set/set_items (nothing else live changed),
runs calculator smoke checks on the temp copy, and asserts the live file's hash is unchanged.

  python3 round13_build.py                  # write round13_live_patch.json, then validate + report + smoke
  python3 round13_build.py --validate-only  # validate the existing round13_live_patch.json only (writes nothing)

Two independent vetters must check round 13 before any merge (CLAUDE.md, Vetting).
"""
import json, os, sys, copy, tempfile, subprocess, hashlib

D = "2026-12-24"
EX = " [fetch-tool excerpt; the fetch tool returns a model summary, not raw page text]"
W13 = " (drafter round 13, 2026-12-24)"
HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.abspath(os.path.join(HERE, "..", ".."))
# ROUND13_BASE: after the merge the live table no longer matches the drafted state, so tests and re-runs
# point this at tools/data/drug_doses.before_13merge.json (merge-time addition, 2026-12-24).
LIVE_PATH = os.environ.get("ROUND13_BASE") or os.path.join(HERE, "..", "drug_doses.json")
OUT_PATH = os.path.join(HERE, "round13_live_patch.json")

U = {
 "whotb": "https://tbksp.who.int/sites/default/files/inline-files/WHO%20OperationalHandbook_M5_Mx%20of%20TB%20in%20children%20%26%20adolescents_Jun22.pdf",
 # search returned the PDF as https://medicalguidelines.msf.org:443/...; the fetch tool served it from the URL below
 # (same host, default port) - recorded in the form the live table already uses so one document is one URL.
 "msfpdf": "https://medicalguidelines.msf.org/sites/default/files/pdf/guideline-1063-en.pdf",
 "msffr": "https://medicalguidelines.msf.org/fr/viewport/TUB/francais/annexe-8-posologies-journalieres-des-anti-tb-avec-les-adf-20323784.html",
}

DEF_Q = "WHO M5 handbook p.xiii 'Age groups': 'Adolescent: aged 10–19 years (inclusive)'; 'Adult: aged 20 years or over'"
DEF_READ = " (re-read by drafter round 13 on the tbksp.who.int PDF, fetch tool served a stored copy dated 2026-11-02; first read vetter B round 12)"
Q5274 = "WHO 5.2.7.4: 'For children and adolescents weighing 25 kg or over, adult guidance and dose recommendations should be followed.'"
A41_GAP = ("WHO's adult weight-band table (Module 4 operational handbook Annex 4, Table A4.1 'Dosages of anti-TB medicines by weight "
           "band for treatment of DS-TB', tbksp node/3053) is an image (A4_TableA4-1.gif) - not read (GAP).")


def src(name, url, quote, tier=1, stored=None):
    return {"source": name + ("; fetch tool served a stored copy dated %s" % stored if stored else ""),
            "url": url, "quote": quote, "tier": tier, "date": D}


def ALT(label, when, url, quote, **kw):
    a = dict(label=label, when=when, dose_mg_per_kg=None, frequency=None, max_single_dose_mg=None, max_daily_mg=None,
             max_daily_mg_per_kg=None, duration=None, fixed_dose=None, source_url=url, quote=quote, min_age_years=None,
             max_age_years=None, min_weight_kg=None, max_weight_kg=None, covers_outside_main=False)
    a.update(kw)
    return a


def live():
    return json.load(open(LIVE_PATH, encoding="utf-8"))


LIVE = live()
E = {e["id"]: e for e in LIVE["entries"]}


def widx(eid, field, startswith):
    hits = [n for n, w in enumerate(E[eid][field]) if w.startswith(startswith)]
    assert len(hits) == 1, (eid, field, startswith, hits)
    return hits[0]


# ================================================================== item 1: age gate
PEND_W = "GAP (lead ruling round 12): the age gate on the WHO Table 5.7"
WHO_LABEL_30 = "WHO 2022 Table 5.7 (children and adolescents): 3 tablets"
GATE_WHEN = (" WHO handbook definitions (p.xiii): adolescent 'aged 10–19 years (inclusive)', adult 'aged 20 years or over' "
             "(gate 19.99, drafter round 13).")

ITEM1 = []
for eid in ("hrze_fdc_tb_intensive_30to34kg", "hr_fdc_tb_continuation_30to34kg"):
    alt = E[eid]["alternative_doses"][0]
    assert alt["source_url"] == U["whotb"] and alt["label"] == WHO_LABEL_30 and alt["max_age_years"] is None
    wi = widx(eid, "warnings", PEND_W)
    old_w = E[eid]["warnings"][wi]
    new_w = ("Age gate (drafter round 13; the round-12 lead ruling left it pending): the WHO Table 5.7 alternative on this "
             "entry carries max_age_years 19.99 (%s). From age 20 it is shown with applies False. The main MSF/PIH Appendix "
             "13 dose (2 tablets, no age limit printed) is unchanged and covers adults. %s %s" % (DEF_Q, Q5274, A41_GAP))
    ITEM1.append({"id": eid,
      "set_items": [
        {"field": "alternative_doses", "index": 0,
         "expect": {"label": alt["label"], "max_age_years": None, "when": alt["when"]},
         "set": {"label": "Child/adolescent table only — " + alt["label"], "max_age_years": 19.99,
                 "when": alt["when"] + GATE_WHEN}},
        {"field": "warnings", "index": wi, "expect": old_w, "replace": new_w}],
      "append": {"field_notes": [
        "Drafter round 13 2026-12-24 (LIVE ITEM EDIT, set_items): alternative_doses[0] (WHO Table 5.7, 3 tablets) edited in "
        "place: label prefixed 'Child/adolescent table only — ', max_age_years None -> 19.99, WHO definitions appended to "
        "'when'. Gate from %s%s. Same gate and label as the round-12 WHO alternatives on the 35 kg+ entries. Supersedes "
        "'Lead ruling round 12: age gate ... deliberately NOT applied this round'." % (DEF_Q, DEF_READ),
        "Drafter round 13 2026-12-24 (LIVE ITEM EDIT, set_items): warnings[%d] replaced because it said the calculator "
        "treats the WHO alternative as applying to adults (no longer true once gated). Old text kept here verbatim: '%s'"
        % (wi, old_w)]}})

MSF_ADULT = {"hrze_fdc_tb_intensive_25to29kg": "2 adult EHZR 275/75/400/150 tablets + 1 isoniazid 100 mg tablet (23-29 kg row)",
             "hr_fdc_tb_continuation_25to29kg": "3 adult HR 75/150 tablets (22-29 kg row)"}
for eid, msf in MSF_ADULT.items():
    e = E[eid]
    assert e["max_age_years"] is None and e["fixed_dose"].endswith("'Dosages based on expert opinion').")
    alt = e["alternative_doses"][0]
    assert alt["source_url"] == U["msfpdf"] and alt["covers_outside_main"] is False and alt["max_age_years"] is None
    wi = widx(eid, "warnings", PEND_W)
    old_w = e["warnings"][wi]
    new_w = ("Age gate (drafter round 13; the round-12 lead ruling left it pending): the WHO Table 5.7 MAIN dose on this entry "
             "is from a child/adolescent table and carries max_age_years 19.99 (%s). For age 20 and over at 25 to under 30 kg "
             "the calculator withholds the WHO main dose and gives the MSF/PIH Appendix 13 alternative instead "
             "(covers_outside_main; MSF/PIH prints no age limit): %s once daily. This is the only dose read for this weight "
             "that is not limited to children/adolescents. %s %s No dose was invented; the MSF/PIH row is unchanged."
             % (DEF_Q, msf, Q5274, A41_GAP))
    ITEM1.append({"id": eid,
      "set": {"max_age_years": 19.99},
      "set_expect": {"max_age_years": None},
      "set_items": [
        {"field": "alternative_doses", "index": 0,
         "expect": {"covers_outside_main": False, "when": alt["when"]},
         "set": {"covers_outside_main": True,
                 "when": alt["when"] + "; also the dose given for age 20 and over, where the WHO child/adolescent main dose "
                                       "is withheld (drafter round 13)"}},
        {"field": "warnings", "index": wi, "expect": old_w, "replace": new_w}],
      "append": {
        "warnings": ["Age 20 and over, 25 to under 30 kg: the calculator answer carries 'main_dose_withheld' (WHO main dose "
                     "above its age 19.99 gate) and the MSF/PIH row as the dose, with the note that the sources disagree on "
                     "whether this age is covered. Under 20: the WHO main dose with the MSF/PIH row shown as an unranked "
                     "alternative (as before)." + W13],
        "field_notes": [
          "Drafter round 13 2026-12-24 (LIVE FIELD EDIT, set): entry max_age_years None -> 19.99 (WHO Table 5.7 is the main "
          "dose and is for children and adolescents; gate from %s%s)." % (DEF_Q, DEF_READ),
          "Drafter round 13 2026-12-24 (LIVE ITEM EDIT, set_items): alternative_doses[0] (MSF/PIH Appendix 13) "
          "covers_outside_main False -> True and a note appended to 'when', so adults at 25 to under 30 kg are not left "
          "with no dose. Options weighed: (a) gate the entry and let the MSF/PIH row cover adults [chosen: no dose text "
          "rewritten, children unchanged]; (b) swap the main dose to MSF/PIH [rejected: rewrites the live main dose and "
          "changes the child answer]; (c) leave ungated [rejected: the WHO child/adolescent dose would be the main answer "
          "for adults]. Supersedes 'Lead ruling round 12: age gate ... deliberately NOT applied this round'.",
          "Drafter round 13 2026-12-24 (LIVE ITEM EDIT, set_items): warnings[%d] replaced because it said the calculator "
          "treats the WHO main dose as applying to adults (no longer true once gated). Old text kept here verbatim: '%s'"
          % (wi, old_w)]}})

# ================================================================== item 2: WHO adult table (GAP)
GAP2 = ("Drafter round 13 2026-12-24, WHO adult DS-TB table (Module 4 Annex 4 Table A4.1) - GAP stays: tbksp.who.int/fr/node/3053 "
        "re-opened: Table A4.1 is an image (A4_TableA4-1.gif), only the legend 'DS-TB: drug-susceptible TB; FDC: fixed-dose "
        "combination; TB: tuberculosis.' is text. NCBI Bookshelf NBK613096 (returned by search; title not seen): first try "
        "rate-limited by the fetch service, second try served a reCAPTCHA page - not read. The WHO publication page for the "
        "'WHO consolidated operational handbook on tuberculosis: module 4: treatment and care' (23 April 2025, "
        "who.int 9789240108141) lists a PDF download on iris.who.int; no search returned that PDF URL, so it was NOT fetched "
        "(fetch rule: only URLs returned by a search). Next round: a search that returns the iris PDF, or owner/lead ruling "
        "on following a download link from an opened approved page.")
ITEM2_IDS = ["hrze_fdc_tb_intensive_25to29kg", "hr_fdc_tb_continuation_25to29kg",
             "hrze_fdc_tb_intensive_30to34kg", "hr_fdc_tb_continuation_30to34kg"]

# ================================================================== item 3: MSF/PIH Appendix 13 child rows
S_PDF = src("MSF/Partners In Health, Tuberculosis: Practical guide (Feb 2025), Appendix 13 Daily dose of TB drugs using fixed-dose "
            "combinations ('Update: October 2022'), 13.1 Conventional regimens, read at character offset 393000 of 503428 (drafter round 13)",
            U["msfpdf"],
            "Intensive-phase headers as extracted: 'Weight (kg)', 'Paediatric formulations', 'Adult formulations'; sub-headers "
            "'HZR 50/150/75 mg', 'E 100 mg', 'E 400 mg', 'H 100 mg', 'EHZR 275/75/400/150 mg'. Rows: '12-13 3 tab 2 tab − − −'; "
            "'14-15 3 tab 3 tab − − −'; '16-17 4 tab 3 tab − − −'; '18-22 4 tab − 1 tab − −'; '23-29 − − − 1 tab 2 tab'. "
            "'Note: ethambutol is not routinely given to all children: see Chapter 9.' Worked examples: 'A child weighing 9 kg "
            "takes 2 tablets of HZR (50 mg/150 mg/75 mg) + 2 tablets of E (100 mg) once daily.' 'A child weighing 20 kg takes 4 "
            "tablets of HZR (50 mg/150 mg/75 mg) + 1 tablet of E (400 mg) once daily.' HR table headers 'Paediatric formulation "
            "HR 50/75 mg', 'Adult formulation HR 75/150 mg'; rows '12-14 3 tab −'; '15-21 − 2 tab'; '22-29 − 3 tab' (the "
            "extraction labels the HR table '13.2': known off-by-one heading artefact, resolved in round 12 as 13.1 "
            "Continuation phase)." + EX, tier=1)
S_FR = src("MSF/PIH Tuberculose: Guide pratique, Annexe 13 'Posologies journalieres des antituberculeux avec les associations a doses "
           "fixes', 13.1 Schemas therapeutiques conventionnels, French online viewport page (drafter round 13)",
           U["msffr"],
           "Headings '13.1 Schémas thérapeutiques conventionnels pour la TB pharmacosensible', 'Phase intensive', 'Phase "
           "d'entretien'. Intensive (paediatric HZR 50/150/75 and E 100; adult E 400, H 100, EHZR 275/75/400/150): 4-7 kg 1 HZR + "
           "1 E; 8-11 kg 2 + 2; 12-13 kg 3 HZR + 2 E; 14-15 kg 3 HZR + 3 E; 16-17 kg 4 HZR + 3 E; 18-22 kg 4 HZR + 1 adult E 400; "
           "23-29 kg 1 adult H + 2 EHZR; 30-34 kg 2 EHZR. Continuation (paediatric HR 50/75, adult HR 75/150): 4-7 kg 1 "
           "paediatric; 8-11 kg 2 paediatric; 12-14 kg 3 paediatric; 15-21 kg 2 adult; 22-29 kg 3 adult; 30-34 kg 2 adult. "
           "'Remarque': ethambutol not given to all children. Fetch tool flagged: intensive 12-13 vs continuation 12-14 bands "
           "do not line up; 18-22 kg switches to adult E 400 (not explained). [fetch-tool SUMMARY of the table, not verbatim "
           "cells; agrees with the English PDF read]", tier=1, stored="2026-10-24")
WHEN_C = ("any age, MSF/PIH Appendix 13 weight band (no age limit printed); ethambutol where used - MSF/PIH: 'ethambutol is not "
          "routinely given to all children'")
WHEN_CC = "any age, MSF/PIH Appendix 13 weight band (no age limit printed)"
DUR_I = "Intensive phase: first 2 months (MSF/PIH Table 9.1)."
Q_I = ("MSF/PIH Appendix 13.1 intensive phase row %s (English PDF; columns HZR 50/150/75 | E 100 | E 400 | H 100 | EHZR "
       "275/75/400/150); French online page row %s agrees%s [fetch-tool excerpts; column mapping by cell order]")
Q_C = ("MSF/PIH Appendix 13.1 continuation (HR) row '15-21 − 2 tab' (English PDF; columns paediatric HR 50/75 | adult HR "
       "75/150) = 2 adult HR 75/150 tablets; French online page '15-21 kg: 2 adult' agrees [fetch-tool excerpts]")


def alt_i(row, lo, hi, hzr, e_txt, label_e, extra=""):
    return ALT("Intensive phase - MSF/PIH Appendix 13 (%s kg row): %d HZR + %s" % (row, hzr, label_e), WHEN_C, U["msfpdf"],
               Q_I % ("'%s'" % {"12-13": "12-13 3 tab 2 tab − − −", "16-17": "16-17 4 tab 3 tab − − −",
                                 "18-22": "18-22 4 tab − 1 tab − −"}[row],
                      {"12-13": "12-13 kg 3 HZR + 2 E", "16-17": "16-17 kg 4 HZR + 3 E",
                       "18-22": "18-22 kg 4 HZR + 1 adult E 400"}[row], extra),
               fixed_dose="%d to under %d kg: %d dispersible HZR 50/150/75 tablets + %s once daily, intensive phase (MSF/PIH "
                          "Appendix 13, %s kg row)." % (lo, hi, hzr, e_txt, row),
               frequency="once daily", duration=DUR_I, min_weight_kg=lo, max_weight_kg=hi)


def alt_c(lo, hi):
    return ALT("Continuation phase - MSF/PIH Appendix 13 (15-21 kg row): 2 adult HR 75/150 tablets", WHEN_CC, U["msfpdf"], Q_C,
               fixed_dose="%d to under %d kg: 2 adult HR 75/150 tablets once daily, continuation phase (MSF/PIH Appendix 13, "
                          "15-21 kg row)." % (lo, hi), frequency="once daily", min_weight_kg=lo, max_weight_kg=hi)


EDGE = ("Band edges (drafter choice, same rule as round 12's '23-29' = 23 to under 30 kg): MSF/PIH prints whole-kg bands with no "
        "decimals; '12-13' = 12 to under 14, '14-15' = 14 to under 16, '16-17' = 16 to under 18, '18-22' = 18 to under 23 (next row "
        "starts 23), '12-14' = 12 to under 15, '15-21' = 15 to under 22 kg. A design of experiment would not help: this is a "
        "reading of printed bands, not a tuned number.")
LETTERS = ("inference (letter order): MSF/PIH 'HZR 50/150/75 mg' = isoniazid 50, pyrazinamide 150, rifampicin 75 mg - the same "
           "tablet as this entry's 'H50/R75/Z150' (same mg per drug, different letter order; as already noted for CID's RHZ label).")
MNOTE13 = ("Drafter round 13 2026-12-24: MSF/PIH Appendix 13 child rows read twice: English PDF (offset 393000, raw rows with "
           "dashes) and French online page (fetch-tool summary of the table). Both agree on every row used. MSF/PIH is one "
           "publisher (PDF and online pages = one source); Trials 2018 and CID 2021 are one trial group: so where MSF/PIH agrees "
           "with the main dose there are two independent publishers for that band, but the entry stays Provisional (status = "
           "weakest critical fact; other bands and the continuation phase disagree).")

ITEM3 = [
 {"id": "hrz_fdc_tb_child_12to15_9kg", "append": {
   "alternative_doses": [
     alt_i("12-13", 12, 14, 3, "2 ethambutol (E) 100 mg tablets", "2 ethambutol 100 mg tablets"),
     alt_c(15, 16)],
   "disagreements": [
     "12 to under 14 kg, intensive phase (include-all): Trials 2018 / CID 2021 (live main dose) print 3 dispersible HRZ + 3 "
     "ethambutol 100 mg tablets; MSF/PIH Appendix 13 '12-13' row prints 3 HZR + 2 ethambutol 100 mg. Same HRZ count, one "
     "ethambutol 100 mg tablet fewer in MSF/PIH. Both kept, neither ranked (a tablet count, not a limit)." + W13,
     "15 to under 16 kg, continuation phase (include-all): Trials 2018 / CID 2021 (live main dose) print 3 dispersible H50/R75 "
     "tablets; MSF/PIH Appendix 13 '15-21' row prints 2 ADULT HR 75/150 tablets (paediatric cell a dash). Different tablet "
     "and count; both kept, neither ranked." + W13],
   "warnings": [
     "MSF/PIH Appendix 13 agrees with the main dose at 14 to under 16 kg intensive phase ('14-15' row: 3 HZR + 3 ethambutol "
     "100 mg) and at 12 to under 15 kg continuation phase ('12-14' row: 3 paediatric HR 50/75). It differs at 12-13 kg "
     "intensive (2 ethambutol, not 3) and at 15 kg continuation (2 adult HR 75/150) - see the alternatives." + W13,
     "MSF/PIH intensive and continuation bands do not line up (12-13/14-15 vs 12-14/15-21); pick the row by phase." + W13],
   "sources": [S_PDF, S_FR],
   "field_notes": [MNOTE13, EDGE, LETTERS,
     "Drafter round 13: the 12-13 kg intensive row was not in the task list (14-15, 16-17, 18-22, 15-21) but was read on both "
     "pages and differs from the main dose, so it is added (owner rule: include all sourced figures). The 14-15 and 12-14 "
     "rows agree and are recorded as a warning, not as duplicate alternatives.",
     "Writer arithmetic (not printed), 15 kg continuation: 2 adult HR 75/150 = isoniazid 150 mg + rifampicin 300 mg; main 3 "
     "H50/R75 = isoniazid 150 mg + rifampicin 225 mg. Vetters may strip.",
     "Drafter round 13: status stays Provisional."]}},
 {"id": "hrz_fdc_tb_child_16to24_9kg", "append": {
   "alternative_doses": [
     alt_i("16-17", 16, 18, 4, "3 ethambutol (E) 100 mg tablets", "3 ethambutol 100 mg tablets"),
     alt_i("18-22", 18, 23, 4, "1 ethambutol (E) 400 mg tablet (adult formulation)", "1 ethambutol 400 mg tablet",
           extra="; English PDF worked example: 'A child weighing 20 kg takes 4 tablets of HZR (50 mg/150 mg/75 mg) + 1 tablet "
                 "of E (400 mg) once daily.'"),
     alt_c(16, 22)],
   "disagreements": [
     "16 to under 18 kg, intensive phase (include-all): Trials 2018 / CID 2021 (live main dose) print 4 dispersible HRZ + 4 "
     "ethambutol 100 mg; MSF/PIH Appendix 13 '16-17' row prints 4 HZR + 3 ethambutol 100 mg. Same HRZ count, one ethambutol "
     "100 mg tablet fewer in MSF/PIH. Both kept, neither ranked." + W13,
     "18 to under 23 kg, intensive phase (include-all): Trials 2018 / CID 2021 print 4 HRZ + 4 ethambutol 100 mg; MSF/PIH "
     "'18-22' row (and its 20 kg worked example) prints 4 HZR + 1 ethambutol 400 mg (adult formulation). Same HRZ count, "
     "different ethambutol tablet. inference (arithmetic on printed strengths): 4 x 100 mg and 1 x 400 mg are the same "
     "ethambutol amount. Both kept, neither ranked." + W13,
     "16 to under 22 kg, continuation phase (include-all): Trials 2018 / CID 2021 print 4 dispersible H50/R75; MSF/PIH '15-21' "
     "row prints 2 ADULT HR 75/150 tablets (paediatric cell a dash). Different tablet and count; both kept, neither ranked." + W13],
   "warnings": [
     "MSF/PIH Appendix 13 rows inside 16 to under 25 kg (round 13, include-all): intensive 16-17 kg 4 HZR + 3 E 100; 18-22 kg 4 "
     "HZR + 1 E 400; 23-29 kg 2 adult EHZR + 1 H 100 (round 12); continuation 15-21 kg 2 adult HR 75/150; 22-29 kg 3 adult HR "
     "75/150 (round 12). The earlier line 'MSF/PIH child dispersible table (garbled fetch read ...)' is superseded by these "
     "clean reads; kept for history." + W13,
     "MSF/PIH intensive and continuation bands do not line up (16-17/18-22/23-29 vs 15-21/22-29); pick the row by phase." + W13],
   "sources": [S_PDF, S_FR],
   "field_notes": [MNOTE13, EDGE, LETTERS,
     "Drafter round 13: closes the round-12 note 'Read but NOT patched this round ... next round should add them as "
     "include-all alternatives' (16-17, 18-22, 15-21 rows now added).",
     "Writer arithmetic (not printed), continuation 16-21 kg: 2 adult HR 75/150 = isoniazid 150 mg + rifampicin 300 mg; main 4 "
     "H50/R75 = isoniazid 200 mg + rifampicin 300 mg. Vetters may strip.",
     "Drafter round 13: status stays Provisional."]}},
]

for p in ITEM1:
    if p["id"] in ITEM2_IDS:
        p["append"]["field_notes"].append(GAP2)

PATCH = {
 "title": "Proposed patch to live tools/data/drug_doses.json from round 13 drafter (2026-12-24). NOT applied. Apply only after both round 13 vets.",
 "how_to_apply": ("Find each live entry by id. 'set': replace the scalar field. 'set_items': for each item, check that "
                  "entry[field][index] matches 'expect' (string equal, or every key in the expect dict equal), then either "
                  "replace the string with 'replace' or set each key in 'set' on that list item. 'append': add each list item "
                  "to the named list field. Nothing is removed; no new entries. round13 is the first round that edits live "
                  "list items in place: every edited item's old value is archived in an appended field note."),
 "patches": ITEM1 + ITEM3,
}


# ================================================================== apply + validate (never writes the live table)
def _same(a, b):
    """Type-strict equality (merge fix B4, vetter B round 13): False != 0, 1 != 1.0, None only equals None."""
    return json.dumps(a, sort_keys=True) == json.dumps(b, sort_keys=True)


def apply_patch(live_t, patch):
    """Apply the patch to a deep copy. Hardened at merge (vetter B round 13, B1-B5): an index must be a real
    int with 0 <= index < len (B1); a dict edit never writes a key that is not in 'expect' (B2); every scalar
    'set' needs a matching 'set_expect' (B3); all comparisons are type-strict (B4); on ANY error the copy is
    discarded and None is returned with the errors, so a partly applied copy can never be used (B5)."""
    tmp = copy.deepcopy(live_t)
    ids = {e["id"]: e for e in tmp["entries"]}
    errs = []
    for p in patch["patches"]:
        if p["id"] not in ids:
            errs.append("patch id not live: %s" % p["id"]); continue
        if p.get("archive_and_remove"):
            errs.append("round 13 removes nothing: %s" % p["id"]); continue
        e = ids[p["id"]]
        for k, v in p.get("set", {}).items():
            if isinstance(e.get(k), (list, dict)):
                errs.append("%s: 'set' on list/dict field %s (use set_items)" % (p["id"], k)); continue
            if k not in p.get("set_expect", {}) or not _same(e.get(k, "<absent>"), p["set_expect"][k]):
                errs.append("%s: set %s: set_expect missing or does not match live" % (p["id"], k)); continue
            e[k] = v
        for si in p.get("set_items", []):
            lst, i = e.get(si.get("field")), si.get("index")
            if not isinstance(lst, list) or type(i) is not int or not 0 <= i < len(lst):
                errs.append("%s: set_items %s[%r] missing or bad index" % (p["id"], si.get("field"), i)); continue
            item, exp = lst[i], si.get("expect")
            if isinstance(exp, str):
                if not isinstance(item, str) or item != exp or "replace" not in si or "set" in si:
                    errs.append("%s: set_items %s[%d] expect mismatch" % (p["id"], si["field"], i)); continue
                lst[i] = si["replace"]
            elif isinstance(exp, dict):
                if (not isinstance(item, dict) or "set" not in si or "replace" in si
                        or any(not _same(item.get(k, "<missing>"), v) for k, v in exp.items())):
                    errs.append("%s: set_items %s[%d] expect mismatch" % (p["id"], si["field"], i)); continue
                if set(si["set"]) - set(exp):
                    errs.append("%s: set_items %s[%d] sets keys not in expect" % (p["id"], si["field"], i)); continue
                for k, v in si["set"].items():
                    item[k] = v
            else:
                errs.append("%s: set_items %s[%d] expect must be a string or dict" % (p["id"], si["field"], i)); continue
        for k, v in p.get("append", {}).items():
            if not isinstance(e.setdefault(k, []), list):
                errs.append("%s: append to non-list %s" % (p["id"], k)); continue
            e[k] += copy.deepcopy(v)
    if errs:
        return None, errs
    return tmp, errs


def _fmt(v):
    s = json.dumps(v, ensure_ascii=False)
    return s if len(s) <= 90 else s[:60] + " ... " + s[-25:]


def diff_live(live_t, tmp, patch):
    """Every live value that changed (excluding appended items), as (id, path, old, new)."""
    out = []
    pids = {p["id"] for p in patch["patches"]}
    T = {e["id"]: e for e in tmp["entries"]}
    for old in live_t["entries"]:
        new = T.get(old["id"])
        if new is None:
            out.append((old["id"], "<entry>", "present", "MISSING")); continue
        if old["id"] not in pids:
            if new != old:
                out.append((old["id"], "<entry>", "unpatched entry changed", "!"))
            continue
        for k in set(old) | set(new):
            ov, nv = old.get(k, "<absent>"), new.get(k, "<absent>")
            if isinstance(ov, list) and isinstance(nv, list):
                if len(nv) < len(ov):
                    out.append((old["id"], k, "len %d" % len(ov), "len %d" % len(nv)))
                for i, oi in enumerate(ov[:len(nv)]):
                    ni = nv[i]
                    if oi == ni:
                        continue
                    if isinstance(oi, dict) and isinstance(ni, dict):
                        for kk in sorted(set(oi) | set(ni)):
                            if oi.get(kk, "<absent>") != ni.get(kk, "<absent>"):
                                out.append((old["id"], "%s[%d].%s" % (k, i, kk), oi.get(kk, "<absent>"), ni.get(kk, "<absent>")))
                    else:
                        out.append((old["id"], "%s[%d]" % (k, i), oi, ni))
            elif ov != nv and not (ov == "<absent>" and isinstance(nv, list)):
                out.append((old["id"], k, ov, nv))
    return out


def declared(patch):
    s = set()
    for p in patch["patches"]:
        for k in p.get("set", {}):
            s.add((p["id"], k))
        for si in p.get("set_items", []):
            if isinstance(si["expect"], str):
                s.add((p["id"], "%s[%d]" % (si["field"], si["index"])))
            else:
                for k in si["set"]:
                    s.add((p["id"], "%s[%d].%s" % (si["field"], si["index"], k)))
    return s


def check(live_t, patch):
    sys.path.insert(0, TOOLS)
    from homestead_tools.test_structure import validate
    tmp, errs = apply_patch(live_t, patch)
    if tmp is None:  # B5: never validate, diff or use a partly applied copy
        return errs, None, []
    errs += validate(tmp, allow_test=False)
    ids = [p["id"] for p in patch["patches"]]
    errs += ["duplicate patch id %s" % i for i in set(ids) if ids.count(i) > 1]
    L = {e["id"]: e for e in live_t["entries"]}
    for p in patch["patches"]:
        for s in p.get("append", {}).get("sources", []):
            if s["date"] != D:
                errs.append("%s: new source date not %s" % (p["id"], D))
        urls = {s["url"] for s in p.get("append", {}).get("sources", [])} | {s["url"] for s in L[p["id"]]["sources"]}
        for a in p.get("append", {}).get("alternative_doses", []):
            if a["source_url"] not in urls:
                errs.append("%s: alternative source_url not among the entry's sources: %s" % (p["id"], a["source_url"]))
        if L[p["id"]]["status"] != "Provisional":
            errs.append("%s: live status not Provisional" % p["id"])
    if len(tmp["entries"]) != len(live_t["entries"]):
        errs.append("entry count changed")
    changes = diff_live(live_t, tmp, patch)
    got = {(i, path) for i, path, _, _ in changes}
    want = declared(patch)
    if got != want:
        errs.append("live changes differ from declared set/set_items: extra %s missing %s" % (sorted(got - want), sorted(want - got)))
    return errs, tmp, changes


SMOKE = [  # (medicine, age, weight, indication)
 ("HRZE fixed-dose combination", 15, 27, "hrze_fdc_tb_intensive_25to29kg"),
 ("HRZE fixed-dose combination", 19.995, 27, "hrze_fdc_tb_intensive_25to29kg"),
 ("HRZE fixed-dose combination", 20, 27, "hrze_fdc_tb_intensive_25to29kg"),
 ("HRZE fixed-dose combination", 40, 27, "tuberculosis intensive phase fixed-dose combination"),
 ("HR fixed-dose combination", 15, 27, "hr_fdc_tb_continuation_25to29kg"),
 ("HR fixed-dose combination", 40, 27, "hr_fdc_tb_continuation_25to29kg"),
 ("HRZE fixed-dose combination", 15, 32, "hrze_fdc_tb_intensive_30to34kg"),
 ("HRZE fixed-dose combination", 40, 32, "hrze_fdc_tb_intensive_30to34kg"),
 ("HR fixed-dose combination", 15, 32, "hr_fdc_tb_continuation_30to34kg"),
 ("HR fixed-dose combination", 40, 32, "hr_fdc_tb_continuation_30to34kg"),
 ("HRZ child fixed-dose combination", 4, 13, "hrz_fdc_tb_child_12to15_9kg"),
 ("HRZ child fixed-dose combination", 4, 15, "hrz_fdc_tb_child_12to15_9kg"),
 ("HRZ child fixed-dose combination", 5, 17, "hrz_fdc_tb_child_16to24_9kg"),
 ("HRZ child fixed-dose combination", 6, 20, "hrz_fdc_tb_child_16to24_9kg"),
 ("HRZ child fixed-dose combination", 7, 24, "hrz_fdc_tb_child_16to24_9kg"),
]


def smoke(tmp):
    with tempfile.TemporaryDirectory() as d:
        json.dump(tmp, open(os.path.join(d, "drug_doses.json"), "w"), ensure_ascii=False)
        code = ("import json,sys; sys.path.insert(0, %r)\nfrom homestead_tools.calc_safety import drug_dose\n"
                "for m,a,w,i in json.loads(sys.argv[1]):\n"
                "    r = drug_dose(m, a, w, indication=i)\n"
                "    keep = {}\n"
                "    if 'use_instead' in r: keep['use_instead'] = [x['id'] for x in r['use_instead']]\n"
                "    if 'doses' in r: keep['doses'] = [x.get('label') for x in r['doses']]\n"
                "    keep.update({k: r.get(k) for k in ('id','main_dose_withheld','error','fixed_dose') if r.get(k) is not None})\n"
                "    alts = [(x.get('label')[:48], x.get('applies')) for x in (r.get('other_doses') or []) if isinstance(x, dict)]\n"
                "    print(a, w, repr(i)[:44], '->', json.dumps(keep, ensure_ascii=False)[:300], '| alts:', alts)\n") % TOOLS
        env = dict(os.environ, HOMESTEAD_TOOLDATA=d)
        p = subprocess.run([sys.executable, "-c", code, json.dumps(SMOKE)], env=env, capture_output=True, text=True)
        print(p.stdout + p.stderr)


if __name__ == "__main__":
    h0 = hashlib.sha256(open(LIVE_PATH, "rb").read()).hexdigest()
    if "--validate-only" in sys.argv:
        patch = json.load(open(OUT_PATH, encoding="utf-8"))
    else:
        patch = PATCH
        json.dump(PATCH, open(OUT_PATH, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
        print("wrote", OUT_PATH)
    errs, tmp, changes = check(LIVE, patch)
    print("%d patches; validate() on live+round13 temp copy: %s" % (len(patch["patches"]), "no errors" if not errs else "%d errors" % len(errs)))
    for m in errs:
        print("  ", m)
    print("LIVE FIELDS THAT CHANGE (old -> new), %d:" % len(changes))
    for i, path, o, n in changes:
        print("  %s  %s: %s -> %s" % (i, path, _fmt(o), _fmt(n)))
    na = sum(len(v) for p in patch["patches"] for v in p.get("append", {}).values())
    print("appended list items: %d (no live item removed)" % na)
    if tmp is not None:
        smoke(tmp)
    assert hashlib.sha256(open(LIVE_PATH, "rb").read()).hexdigest() == h0, "live table changed!"
    print("live drug_doses.json NOT written (hash unchanged %s)." % h0[:16])
    sys.exit(1 if errs else 0)
