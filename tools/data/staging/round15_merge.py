"""Round 15 merge (2026-12-24): append-only live patches on the 4 adult HR continuation tablet entries.

Reads round15_live_patch.json (drafter; must equal round15_build.PATCH), applies the FIX items from MED_VET_15_A.md
and MED_VET_15_B.md (wording quoted by the vetters), writes round15_final_patch.json, validates it with
round15_build.check (round-14 guards B1-B8: only 'id'/'append' keys, 0 live fields changed, appended items match),
then writes tools/data/drug_doses.json. Backup: tools/data/drug_doses.before_15merge.json.

Items applied (all to round-15 STAGED items or as new appended items; no live value is edited):
  A V0 (4 HR): vetter A field note, verbatim.
  A V1 + B M2 (4 HR): the staged alternative's 'duration' text replaced by A's V1 wording ('total for both phases'
      labelled as a reading of the printed 'Treatment is normally given for a total of 4 or 6 months, depending on the
      regimen'); B M2 credited. Staged item corrected before merging; not an edit to live data.
  A V2 = B M1 (25to29): the staged supersede warning reworded with A's V2 text so it also names warnings[15]
      ('Who the main dose is for'); B M1 credited. Live warnings[15]-[17] are not edited (append-only).
  A O1 (4 HR): inference warning credits TB090 AND TB070 (both read this round).
  A O2 (4 HR): TB085 source text gets its header wording.
  B M3 (4 HR): vetter B field note (no second publisher found), verbatim.
No count, band, gate or status change. All 4 stay Provisional.

  python3 round15_merge.py             # build final patch, validate, merge into the live table
  python3 round15_merge.py --no-merge  # build + validate only
"""
import json, os, sys, copy, hashlib

HERE = os.path.dirname(os.path.abspath(__file__))
LIVEP = os.path.join(HERE, "..", "drug_doses.json")
BACKUP = os.path.join(HERE, "..", "drug_doses.before_15merge.json")
os.environ.setdefault("ROUND15_BASE", BACKUP)  # the drafted PATCH is built against the pre-merge table
sys.path.insert(0, HERE)
import round15_build as rb  # noqa: E402  (module import builds rb.PATCH in memory only; writes nothing)

STAGED = os.path.join(HERE, "round15_live_patch.json")
FINAL = os.path.join(HERE, "round15_final_patch.json")
D = "2026-12-24"
HR = ["hr_fdc_tb_continuation_25to29kg", "hr_fdc_tb_continuation_30to34kg", "hr_fdc_tb_continuation_35to54kg",
      "hr_fdc_tb_continuation_55kg"]

# ------------------------------------------------------------------ vetter A (MED_VET_15_A.md), verbatim
A_V0 = ("Vetter A round 15 (2026-12-24): TB068 part 4 v2 and TB085 part 4 section 4.1-4.2 re-read in two fetches each; "
        "all five rows confirmed cell for cell ('25 to less than 30 kg' '150 mg/300 mg' '2'; '30 to less than 35 kg' "
        "'225 mg/450 mg' '3'; '35 to less than 65 kg' '300 mg/600 mg' '4'; '65 kg and over' '375 mg/750 mg' '5'; 'Less "
        "than 25 kg' alternative formulation), 'patients weighing 25 kg or over', 'taken once daily', continuation phase "
        "'used alone'. TB070/TB090 lead-in re-read once each. Ruling: TB085 is WHO-PQ recommended text (header "
        "'WHO-recommended information for HCP'; product name a bracketed placeholder; no manufacturer named), not a "
        "second maker's leaflet; it confirms the read, not the fact. Band edges, Tier 1, one publisher and the adult-use "
        "inference accepted; status Provisional.")
A_V1_DUR = ("'Treatment is normally given for a total of 4 or 6 months, depending on the regimen' (WHO-PQ TB068 and TB085 "
            "section 4.2, printed after the sentences on the 'initial, two-month intensive phase' and the continuation "
            "phase). The sheets do not say whether this total includes the intensive phase; reading it as the total for "
            "both phases is a reading, not printed (drafter round 15; relabelled vetter A round 15).")
