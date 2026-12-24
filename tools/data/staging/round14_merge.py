"""Round 14 merge (2026-12-24): append-only live patches on the 9 adult TB tablet entries.

Reads round14_live_patch.json (drafter; must equal round14_build.PATCH), adds the FIX items from MED_VET_14_A.md
and MED_VET_14_B.md (append only; wording and numbers quoted by the vetters from opened pages), writes
round14_final_patch.json, validates it with the hardened round14_build.check (B1-B5 from round 13, B6-B8 from
vetter B round 14: only 'id'/'append' keys, 0 live fields changed, appended items match), then writes
tools/data/drug_doses.json. Backup: tools/data/drug_doses.before_14merge.json.

Items applied:
  A V1 (5 HRZE): field note, TB090 per-cell quotes and rulings.
  A V2-V4 + B M2 (25to29, 30to34, 35to39): ONE SHINE disagreement per entry (A's text, B's M2 credited; no duplicates).
  B M1 (5 HRZE): WHO-PQ TB070 part 4 (Lupin) as a second WHO-PQ source + same-publisher field note.
  B M4 (5 HRZE): band-edge support from the WHO-PQ HR sheets added to the drafter's EDGE14 note, labelled inference.
  B M5 (7 entries that carry it): supersede note for the stale "25 to under 30 kg: no tablet entry" text (old text kept).
  B M3 (4 HR): lead note on WHO-PQ HR sheets TB068/TB085 (not drafted; adults would be an inference).
Not done this round (lead): HR continuation alternatives from TB068/TB085.

  python3 round14_merge.py             # build final patch, validate, merge into the live table
  python3 round14_merge.py --no-merge  # build + validate only
"""
import json, os, sys, copy, hashlib

HERE = os.path.dirname(os.path.abspath(__file__))
LIVEP = os.path.join(HERE, "..", "drug_doses.json")
BACKUP = os.path.join(HERE, "..", "drug_doses.before_14merge.json")
os.environ.setdefault("ROUND14_BASE", BACKUP)  # the drafted PATCH is built against the pre-merge table
sys.path.insert(0, HERE)
import round14_build as rb  # noqa: E402  (module import builds rb.PATCH in memory only; writes nothing)

STAGED = os.path.join(HERE, "round14_live_patch.json")
FINAL = os.path.join(HERE, "round14_final_patch.json")
D = "2026-12-24"
HRZE = ["hrze_fdc_tb_intensive_25to29kg", "hrze_fdc_tb_intensive_30to34kg", "hrze_fdc_tb_intensive_35to39kg",
        "hrze_fdc_tb_intensive_40to54kg", "hrze_fdc_tb_intensive_55kg"]
HR = ["hr_fdc_tb_continuation_25to29kg", "hr_fdc_tb_continuation_30to34kg", "hr_fdc_tb_continuation_35to54kg",
      "hr_fdc_tb_continuation_55kg"]
EX = rb.EX

# ------------------------------------------------------------------ vetter A (MED_VET_14_A.md), verbatim
A_V1 = ("Vetter A round 14 (2026-12-24): WHO-PQ TB090 part 4 section 4.2 re-read in two fetches; per-cell quotes "
        "'25–29.9 kg' '2 tablets once daily', '30–34.9 kg' '3 tablets once daily', '35–64.9 kg' '4 tablets once daily', "
        "'65 kg and over' '5 tablets once daily'; intensive phase only; 'adults' appears only in the lead-in. Ruling: "
        "exactly 25 kg IS covered — the first row prints '25–29.9 kg' and the section says the tablet 'is not suitable "
        "for patients with a body weight below 25 kg' (vetter inference; resolves the drafter's open 'more than 25 kg' "
        "note). Band edges, Tier 1 (one publisher with WHO Table 5.7) and the letter-order inference (section 2: "
        "'Ethambutol hydrochloride/isoniazid/pyrazinamide/rifampicin 275mg/75mg/400mg/150mg') accepted.")
A_V2 = ("25 to under 30 kg, intensive phase (vetter A round 14): the SHINE trial paper (Clin Infect Dis 2021 Table 1, "
        "children; live warning on this entry, unverified copy) prints an adult-formulation row '25.0-36.9 kg' = 2 HRZE "
        "75/150/400/275 tablets. At 25 to under 30 kg this agrees with WHO-PQ TB090 '25–29.9 kg 2 tablets' and WHO Table "
        "5.7 (2). Different populations: SHINE is a trial in children; WHO-PQ is printed for adults and children over 25 "
        "kg. Above 29.9 kg SHINE still gives 2 where WHO-PQ gives 3 (30–34.9 kg) and 4 (35–64.9 kg): see "
        "hrze_fdc_tb_intensive_30to34kg and hrze_fdc_tb_intensive_35to39kg.")
