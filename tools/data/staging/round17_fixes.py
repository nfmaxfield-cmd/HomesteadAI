"""Round 17 MERGER fixes (2026-12-24): round17_draft.json (drafter original, kept unchanged) -> round17_final_patch.json.

Applies the lead rulings and the vetter fixes (MED_VET_17_A.md commit 65451f6, MED_VET_17_B.md commit 2958842) with
the exact texts from the vet files. Live entries stay append-only (only the appended items in 'patches' are edited);
new entries are edited directly. No number is added that was not read on an opened page; no dose by inference.

  python3 round17_fixes.py           # write round17_final_patch.json
  python3 round17_fixes.py --check   # stored round17_final_patch.json must equal fixes(round17_draft.json)
"""
import copy, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DRAFT_P = os.path.join(HERE, "round17_draft.json")
FINAL_P = os.path.join(HERE, "round17_final_patch.json")
M = " (merger round 17, 2026-12-24)"
LR = "lead ruling 2026-12-24, overturnable by owner"

# ---- ruling 3 (A-F4): MSF NOT independent of WHO-PQ for the 3HR tablet counts
OLD_VER = ("MSF is a new publisher for this entry, so the tablet count now has two agreeing Tier 1 publishers (WHO-PQ, "
           "MSF), both opened. Candidate for Verified - status NOT changed here (append-only round); lead/vetters decide "
           "whether any other critical fact still rests on one publisher.")
NEW_VER = ("MSF is a different publisher from WHO-PQ but is NOT independent of WHO-PQ for these tablet counts (%s; "
           "vetter A F4): MSF's 3HR section is titled 'WHO-approved treatment regimens' and cites WHO 2024, so MSF "
           "restates WHO dosing. The agreement is recorded, but it does not count as two independent sources: NOT a "
           "candidate for Verified; status stays Provisional." % LR)

# ---- A-F5 / B-F5: WHO 2009 credit
STB_ADD = (" Vetter A round 17: no publisher/author named on the pages read; credit to WHO rests on 'the WHO "
           "recommendations for these medicines have been revised to be as follows'. Vetter B round 17: publisher WHO "
           "(Global Tuberculosis Programme, Global Drug Facility and Department of Essential Medicines and "
           "Pharmaceutical Policies) per the stoptb.org/node/15449 landing page (fetch-tool paraphrase); no author line "
           "in the PDF itself. The range was read in both forms, '(10 to 15 mg/kg/d)' (drafter re-read) and '(10 to 15 "
           "mg/kg/day)' (drafter first read, vetters A and B): same numbers." + M)
OLD_IND = "WHO is a publisher independent of MSF"
NEW_IND = "the recommendations are WHO's (as presented in the document), independent of MSF"

# ---- A-F3 / B-F6: CDC alternative label on the 5 new entries only
OLD_CDC = "CDC/NTCA 2020 and Canadian TB Standards 2022 (adults): 3HR mg/kg doses (separate drugs)"
NEW_CDC = "CDC/NTCA 2020 (adults and children) and Canadian TB Standards 2022 (adults): 3HR mg/kg doses (separate drugs)"
CDC_NOTE = ("CDC alternative label edited from the live copy by vetter A round 17: its text includes the CDC child row; "
            "Canada figures are adult-only. Applied on the 5 new entries only (live 3HR entries are append-only)." + M)

# ---- ruling 1 (A-F1 / B-F3): newborns 4 kg and over
U47 = "hr_fdc_tb_prevention_3hr_child_4to7_9kg"
U4 = "hr_fdc_tb_prevention_3hr_child_under4kg"
NB_INF = ("inference (lead ruling 2026-12-24): MSF Table 16.2 bands are weight-only and its <4 kg row explicitly covers "
          "neonates; refusing a 4.0 kg newborn while dosing a 3.9 kg one is inconsistent")
NB_NOTE = ("newborn_ok TRUE - %s. Vetter A F1 / vetter B F3: no row other than '< 4' mentions neonates or an age limit "
           "(vetter A fetch of node/1183), so a neonate weighing 4 kg or more is in the '4 to 7.9' row. Overturnable by "
           "owner. Differs from the live hrz_fdc_tb_child_* TREATMENT entries (newborn_ok false, writer choice there, "
           "different use). Different use, same count: live TREATMENT entry hrz_fdc_tb_child_4to7_9kg prints the same "
           "HR 50/75 count for this band (Trials 2018, WHO-based); prevention and treatment are not merged. Larger child "
           "bands (8 kg and up) keep newborn_ok false as drafted." % NB_INF + M)
NB_WARN = ("Newborns (under 1 month) weighing 4 kg to under 8 kg get this band's dose - %s. Under 4 kg use entry %s "
           "(2 ml/kg of the solution)." % (NB_INF, U4) + M)
