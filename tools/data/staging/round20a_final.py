"""Round 20a MERGER: build round20a_final_patch.json = round20a_draft.json + the lead's rulings on the two vets
(MED_VET_20a_A.md, MED_VET_20a_B.md). Written 2026-12-24 by the round-20a merger. No web: every quote below is
copied from the draft or from the two vet files. Writes ONLY round20a_final_patch.json.

  python3 round20a_final.py          # write round20a_final_patch.json
  python3 round20a_final.py --check  # exit 1 if the stored final patch differs from this build
"""
import copy, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DRAFT_PATH = os.path.join(HERE, "round20a_draft.json")
FINAL_PATH = os.path.join(HERE, "round20a_final_patch.json")
M = " (merger round 20a, 2026-12-24, lead ruling %s)"
UNV = " [unverified: not found on re-read]"
EXPOSED_Q = "If the EXPOSED person already tested HIV positive, this is not PEP: get help."

PEP_INDICATION_BASE = ("HIV post-exposure prophylaxis (HIV PEP for 28 days after rape or sexual assault or other "
                       "exposure such as a source partner who is HIV positive; only within 72 hours of exposure)")
SICK_BASE = ("steroid sick-day rules (unwell with a fever or high temperature or mild vomiting or diarrhoea or diarrhea "
             "or physical injury or severe shock while on regular daily prednisolone; usual daily dose less than 10 mg "
             "or under 10 mg)")

# UHS leaflet lines read verbatim by BOTH vetters (MED_VET_20a_A.md section 1; MED_VET_20a_B.md 'Sources re-opened')
UHS_APPLIES = ("UHS NHS leaflet: the sick-day table applies to: \"A fever (a high temperature of 38°C or more)\"; "
               "\"Mild vomiting or diarrhoea\"; \"Physical injury or severe shock (for example, a bereavement or "
               "traffic accident)\".")
UHS_COLD = ("UHS NHS leaflet: \"Mild illness (for example, a cold) without a fever: Continue taking your usual steroid "
            "dose.\" - NO dose increase for a cold or mild illness without a fever.")
UHS_10UP = ("Different row, not this entry's dose: UHS 'prednisolone 10mg and above': \"Split your usual daily dose into "
            "two equal doses\" (cell continues past the fetch tool's quote limit; read by vetters A and B). No entry "
            "holds it: GAP.")


def _e(final, eid):
    return next(n for n in final["new_entries"] if n["id"] == eid)


def _p(final, eid):
    return next(p for p in final["patches"] if p["id"] == eid)