A_V3 = ("30 to under 35 kg, intensive phase (vetter A round 14): WHO-PQ TB090 '30–34.9 kg 3 tablets' (adults and "
        "children over 25 kg) differs from the SHINE trial paper (Clin Infect Dis 2021 Table 1, children) "
        "adult-formulation row '25.0-36.9 kg' = 2 HRZE tablets, which agrees with the MSF/PIH main dose (2). Different "
        "populations and band layouts (SHINE: children in a trial). All kept, neither ranked (a tablet count, not a limit).")
A_V4 = ("35 to 36.9 kg, intensive phase (vetter A round 14): the SHINE trial paper (Clin Infect Dis 2021 Table 1, "
        "children) adult-formulation row '25.0-36.9 kg' gives 2 HRZE tablets; WHO-PQ TB090 '35–64.9 kg' gives 4; MSF/PIH "
        "Appendix 13 '35-39' gives 2 1/2 (main dose). Above 36.9 kg the SHINE row does not apply. Different populations "
        "and band layouts (SHINE: children in a trial; WHO-PQ: adults and children over 25 kg). All kept, neither ranked.")
# B M2 reconciled into A's texts (same finding; one disagreement per entry, no duplicate).
B_M2 = {
    "hrze_fdc_tb_intensive_25to29kg": " Same finding, vetter B round 14 (M2): 'SHINE 2 also agrees with WHO-PQ 2 at 25–<30 kg.'",
    "hrze_fdc_tb_intensive_30to34kg": (" Same finding, vetter B round 14 (M2/R5): SHINE '25.0–36.9 kg = 2 tablets' differs "
                                       "from WHO-PQ 3 at 30–<35 kg; different uses, neither ranked."),
    "hrze_fdc_tb_intensive_35to39kg": (" Same finding, vetter B round 14 (M2/R5): SHINE '25.0–36.9 kg = 2 tablets' differs "
                                       "from WHO-PQ 4 at 35–36.9 kg; different uses, neither ranked."),
}
SHINE = {"hrze_fdc_tb_intensive_25to29kg": A_V2, "hrze_fdc_tb_intensive_30to34kg": A_V3,
         "hrze_fdc_tb_intensive_35to39kg": A_V4}

# ------------------------------------------------------------------ vetter B (MED_VET_14_B.md)
# M1: B recorded the URL without a scheme ("extranet.who.int/prequal/..."); the validator needs http(s)://.
TB070_URL = "https://" + "extranet.who.int/prequal/sites/default/files/whopar_files/TB070part4.pdf"
TB070_SRC = {
    "source": ("WHO Prequalification (WHO-PQ), WHOPAR TB070 part 4 (Lupin Ltd, Mumbai), 'ethambutol hydrochloride 275 "
               "mg, isoniazid 75 mg, pyrazinamide 400 mg and rifampicin 150 mg' FDC tablets, July 2022 (section 6 updated "
               "August 2023), section 4.2 (read by vetter B round 14). Merger adaptation: vetter B recorded the URL "
               "without 'https://'; the scheme was added, host and path unchanged."),
    "url": TB070_URL,
    "quote": ("Section 4.2: 'Typical recommended doses for initial (intensive phase) treatment in adults and children "
              "weighing more than 25 kg:' 25–29.9 kg 2; 30–34.9 kg 3; 35–64.9 kg 4; 65 kg and over 5 tablets once daily. "
              "'not suitable for patients with a body weight below 25 kg'; 'normally given for 2 months'." + EX),
    "tier": 1, "date": D}
B_M1_NOTE = ("Vetter B round 14 (M1, R1, R2): WHO-PQ WHOPAR TB070 part 4 (Lupin, July 2022) section 4.2 matches TB090 "
             "word for word, from a second maker. Same publisher as TB090; confirms the read, not an independent source. "
             "Tier 1 (published by WHO Prequalification; product-specific information). WHO-PQ (TB090, TB070, TB068, "
             "TB085) and WHO GTB Table 5.7 count as one publisher (WHO): status stays Provisional until a second publisher "
             "agrees.")
