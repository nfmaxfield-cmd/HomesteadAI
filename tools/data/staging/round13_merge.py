"""Round 13 merge (2026-12-24): live patches with in-place field edits (6 entries, nothing removed, no new entries).

Reads round13_live_patch.json (drafter, plus merge fix B3 set_expect), applies every FIX item from
MED_VET_13_A.md and MED_VET_13_B.md (wording only; no dose or tablet count changes), writes
round13_final_patch.json, validates it with the HARDENED round13_build.apply_patch/check (B1-B5: only the
declared live fields change; appended items match the patch exactly; any error aborts and the partly applied
copy is never used), then writes tools/data/drug_doses.json. Backup: tools/data/drug_doses.before_13merge.json.

Lead decision round 13: calculator change C1 (vetter B) APPROVED and made in homestead_tools/calc_safety.py,
so the A2 note says the MSF/PIH dose comes on the first call.

  python3 round13_merge.py             # build final patch, validate, merge into the live table
  python3 round13_merge.py --no-merge  # build + validate only
"""
import json, os, sys, copy, hashlib

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import round13_build as rb  # noqa: E402  (module import builds rb.PATCH in memory only; writes nothing)

LIVEP = os.path.join(HERE, "..", "drug_doses.json")
BACKUP = os.path.join(HERE, "..", "drug_doses.before_13merge.json")
STAGED = os.path.join(HERE, "round13_live_patch.json")
FINAL = os.path.join(HERE, "round13_final_patch.json")
D = "2026-12-24"
ID30 = ["hrze_fdc_tb_intensive_30to34kg", "hr_fdc_tb_continuation_30to34kg"]
ID25 = ["hrze_fdc_tb_intensive_25to29kg", "hr_fdc_tb_continuation_25to29kg"]
C12, C16 = "hrz_fdc_tb_child_12to15_9kg", "hrz_fdc_tb_child_16to24_9kg"

# ------------------------------------------------------------------ vetter texts (quoted from the reports)
# A1 (vetter A) / M3 (vetter B): old values verbatim. Vetter A's quoted old values, checked against live below.
A1_OLD30 = {"label": "WHO 2022 Table 5.7 (children and adolescents): 3 tablets",
            "when": "child or adolescent 30 to under 35 kg treated by the WHO child/adolescent table (4-month "
                    "2HRZ(E)/2HR under 16, or 6-month 2HRZE/4HR)",
            "max_age_years": None}
A1_OLD25 = {"when": "any age, MSF/PIH Appendix 13 weight band (no age limit printed)", "covers_outside_main": False}
A1_NOTE30 = ("Vetter A round 13: old alternative_doses[0] values kept verbatim. label: 'WHO 2022 Table 5.7 (children and "
             "adolescents): 3 tablets'; when: 'child or adolescent 30 to under 35 kg treated by the WHO child/adolescent "
             "table (4-month 2HRZ(E)/2HR under 16, or 6-month 2HRZE/4HR)'; max_age_years: null.")
A1_NOTE25 = ("Vetter A round 13: old values kept verbatim. max_age_years: null; alternative_doses[0].covers_outside_main: "
             "false; alternative_doses[0].when: 'any age, MSF/PIH Appendix 13 weight band (no age limit printed)'.")
B_M3 = " Vetter B round 13 (M3), old value verbatim: "

# A2 (vetter A), reworded by the lead because C1 makes it one call (A's text: "With the generic indication the
# calculator first returns use_instead naming this entry id; call again with that id to get the MSF/PIH dose").
A2_ADD = (" With the generic indication the calculator gives this MSF/PIH dose on the first call (calculator change C1, "
          "vetter B round 13, approved by the lead); calling with this entry id gives the same answer (vetter A round 13 "
          "A2, reworded at merge).")
A2_ANCHOR = "Age 20 and over, 25 to under 30 kg: the calculator answer carries 'main_dose_withheld'"