def build(draft):
    f = copy.deepcopy(draft)
    f["title"] = draft["title"] + " FINAL: lead rulings 1-12 on vets A and B applied by the merger (2026-12-24)."

    # ---- rulings 1, 2, 10, 11: HIV PEP (both entries)
    for eid in ("tenofovir_lamivudine_hiv_pep", "dolutegravir_hiv_pep"):
        n = _e(f, eid)
        tail = n["indication"].split(":", 1)[1]
        n["indication"] = PEP_INDICATION_BASE + ":" + tail
        cc = n["confirm_condition"]
        # ruling 1: 'positive' removed (vet A F1 / vet B L1, L2); ART / living with HIV / already has HIV kept as
        # single words, because the calculator matches excluded words one word at a time
        cc["excluded_if_any_word"] = ["treatment", "treat", "treating", "prep", "art", "living", "already"]
        cc["requires_any_word"] = cc["requires_any_word"] + ["source", "partner"]
        cc["question"] = cc["question"] + " " + EXPOSED_Q
        n["warnings"].append(EXPOSED_Q + " (exposure of the person being given PEP, not of the source)" + M % 1)
        n["field_notes"].append(
            "[merger round 20a 2026-12-24] Lead ruling 1 (vet A F1, vet B L1/L2): 'positive' removed from "
            "excluded_if_any_word - a source partner who is HIV positive is a PEP case. The confirm question and a "
            "warning now say: '" + EXPOSED_Q + "' The words 'source' and 'partner' were added to the main use and to "
            "requires_any_word (merger choice) so 'source partner HIV positive, within 72 hours' reaches the dose. "
            "Excluded words: treatment, treat, treating, prep, art, living, already (the calculator matches one "
            "word at a time, so 'living with HIV' and 'already has HIV' are held by 'living' and 'already').")
        n["field_notes"].append(
            "[merger round 20a 2026-12-24] Lead ruling 2 (vet B L4): the main use now carries '28 days' (the course "
            "length all three sources print) so the confirm keyword 'within 3 days' can match a call such as 'HIV "
            "PEP, within 3 days'. A call with words not in the main use (e.g. '3 days ago') still gets no match.")
    tl = _e(f, "tenofovir_lamivudine_hiv_pep")
    # ruling 10 (vet A F6): footnote printed under the lamivudine cell
    tl["warnings"].append("WHO CMR 2020 Annex 9 footnote to lamivudine: \"Or emtricitabine.\" - lamivudine may be "
                          "replaced by emtricitabine; no emtricitabine strength was read, so none is held here (GAP)."
                          + M % 10)
    tl["sources"][0]["quote"] += (" [merger 2026-12-24: vetters A and B re-read the row; the drug names \"Lamivudine "
                                  "+ tenofovir\" are printed (vet A: 'Lamivudine[24] + tenofovir', footnote 24 'Or "
                                  "emtricitabine.'), so the drafter's name-from-summary caveat is cleared.]")
    tl["field_notes"][0] = tl["field_notes"][0].replace(
        "but the CMR row's drug names come from the fetch-tool summary, the MSF document",
        "(row drug names 'Lamivudine + tenofovir' printed - confirmed by vetters A and B), the MSF document")
    # ruling 11 (vet A boundary, vet B L3)
    tl["field_notes"].append(
        "[merger round 20a 2026-12-24] Lead ruling 11: exactly 10 years / 30 kg is kept INCLUSIVE (gets the dose). "
        "The page says 'over 10 years (over 30 kg)'; inclusive minimums are a calculator convention (writer "
        "adaptation). Making it exclusive would need a number not read on any page.")
    # ruling 7 (vet A F3, vet B L5)
    dt = _e(f, "dolutegravir_hiv_pep")
    dt["fixed_dose"] = ("Never alone: only with a two-drug backbone; no backbone dose is held for under 30 kg or under "
                        "10 y (GAP, get help). " + dt["fixed_dose"])
    assert any("not drafted - GAP, get help" in w for w in dt["warnings"])  # 20-29.9 kg backbone GAP kept
    dt["field_notes"].append("[merger round 20a 2026-12-24] Lead ruling 7 (vet A F3, vet B L5): fixed_dose starts "
                             "'Never alone: ...'; the 20 to 30 kg backbone GAP warning is kept. 'from 20 kg' is "
                             "inclusive as printed.")

    # ---- ruling 10 (vet A F7): Engerix-B alternate schedules, text only
    eng_alt = ("Engerix-B label Table 2 alternate schedules (read by vetter A only, 2026-12-24; text only, not "
               "computed; neither ranked against the main 0-1-6 schedule): infants of HBsAg+ mothers 0.5 mL 0-1-2-12 "
               "months; birth-10 y 0.5 mL 0-1-2-12; 5-10 y 0.5 mL 0-12-24; 11-16 y 0.5 mL 0-12-24; 11-19 y 1 mL 0-1-6 "
               "and 0-1-2-12; 20+ 1 mL 0-1-2-12; hemodialysis 2 mL x4.")
    for eid in ("hepatitis_b_vaccine_under20", "hepatitis_b_vaccine_20plus"):
        n = _e(f, eid)
        n["warnings"].append(eng_alt + M % 10)
        n["sources"][0]["quote"] += (" [merger 2026-12-24: vetter A re-read the age groups of the alternate "
                                     "schedules - see the warning 'Engerix-B label Table 2 alternate schedules'.]")
    _e(f, "hepatitis_b_vaccine_under20")["warnings"].append(
        "Label option for 11 through 19 years: 1 mL on 0, 1, 6 months (vetter A read) differs from this entry's "
        "0.5 mL main for the same ages - both shown, not ranked; the 0.5 mL main stays." + M % 10)

    # ---- rulings 3, 4, 5, 6: prednisolone sick day
    pr = _e(f, "prednisolone_sick_day_under10mg")
    pr["indication"] = SICK_BASE + ": adult; e.g. carries a steroid card"
    cc = pr["confirm_condition"]
    cc["keywords"] = ["less than 10 mg", "less than 10mg", "under 10 mg", "under 10mg", "below 10 mg"]
    cc["requires_any_word"] = ["fever", "temperature", "vomiting", "diarrhoea", "diarrhea", "injury", "shock"]
    cc["question"] = (
        "STEROID SICK-DAY RULE for someone on REGULAR daily prednisolone. UHS NHS leaflet (Oct 2025): 'Increase your "
        "steroid dose as per the steroid dosage guidance in the table below until you feel better.' " + UHS_APPLIES +
        " " + UHS_COLD + " This entry holds ONLY the table row 'Less than 10mg' (usual daily prednisolone dose). "
        "Is there a fever, vomiting or diarrhoea, or physical injury or severe shock, AND is the usual daily "
        "prednisolone dose less than 10 mg? If yes, call again with e.g. 'steroid sick day, fever, usual dose less "
        "than 10 mg' (or 'under 10 mg') in the indication (or the entry id). If it is only a cold or a mild illness "
        "without a fever: no increase, continue the usual dose. Rows for 10 mg or more, hydrocortisone and "
        "dexamethasone are not held here: use the person's own steroid plan or get help. An existing steroid "
        "management plan from the person's doctor comes first.")
    pr["fixed_dose"] = ("Usual prednisolone dose less than 10 mg a day (UHS row 'Less than 10mg'), with a fever, mild "
                        "vomiting or diarrhoea, or physical injury or severe shock: 'Take 5mg twice daily (morning and "
                        "evening).' until better, then back to the usual dose (UHS NHS leaflet). Vomited or diarrhoea "
                        "within 30 minutes of a dose: take another dose straight away. A cold or mild illness without "
                        "a fever: no increase - usual dose.")
    pr["warnings"] = [UHS_APPLIES + M % 3, UHS_COLD + M % 3] + pr["warnings"]
    for i, w in enumerate(pr["warnings"]):
        if w.startswith("Vomiting or diarrhoea within 30 minutes"):
            pr["warnings"][i] = w + (" [the 30-minute trigger was re-read by vetters A and B; the 'another dose "
                                     "straight away' sentence is the drafter's read only - vetter A did not see it, "
                                     "vetter B got a paraphrase]")
        if w.startswith("Steroid emergency card for regular oral steroids"):
            pr["warnings"][i] = w.replace("Steroid emergency card for", "Steroid card (UHS 'emergency card') for")
        if w.startswith("Adrenal crisis signs"):
            pr["warnings"][i] = ("Adrenal crisis signs: dizziness or light-headedness, confusion or drowsiness, low "
                                 "blood pressure; usually treated with steroid injections (usually hydrocortisone) "
                                 "(UHS NHS). Adrenal-crisis injection dose: GAP - the leaflet prints no injection "
                                 "dose and no table entry holds one. hydrocortisone_severe_allergic_adult is a "
                                 "DIFFERENT USE (severe allergy), not an adrenal-crisis dose." + M % 5)
        if w.startswith("Usual dose 10 mg or more"):
            pr["warnings"][i] = ("Hydrocortisone or dexamethasone users: their rows were read by vetter A only - not "
                                 "held here (GAP). Usual prednisolone dose 10 mg or more: see the warning 'Different row, not this entry's dose'.")
    pr["warnings"].append(UHS_10UP + " (merger round 20a, 2026-12-24; vet A F8 optional, vet B L6)")
    pr["seek_help"].append("Adrenal crisis needs an injection dose that no entry holds (GAP): get emergency help."
                           + M % 5)
    pr["sources"][0]["quote"] += (
        " [merger 2026-12-24: vetters A and B re-read the table. Row label is \"Less than 10mg\". The illness list "
        "and the cold line were read verbatim by both: " + UHS_APPLIES[len("UHS NHS leaflet: "):] + " " +
        UHS_COLD[len("UHS NHS leaflet: "):].split(" - ")[0] + " Other row read by both: \"10mg and above\": \"Split "
        "your usual daily dose into two equal doses\". The leaflet names no age.]")
    pr["field_notes"][0] = pr["field_notes"][0].replace(
        "The row label 'under 10mg' was given by the fetch tool beside the verbatim cell; vetters must re-open and "
        "read the table, and add the other rows if verbatim.",
        "Row label re-read by vetters A and B: 'Less than 10mg'.")
    pr["field_notes"].append(
        "[merger round 20a 2026-12-24] Lead rulings 3-5 (vet A F2/F9, vet B M1/M2/L6/L7): the dose now needs a "
        "fever/temperature, vomiting, diarrhoea, injury or shock word (sick, unwell, ill, illness and infection no "
        "longer confirm); the applies-when list and the cold line are in the question and the warnings; 'less "
        "than 10 mg' and 'under 10 mg' both confirm; 'steroid emergency card' left the main use (now 'carries a "
        "steroid card', after the colon), so 'emergency' and a bare 'prednisolone' no longer put this entry first; "
        "the hydrocortisone pointer is labelled a different use and the adrenal-crisis dose is a GAP.")
    pr["field_notes"].append(
        "[merger round 20a 2026-12-24] Lead ruling 6 (vet A F8): min_age 18 KEPT as a CHOSEN number (writer "
        "adaptation): the UHS sick-day table names no age, and no children's steroid sick-day source was opened. "
        "Under 18 the answer is 'get help'. Not a design-of-experiment number (a source gap). Next round: open a "
        "children's sick-day source.")

    # ---- ruling 8 (vet A F4): tetanus CMR intervals not found on re-read
    tp = _p(f, "tetanus_vaccine_wound_7plus")["append"]
    ph = "second dose at 4 weeks, third dose at 6 months to 1 year"
    tp["warnings"][0] = tp["warnings"][0].replace(ph, ph + UNV)
    phd = "WHO CMR 2020 dose 2 at 4 weeks, dose 3 at 6 months to 1 year"
    assert phd in tp["disagreements"][0]
    tp["disagreements"][0] = tp["disagreements"][0].replace(phd, phd + UNV).replace(
        "All agree on dose 2 at about 4 weeks;", "All agree on dose 2 at about 4 weeks (the CMR figure is unverified);")
    tp["sources"][0]["quote"] = tp["sources"][0]["quote"].replace("\"" + ph + "\"", "\"" + ph + "\"" + UNV, 1)
    tp["field_notes"].append(
        "[merger round 20a 2026-12-24] Lead ruling 8 (vet A F4): vetter A did not find the CMR phrase '" + ph + "' "
        "on re-read (characters 100k-200k, tetanus section and Table 3.2); vetter B did not check it. Tagged "
        "unverified wherever it appears; kept (owner rule). The MSF 2014 vs live MSF guideline intervals stay a "
        "same-use disagreement, not ranked, MSF 2014 labelled as the older document.")

    # ---- ruling 9 (vet A F5, vet B L8): child amoxicillin MSF line, text only
    ap = _p(f, "amoxicillin_severe")["append"]
    alt = ap["alternative_doses"][0]
    assert alt["dose_mg_per_kg"] is None
    alt["when"] = ("pneumonia treated as outpatient (no indication to admit). AGE GROUP READ TWO WAYS (both kept): "
                   "vetter A 2026-12-24 read it under 'Children 6 months to 15 years, outpatient' (and the same "
                   "amount under 'Infants 1 to < 6 months' after admission); vetter B 2026-12-24 went by the page "
                   "title 'Pneumonia in children under 5 years of age'. Text only (no calculated amount), shown for "
                   "any age: check the age group on the page before use.")
    ap["field_notes"].append(
        "[merger round 20a 2026-12-24] Lead ruling 9: the MSF April 2026 line stays TEXT ONLY (not a computed "
        "alternative). Readings of its age group differ: vetter A 'Children 6 months to 15 years, outpatient'; "
        "vetter B page title 'under 5'. Both are recorded in the alternative's 'when'.")
    ap["disagreements"].append(
        "Live MSF alternative 'amoxicillin PO: 30 mg/kg 3 times daily for 5 days' (read 2026-12-17) was NOT found on "
        "the re-read of the same MSF page (vetter A 2026-12-24: 'not present on the page'; current page '40 to 45 "
        "mg/kg (max. 1 g) 2 times daily for 5 days'). The live line is kept (owner rule: never drop a sourced "
        "figure), noted as not found on re-read." + M % 9)
    return f


def main():
    draft = json.load(open(DRAFT_PATH, encoding="utf-8"))
    final = json.loads(json.dumps(build(draft), ensure_ascii=False))
    if "--check" in sys.argv:
        stored = json.load(open(FINAL_PATH, encoding="utf-8"))
        ok = stored == final
        print("stored final patch %s the build" % ("equals" if ok else "DIFFERS FROM"))
        return 0 if ok else 1
    json.dump(final, open(FINAL_PATH, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print("wrote", FINAL_PATH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