B_M4 = (" Vetter B round 14 (R3/M4), inference (same publisher, same band scheme on the HR sheets): the WHO-PQ HR 75/150 "
        "sheets TB068 and TB085 print '25 to less than 30 kg', '30 to less than 35 kg', '35 to less than 65 kg', '65 kg and "
        "over', 'Less than 25 kg: An alternative formulation should be used' and 'indicated in patients weighing 25 kg or "
        "over'. That supports reading '25–29.9' as 25 to under 30 kg, and shows that exactly 25 kg is covered. A design "
        "of experiment would not help: these are printed bands.")
STALE = "25 to under 30 kg: no tablet entry - use the single-drug child entries"
B_M5 = ("Superseded, kept for history (vetter B round 14, M5): the text '25 to under 30 kg: no tablet entry - use the "
        "single-drug child entries' in the 'CHILD UNDER 25 kg' warning on this entry is out of date and contradicts the "
        "25 to under 30 kg entries. 25 to under 30 kg now has tablet entries: hrze_fdc_tb_intensive_25to29kg (intensive "
        "phase) and hr_fdc_tb_continuation_25to29kg (continuation phase). The single-drug child entries stay listed on "
        "those entries as a single-drug alternative. Old text not edited (append-only round).")
B_M3 = ("Lead for the next round (vetter B round 14, M3; NOT drafted, not a dose on this entry): WHO-PQ HR 75/150 sheets "
        "TB068 (Lupin, July 2025) and TB085 (Sept 2025) print 25–<30: 2, 30–<35: 3, 35–<65: 4, ≥65: 5 tablets for "
        "'patients weighing 25 kg or over'. Sections 4.1 and 4.2 never say adults, children or adolescents, so recording "
        "these bands as applying to adults would be an inference (no age limit printed); the lead must rule on that "
        "before drafting. This supersedes the drafter's 'no WHO-PQ HR 75/150 product sheet was searched or read' line.")


def build(staged):
    live = {e["id"]: e for e in rb.LIVE["entries"]}
    assert staged == json.loads(json.dumps(rb.PATCH, ensure_ascii=False)), "staged patch differs from round14_build.PATCH"
    final = copy.deepcopy(staged)
    P = {p["id"]: p for p in final["patches"]}
    assert set(P) == set(HRZE + HR) and len(final["patches"]) == 9

    for eid in HRZE:
        ap = P[eid]["append"]
        fn = ap["field_notes"]
        # M4: extend the drafter's EDGE14 note (kept whole, support added after it)
        hits = [n for n, x in enumerate(fn) if x == rb.EDGE14]
        assert len(hits) == 1, eid
        fn[hits[0]] = rb.EDGE14 + B_M4
        fn += [A_V1, B_M1_NOTE]                                    # V1, M1 note
        assert all(s["url"] != TB070_URL for s in live[eid]["sources"]), eid
        ap["sources"].append(TB070_SRC)                            # M1
        if eid in SHINE:                                           # V2-V4 + M2, one item each
            assert "SHINE" in json.dumps(live[eid], ensure_ascii=False), eid
            ap["disagreements"].append(SHINE[eid] + B_M2[eid])
    for eid in HR:
        P[eid]["append"]["field_notes"].append(B_M3)              # M3
    n5 = 0
    for eid in HRZE + HR:                                          # M5 where the stale text is live
        hits = [w for w in live[eid]["warnings"] if STALE in w]
        assert len(hits) <= 1, eid
        if hits:
            assert hits[0].startswith("CHILD UNDER 25 kg"), eid
            P[eid]["append"].setdefault("warnings", []).append(B_M5)
            n5 += 1
    assert n5 == 7, n5  # the 25to29 entries do not carry the stale text
    final["title"] = ("Final round 14 patch (2026-12-24): drafter patch + all FIX items from med vet A (V1-V4) and B "
                      "(M1-M5), append only, merged by staging/round14_merge.py.")
    final["how_to_apply"] = rb.PATCH["how_to_apply"] + (" Merge: append only; no set/set_items; the WHO-PQ items were kept "
                                                       "(lead decision).")
    return final