B_M2_CREDIT = " Same finding, vetter B round 15 (M2): 'drafter reading: total for both phases'."
NEW_DUR = A_V1_DUR + B_M2_CREDIT

OLD_SUP = ("This supersedes the sentence 'This is the only dose read for this weight that is not limited to "
           "children/adolescents' in the age-gate warning and 'the MSF/PIH row as the dose' in the age-20 warning; old "
           "text kept as is.")
A_V2 = ("This supersedes the sentence 'the MSF/PIH Appendix 13 row (no age limit printed) is the only row read that is "
        "not limited to children/adolescents' in the 'Who the main dose is for' warning, the sentence 'This is the only "
        "dose read for this weight that is not limited to children/adolescents' in the age-gate warning, and 'the MSF/PIH "
        "row as the dose' in the age-20 warning; old text kept as is.")
B_M1_CREDIT = (" Same finding, vetter B round 15 (M1): 'Also supersedes, in warnings[15], ...'; warnings[15] itself not "
               "edited (vetter A round 15 V2 wording used).")
W15_SENT15 = "the MSF/PIH Appendix 13 row (no age limit printed) is the only row read that is not limited to children/adolescents"

OLD_O1 = "and TB090 says the intensive phase is generally followed by isoniazid and rifampicin"
NEW_O1 = ("and TB090 and TB070 both say the intensive phase is generally followed by isoniazid and rifampicin (TB070 "
          "credited, vetter A round 15 O1)")
O2_ADD = ("; header 'WHO-recommended information for HCP'; product name a bracketed placeholder (vetter A round 15, O2)")

# ------------------------------------------------------------------ vetter B (MED_VET_15_B.md), verbatim
B_M3 = ("Vetter B round 15: no second publisher found for the HR 75/150 25/30/35/65 kg scheme (3 searches; PMC5909210 "
        "Tab2 gives no adult count; PMC7038290 T4 is an older 30–37/38–54/55–70/>70 layout, garbled read, lead only). "
        "NBK613096 and PMC5909210 Tab3 were rate-limited and not read.")


def fix_staged_item(eid, k, x):
    """The staged-item corrections (A V1+B M2, A V2+B M1, A O1, A O2). Returns the corrected copy of item x."""
    x = copy.deepcopy(x)
    if k == "alternative_doses":
        assert x["duration"] == rb.DUR, eid
        x["duration"] = NEW_DUR
    elif k == "warnings" and isinstance(x, str):
        if OLD_SUP in x:
            assert eid == "hr_fdc_tb_continuation_25to29kg" and x.count(OLD_SUP) == 1, eid
            x = x.replace(OLD_SUP, A_V2 + B_M1_CREDIT)
        if x.startswith("inference (adult use"):
            assert x.count(OLD_O1) == 1, eid
            x = x.replace(OLD_O1, NEW_O1)
    elif k == "sources" and x["url"] == rb.U85:
        assert x["source"].endswith("stored copy dated 2026-12-23"), eid
        x["source"] += O2_ADD
    return x


def build(staged):
    live = {e["id"]: e for e in rb.LIVE["entries"]}
    assert staged == json.loads(json.dumps(rb.PATCH, ensure_ascii=False)), "staged patch differs from round15_build.PATCH"
    # V2/M1 premise: live warnings[15] on 25to29 holds the quoted sentence (it is named, not edited)
    w = live["hr_fdc_tb_continuation_25to29kg"]["warnings"]
    assert w[15].startswith("Who the main dose is for") and W15_SENT15 in w[15]
    final = copy.deepcopy(staged)
    P = {p["id"]: p for p in final["patches"]}
    assert set(P) == set(HR) and len(final["patches"]) == 4
    nsup = 0
    for eid in HR:
        ap = P[eid]["append"]
        for k in ap:
            ap[k] = [fix_staged_item(eid, k, x) for x in ap[k]]
        nsup += sum(1 for x in ap["warnings"] if A_V2 in x)
        assert sum(1 for x in ap["warnings"] if NEW_O1 in x) == 1, eid
        assert sum(1 for s in ap["sources"] if s["source"].endswith(O2_ADD)) == 1, eid
        assert [a["duration"] for a in ap["alternative_doses"]] == [NEW_DUR], eid
        ap["field_notes"] += [A_V0, B_M3]                         # V0, M3
    assert nsup == 1, nsup
    final["title"] = ("Final round 15 patch (2026-12-24): drafter patch + all FIX items from med vet A (V0-V2, O1, O2) and "
                      "B (M1-M3), append only, merged by staging/round15_merge.py.")
    final["how_to_apply"] = rb.PATCH["how_to_apply"] + (" Merge: append only; staged items corrected before merging "
                                                       "(duration, 25to29 supersede warning, inference warning, TB085 "
                                                       "source text); no set/set_items.")
    return final