U4_NOTE_ADD = (" Vetters A and B approved newborn_ok true on this entry; kept (%s)." % LR)

# ---- B-F1, A-F2 + B-F4, ruling 2 (A-F6 / B-F2) on the under-4 kg entry
B_F1 = ("Make the 10 ml solution ONLY from HR 50/75 dispersible tablets (MSF Table 16.2 column 'HR 50/75 mg disp. "
        "tablet', footnote (a)). Inference (vetter B round 17), resting on the printed 5 mg isoniazid / 7.5 mg "
        "rifampicin per ml and the printed tablet strengths: HR 75/150 tablets would not give the printed per-ml "
        "content, so 2 ml/kg would not give the printed dose. If no HR 50/75 tablet is available, this entry has no "
        "dose - get help.")
A_F2 = ("This dose IS weight-based: 2 ml of the solution per kg of body weight (MSF footnote (a): 'i.e. 2 ml/kg'; "
        "example 'for a neonate weighing 2.5 kg, administer 5 ml'). The calculator's 'Fixed dose (not weight-based)' "
        "label does not apply to the volume. (vetter A round 17) The calculator returns this as text only: the AI must "
        "multiply 2 ml × the child's weight in kg to get the volume, given once a day (MSF footnote (a); vetter B F4).")
B_F4_GAP = ("GAP: how long the made-up solution keeps, and whether leftover is discarded - MSF prints nothing on this "
            "(MSF 16.3.2 re-opened by vetter B round 17). Do not guess." + M)
GAP_NOTE = ("Tablets per 10 ml: the GAP is kept as drafted (%s; vetter A F6 / vetter B F2). An owner question is "
            "pending on whether labelled arithmetic from the printed numbers may be shown; until then no tablet count "
            "is written and no dose is added by inference." % LR + M)


def sub(s, old, new, where):
    assert s.count(old) == 1, (where, old[:40], s.count(old))
    return s.replace(old, new)


def fixes(draft):
    f = copy.deepcopy(draft)
    f["title"] = ("Round 17 medicine FINAL patch (2026-12-24): round17_draft.json + lead rulings + vetter A/B fixes "
                  "(round17_fixes.py). Append-only patches on 5 live entries + 5 new child 3HR entries.")
    P = {p["id"]: p for p in f["patches"]}
    n_ver = 0
    for pid in ("hr_fdc_tb_prevention_3hr_25to29kg", "hr_fdc_tb_prevention_3hr_30to34kg",
                "hr_fdc_tb_prevention_3hr_35to64kg"):
        fn = P[pid]["append"]["field_notes"]
        i = next(i for i, x in enumerate(fn) if OLD_VER in x)
        fn[i] = sub(fn[i], OLD_VER, NEW_VER, pid)
        n_ver += 1
    assert n_ver == 3
    iso = P["isoniazid_tb_child_under30kg"]["append"]
    assert len(iso["sources"]) == 1
    iso["sources"][0]["source"] += STB_ADD
    i = next(i for i, x in enumerate(iso["field_notes"]) if OLD_IND in x)
    iso["field_notes"][i] = sub(iso["field_notes"][i], OLD_IND, NEW_IND, "iso")

    N = {e["id"]: e for e in f["new_entries"]}
    assert len(N) == 5
    for e in N.values():
        alt = e["alternative_doses"]
        assert len(alt) == 1 and alt[0]["label"] == OLD_CDC, e["id"]
        alt[0]["label"] = NEW_CDC
        e["field_notes"].append(CDC_NOTE)

    e = N[U47]
    assert e["newborn_ok"] is False
    e["newborn_ok"] = True
    i = next(i for i, x in enumerate(e["field_notes"]) if x.startswith("newborn_ok false"))
    e["field_notes"][i] = NB_NOTE
    e["warnings"].append(NB_WARN)

    e = N[U4]
    assert e["newborn_ok"] is True
    i = next(i for i, x in enumerate(e["field_notes"]) if x.startswith("newborn_ok TRUE"))
    e["field_notes"][i] += U4_NOTE_ADD
    e["warnings"] += [B_F1, A_F2, B_F4_GAP]
    e["field_notes"].append(GAP_NOTE)
    assert "NOT printed (GAP)" in e["fixed_dose"]  # ruling 2: GAP kept, no tablet count
    return f


def build():
    return fixes(json.load(open(DRAFT_P, encoding="utf-8")))


if __name__ == "__main__":
    final = build()
    if "--check" in sys.argv:
        ok = json.load(open(FINAL_P, encoding="utf-8")) == json.loads(json.dumps(final, ensure_ascii=False))
        print("round17_final_patch.json %s fixes(round17_draft.json)" % ("equals" if ok else "DIFFERS FROM"))
        sys.exit(0 if ok else 1)
    json.dump(final, open(FINAL_P, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print("wrote", FINAL_P)