# S1 (vetter A) / R2 (vetter B): strip "Writer arithmetic"; number-free comparison from vetter B R2, split per entry.
S1_PREFIX = "Writer arithmetic (not printed)"
R2_C12 = ("inference (arithmetic on printed strengths; vetter B round 13 R2, replaces the stripped writer-arithmetic note): "
          "MSF/PIH's 2 adult HR 75/150 give the same isoniazid as 3 H50/R75 at 15 kg; rifampicin is higher than 3 H50/R75.")
R2_C16 = ("inference (arithmetic on printed strengths; vetter B round 13 R2, replaces the stripped writer-arithmetic note): "
          "MSF/PIH's 2 adult HR 75/150 give less isoniazid than 4 H50/R75 at 16–21 kg; rifampicin is equal to 4 H50/R75.")

# G1 (vetter A), patch 5 only.
G1 = ("Superseded, kept for history (vetter A round 13): warnings 'MSF/PIH child dispersible table (garbled fetch read …)' "
      "and '25 to under 30 kg: … MSF Appendix 13 rows under 30 kg unreadable …'. MSF/PIH Appendix 13 was read cleanly in "
      "rounds 12–13 (rows 12-13, 14-15, 12-14, 15-21 on this entry). For 25 to under 30 kg use entries "
      "hrze_fdc_tb_intensive_25to29kg and hr_fdc_tb_continuation_25to29kg (WHO Table 5.7 under age 20; MSF/PIH row from "
      "age 20).")

# Vetter B patch 5-6 (a): MSF/PIH does not print "dispersible" -> "paediatric HZR 50/150/75 tablets".
DISP_OLD, DISP_NEW = "dispersible HZR 50/150/75 tablets", "paediatric HZR 50/150/75 tablets"
DISP_NOTE = ("Vetter B round 13: 'dispersible' dropped from this entry's MSF/PIH Appendix 13 alternatives' fixed_dose "
             "(now 'paediatric HZR 50/150/75 tablets'): MSF/PIH Appendix 13 and Table 8.6 do not print 'dispersible'; the "
             "word comes from Trials 2018 / CID 2021 (main dose).")
# Vetter B patch 5-6 (c) / R2 LETTERS: Table 8.6 quote. Vetter B gave no URL for V4, so none is added (never type a URL).
LETTERS_ADD = (" Printed base (vetter B round 13, V4): MSF/PIH 8.5 'Tuberculosis drug formulations', Table 8.6, Children: "
               "'HZR: H50 mg/Z150 mg/R75 mg', 'HR: H50 mg/R75 mg' [fetch-tool excerpt; URL not recorded in the vetter "
               "report, so not added]. The inference is now only that this is the same tablet as Trials/CID's H50/R75/Z150.")