def only_added(staged, final):
    """Every staged item is still present, in order, unchanged, apart from EDGE14 (+M4); the merge only adds items;
    alternatives (the only dose-bearing items) are identical."""
    errs = []
    S = {p["id"]: p for p in staged["patches"]}
    for p in final["patches"]:
        s = S[p["id"]]
        if set(p) != {"id", "append"}:
            errs.append("%s: final patch keys %s" % (p["id"], sorted(p)))
        for k, v in s["append"].items():
            fv = p["append"].get(k, [])
            exp = [rb.EDGE14 + B_M4 if (k == "field_notes" and x == rb.EDGE14) else x for x in v]
            if fv[:len(exp)] != exp:
                errs.append("%s: staged %s changed by merge fixes" % (p["id"], k))
        if p["append"].get("alternative_doses") != s["append"].get("alternative_doses"):
            errs.append("%s: alternative_doses changed by merge" % p["id"])
    return errs


def appended_match(live_t, tmp, patch):
    errs = []
    L = {e["id"]: e for e in live_t["entries"]}
    T = {e["id"]: e for e in tmp["entries"]}
    for p in patch["patches"]:
        for k, v in p["append"].items():
            n0 = len(L[p["id"]].get(k, []))
            got = T[p["id"]][k]
            if len(got) != n0 + len(v) or got[:n0] != L[p["id"]].get(k, []) or got[n0:] != v:
                errs.append("%s: appended %s do not match the patch" % (p["id"], k))
    for e in live_t["entries"]:  # every other entry and top-level key untouched
        if e["id"] not in {p["id"] for p in patch["patches"]} and T[e["id"]] != e:
            errs.append("%s: unpatched entry changed" % e["id"])
    if [e["id"] for e in live_t["entries"]] != [e["id"] for e in tmp["entries"]]:
        errs.append("entry order or ids changed")
    if {k: v for k, v in live_t.items() if k != "entries"} != {k: v for k, v in tmp.items() if k != "entries"}:
        errs.append("a top-level key changed")
    return errs


if __name__ == "__main__":
    staged = json.load(open(STAGED, encoding="utf-8"))
    final = build(staged)
    json.dump(final, open(FINAL, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print("wrote", FINAL)
    live = json.load(open(LIVEP, encoding="utf-8"))
    assert open(LIVEP, "rb").read() == open(BACKUP, "rb").read(), "live table differs from backup: merge already run?"
    errs, tmp, changes = rb.check(live, final)  # B1-B8: shape guard, tmp None on any apply error, declared == {}
    errs += only_added(staged, final)
    if changes:
        errs.append("live fields changed: %d (round 14 must change 0)" % len(changes))
    if tmp is not None:
        errs += appended_match(live, tmp, final)
        errs += ["%s: status not Provisional" % e["id"] for e in tmp["entries"]
                 if e["id"] in set(HRZE + HR) and e["status"] != "Provisional"]
    na = sum(len(v) for p in final["patches"] for v in p["append"].values())
    print("validate (shape B6/B7, schema, 0 live changes, only declared items appended, staged items unchanged): %s"
          % ("no errors" if not errs else errs))
    print("live fields changed: %d; appended items: %d (staged %d)" % (
        len(changes), na, sum(len(v) for p in staged["patches"] for v in p["append"].values())))
    for p in final["patches"]:
        print("  %s: %s" % (p["id"], {k: len(v) for k, v in p["append"].items()}))
    if errs or tmp is None:
        print("ABORT: nothing written to the live table.")
        sys.exit(1)
    if "--no-merge" in sys.argv:
        sys.exit(0)
    tmp["merge_log"].append({"date": D, "by": "lead", "change":
        "merged round 14 live patches (9 adult TB tablet entries; append only: 0 live fields changed, nothing removed, "
        "no new entries) via staging/round14_merge.py -> round14_final_patch.json, after med vet A (4 PASS/5 FIX) and B "
        "(7 PASS/2 FIX). WHO-PQ TB090 section 4.2 intensive-phase bands added as unranked alternatives on the 5 HRZE "
        "entries (adults: printed; 25to29 covers_outside_main). Fixes: A V1 rulings note; A V2-V4 + B M2 SHINE "
        "disagreements (one per entry); B M1 WHO-PQ TB070 second source (same publisher); B M4 band-edge inference; B "
        "M5 supersede note on the stale 25-<30 kg warning (7 entries carrying it); B M3 WHO-PQ HR TB068/TB085 lead note "
        "on the 4 HR entries (not drafted). Build script fixes B6-B8. All 9 stay Provisional. %d entries."
        % len(tmp["entries"])})
    open(LIVEP, "w", encoding="utf-8").write(json.dumps(tmp, indent=2, ensure_ascii=False) + "\n")
    print("merged:", len(live["entries"]), "->", len(tmp["entries"]), "sha256",
          hashlib.sha256(open(LIVEP, "rb").read()).hexdigest())