def only_added(staged, final):
    """Every staged item is still present, in order, equal to fix_staged_item(staged item); the merge only adds items
    after them (V0, M3 field notes); every alternative differs from the staged one ONLY in 'duration'."""
    errs = []
    S = {p["id"]: p for p in staged["patches"]}
    for p in final["patches"]:
        s = S[p["id"]]
        if set(p) != {"id", "append"}:
            errs.append("%s: final patch keys %s" % (p["id"], sorted(p)))
        if set(p["append"]) != set(s["append"]):
            errs.append("%s: appended field set changed" % p["id"])
        for k, v in s["append"].items():
            exp = [fix_staged_item(p["id"], k, x) for x in v]
            fv = p["append"].get(k, [])
            if fv[:len(exp)] != exp:
                errs.append("%s: staged %s not equal to the quoted fixes" % (p["id"], k))
            extra = fv[len(exp):]
            if extra and (k != "field_notes" or extra != [A_V0, B_M3]):
                errs.append("%s: unexpected extra %s items" % (p["id"], k))
        for a0, a1 in zip(s["append"]["alternative_doses"], p["append"]["alternative_doses"]):
            if {k: v for k, v in a0.items() if k != "duration"} != {k: v for k, v in a1.items() if k != "duration"}:
                errs.append("%s: alternative changed outside 'duration'" % p["id"])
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
        for k in set(L[p["id"]]) | set(T[p["id"]]):  # scalar fields untouched
            if k not in p["append"] and L[p["id"]].get(k, "<absent>") != T[p["id"]].get(k, "<absent>"):
                errs.append("%s: field %s changed" % (p["id"], k))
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
        errs.append("live fields changed: %d (round 15 must change 0)" % len(changes))
    if tmp is not None:
        errs += appended_match(live, tmp, final)
        errs += ["%s: status not Provisional" % e["id"] for e in tmp["entries"]
                 if e["id"] in set(HR) and e["status"] != "Provisional"]
    na = sum(len(v) for p in final["patches"] for v in p["append"].values())
    print("validate (shape B6/B7, schema, 0 live changes, only declared items appended, staged items = quoted fixes): %s"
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
        "merged round 15 live patches (4 adult HR continuation tablet entries; append only: 0 live fields changed, "
        "nothing removed, no new entries) via staging/round15_merge.py -> round15_final_patch.json, after med vet A "
        "(0 PASS/4 FIX) and B (3 PASS/1 FIX). WHO-PQ TB068/TB085 section 4.2 HR 75/150 continuation bands added as "
        "unranked alternatives (adult use a labelled inference; 25to29 covers_outside_main; 55-<65 kg agreement as a "
        "warning). Fixes: A V0 + B M3 field notes; A V1 + B M2 duration relabelled as a reading; A V2 = B M1 25to29 "
        "supersede warning also names warnings[15]; A O1 TB070 credited in the inference; A O2 TB085 header wording. "
        "All 4 stay Provisional. %d entries." % len(tmp["entries"])})
    open(LIVEP, "w", encoding="utf-8").write(json.dumps(tmp, indent=2, ensure_ascii=False) + "\n")
    print("merged:", len(live["entries"]), "->", len(tmp["entries"]), "sha256",
          hashlib.sha256(open(LIVEP, "rb").read()).hexdigest())