def build(staged):
    live = {e["id"]: e for e in rb.LIVE["entries"]}
    # the staged patch must be the drafter's PATCH (+ B3 set_expect, now in the build script)
    assert staged == json.loads(json.dumps(rb.PATCH, ensure_ascii=False)), "staged patch differs from round13_build.PATCH"
    final = copy.deepcopy(staged)
    P = {p["id"]: p for p in final["patches"]}
    assert set(P) == set(ID30 + ID25 + [C12, C16])

    # A1 / M3: archive old values verbatim (built from the live items; must equal vetter A's quotes)
    for eid in ID30:
        old = live[eid]["alternative_doses"][0]
        assert {k: old[k] for k in A1_OLD30} == A1_OLD30, eid
        si = P[eid]["set_items"][0]
        assert si["field"] == "alternative_doses" and si["index"] == 0 and si["expect"] == A1_OLD30
        P[eid]["append"]["field_notes"].append(
            A1_NOTE30 + B_M3 + "alternative_doses[0] " + json.dumps(si["expect"], ensure_ascii=False) + ".")
    for eid in ID25:
        old = live[eid]["alternative_doses"][0]
        assert {k: old[k] for k in A1_OLD25} == A1_OLD25 and live[eid]["max_age_years"] is None, eid
        si = P[eid]["set_items"][0]
        assert si["field"] == "alternative_doses" and si["index"] == 0 and si["expect"] == A1_OLD25
        P[eid]["append"]["field_notes"].append(
            A1_NOTE25 + B_M3 + "max_age_years " + json.dumps(P[eid]["set_expect"]["max_age_years"]) +
            "; alternative_doses[0] " + json.dumps(si["expect"], ensure_ascii=False) + ".")
        # A2
        ws = P[eid]["append"]["warnings"]
        hits = [n for n, w in enumerate(ws) if w.startswith(A2_ANCHOR)]
        assert len(hits) == 1, eid
        w = ws[hits[0]]
        assert w.endswith(rb.W13)
        ws[hits[0]] = w + A2_ADD

    # S1 / R2 and LETTERS, patches 5-6
    for eid, r2 in ((C12, R2_C12), (C16, R2_C16)):
        fn = P[eid]["append"]["field_notes"]
        wa = [n for n, x in enumerate(fn) if x.startswith(S1_PREFIX)]
        assert len(wa) == 1, eid
        fn[wa[0]] = r2  # strip (never written anywhere) and put the number-free comparison in its place
        assert not any(S1_PREFIX in x for x in json.dumps(P[eid], ensure_ascii=False).split("\n"))
        li = [n for n, x in enumerate(fn) if x == rb.LETTERS]
        assert len(li) == 1, eid
        fn[li[0]] = rb.LETTERS + LETTERS_ADD
        # dispersible
        n_alt = 0
        for a in P[eid]["append"]["alternative_doses"]:
            for k, v in a.items():
                if isinstance(v, str) and "dispersible" in v:
                    assert k == "fixed_dose" and v.count(DISP_OLD) == 1, (eid, k)
                    a[k] = v.replace(DISP_OLD, DISP_NEW)
                    n_alt += 1
        assert n_alt == {C12: 1, C16: 2}[eid], (eid, n_alt)
        fn.append(DISP_NOTE)
    # G1, patch 5: both superseded warnings must be live on this entry
    lw = live[C12]["warnings"]
    assert sum(w.startswith("MSF/PIH child dispersible table (garbled fetch read") for w in lw) == 1
    assert sum(w.startswith("25 to under 30 kg:") and "MSF Appendix 13 rows under 30 kg unreadable" in w for w in lw) == 1
    P[C12]["append"]["warnings"].append(G1)

    final["title"] = ("Final round 13 patch (2026-12-24): drafter patch + all FIX items from med vet A and B, merged by "
                      "staging/round13_merge.py.")
    return final


def same_numbers(staged, final):
    """No dose or tablet count change: every alternative differs at most by dispersible -> paediatric; set,
    set_expect and set_items are identical."""
    errs = []
    S = {p["id"]: p for p in staged["patches"]}
    for p in final["patches"]:
        s = S[p["id"]]
        for k in ("set", "set_expect", "set_items"):
            if p.get(k) != s.get(k):
                errs.append("%s: %s changed by merge fixes" % (p["id"], k))
        sa, fa = s.get("append", {}).get("alternative_doses", []), p.get("append", {}).get("alternative_doses", [])
        if len(sa) != len(fa):
            errs.append("%s: alternative count changed" % p["id"])
        for a, b in zip(sa, fa):
            for k in set(a) | set(b):
                if a.get(k) != b.get(k) and not (k == "fixed_dose" and a[k].replace(DISP_OLD, DISP_NEW) == b[k]):
                    errs.append("%s: alternative %s changed" % (p["id"], k))
        for k in ("disagreements", "sources"):
            if s.get("append", {}).get(k) != p.get("append", {}).get(k):
                errs.append("%s: %s changed by merge fixes" % (p["id"], k))
    return errs


def appended_match(live_t, tmp, patch):
    """Every live list is an unchanged prefix (apart from declared set_items) and the appended tail equals the patch."""
    errs = []
    L = {e["id"]: e for e in live_t["entries"]}
    T = {e["id"]: e for e in tmp["entries"]}
    for p in patch["patches"]:
        for k, v in p.get("append", {}).items():
            n0 = len(L[p["id"]].get(k, []))
            got = T[p["id"]][k]
            if len(got) != n0 + len(v) or got[n0:] != v:
                errs.append("%s: appended %s do not match the patch" % (p["id"], k))
    return errs


if __name__ == "__main__":
    staged = json.load(open(STAGED, encoding="utf-8"))
    final = build(staged)
    json.dump(final, open(FINAL, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print("wrote", FINAL)
    live = json.load(open(LIVEP, encoding="utf-8"))
    assert open(LIVEP, "rb").read() == open(BACKUP, "rb").read(), "live table differs from backup: merge already run?"
    for x in final["patches"]:
        e = next(e for e in live["entries"] if e["id"] == x["id"])
        assert e["status"] == "Provisional", x["id"]
    errs, tmp, changes = rb.check(live, final)  # hardened: tmp is None on any apply error (B5)
    errs += same_numbers(staged, final)
    if tmp is not None:
        errs += appended_match(live, tmp, final)
        _, tmp_staged, ch_staged = rb.check(live, staged)
        if {(i, p) for i, p, _, _ in changes} != {(i, p) for i, p, _, _ in ch_staged}:
            errs.append("merge fixes changed which live fields are edited")
        all_ids = [e["id"] for e in tmp["entries"]]
        errs += ["id clash %s" % i for i in set(all_ids) if all_ids.count(i) > 1]
        errs += ["%s: status not Provisional" % e["id"] for e in tmp["entries"]
                 if e["id"] in {p["id"] for p in final["patches"]} and e["status"] != "Provisional"]
    print("validate (schema, declared-only live changes, appended items match, no number change): %s"
          % ("no errors" if not errs else errs))
    print("live fields changed: %d (all declared); appended items: %d" % (
        len(changes), sum(len(v) for p in final["patches"] for v in p.get("append", {}).values())))
    if errs or tmp is None:
        print("ABORT: nothing written to the live table.")
        sys.exit(1)
    if "--no-merge" in sys.argv:
        sys.exit(0)
    tmp["merge_log"].append({"date": D, "by": "lead", "change":
        "merged round 13 live patches (6 entries; 16 live fields edited in place via set/set_items with expect, 2 scalar "
        "sets with set_expect; nothing removed, no new entries) via staging/round13_merge.py -> round13_final_patch.json, "
        "after med vet A (0 PASS/6 FIX) and B (2 PASS/4 FIX); all FIX items applied (A1/M3 verbatim archive of old values, "
        "A2 first-call note, S1/R2 writer arithmetic stripped and replaced by number-free inference, G1 supersede line, "
        "'dispersible' dropped from MSF/PIH alternatives, Table 8.6 quote on the letter-order inference). Age gate 19.99 "
        "on WHO Table 5.7 items (30to34 alternatives; 25to29 main dose with MSF/PIH covers_outside_main). MSF/PIH "
        "Appendix 13 child rows 12-13/16-17/18-22 (intensive) and 15-21 (continuation) added as unranked alternatives. "
        "Build script hardened (B1-B5). Lead decision: calculator change C1 approved (adults at 25 to under 30 kg get "
        "the MSF/PIH dose on the first call). All 6 stay Provisional. %d entries." % len(tmp["entries"])})
    open(LIVEP, "w", encoding="utf-8").write(json.dumps(tmp, indent=2, ensure_ascii=False) + "\n")
    print("merged:", len(live["entries"]), "->", len(tmp["entries"]), "sha256", hashlib.sha256(open(LIVEP, "rb").read()).hexdigest())
