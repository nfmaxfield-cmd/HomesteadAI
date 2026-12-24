"""Round 21 merge script (drafted 2026-12-24 by the round-21 drafter; NOT RUN). Run --merge only after both
independent medicine vets of round 21 and the lead's rulings (CLAUDE.md, Vetting), with any fixes applied in
round21_build.py and the stored files rebuilt.

  python3 round21_merge.py            # validate only (default; writes nothing)
  python3 round21_merge.py --merge    # validate, back up, write the live table and the live calc_safety.py
Backups: tools/data/drug_doses.before_21merge.json, tools/homestead_tools/calc_safety.before_21merge.py.
After the merge: python3 round21_build.py --validate-only (it reads the backups); cd tools && python3 -m pytest -q.
Known follow-up at merge: staging/test_round19_unit.py::test_merge_live_modules_are_round19 compares the live
calc_safety.py with round19_calc_safety.py and will fail once the round 21 module is live; the merger must point it
at the newest staged module (see MED_DRAFT_21.md).
"""
import hashlib, json, os, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import round21_build as rb  # noqa: E402  (builds in memory only; writes nothing on import)

BACKUP_T = rb.BACKUP
BACKUP_C = rb.CALC_BACKUP


def _sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def main():
    merge = "--merge" in sys.argv
    if merge and (os.path.exists(BACKUP_T) or os.path.exists(BACKUP_C)):
        print("ERROR: a round 21 backup exists - round 21 looks merged already; refusing to merge twice.")
        return 1
    live_t = json.load(open(rb.LIVE_REAL, encoding="utf-8"))
    stored = json.load(open(rb.PATCH_PATH, encoding="utf-8"))
    errs, tmp = rb.check(live_t, stored, base_path=rb.LIVE_REAL)
    errs += rb.stored_equal_build()
    if _sha(rb.CALC_REAL) != stored["base_calc_sha256"]:
        errs.append("live calc_safety.py sha256 is not the expected base (rebase round 21)")
    print("round21_patch.json: %d sets, %d append blocks; staged module %s; check: %s" % (
        len(stored["sets"]), len(stored["appends"]), os.path.basename(rb.CALC_OUT),
        "no errors" if not errs else "%d errors" % len(errs)))
    for m in errs:
        print("  ", m)
    if errs or tmp is None:
        return 1
    for s in stored["sets"]:
        print("  set %s %s %s: %s -> %s" % (s["sid"], s["id"], "/".join(map(str, s["path"])),
                                            json.dumps(s["before"])[:60], json.dumps(s["after"])[:60]))
    if not merge:
        print("validate only; live table and live calc_safety.py not written.")
        return 0
    h_t, h_c = _sha(rb.LIVE_REAL), _sha(rb.CALC_REAL)
    shutil.copyfile(rb.LIVE_REAL, BACKUP_T)
    shutil.copyfile(rb.CALC_REAL, BACKUP_C)
    assert _sha(BACKUP_T) == h_t and _sha(BACKUP_C) == h_c
    open(rb.LIVE_REAL, "w", encoding="utf-8").write(json.dumps(tmp, indent=2, ensure_ascii=False) + "\n")
    shutil.copyfile(rb.CALC_OUT, rb.CALC_REAL)
    print("merged: %d entries (%d sets); live calc_safety.py = %s; backups %s, %s" % (
        len(tmp["entries"]), len(stored["sets"]), os.path.basename(rb.CALC_OUT), BACKUP_T, BACKUP_C))
    return 0


if __name__ == "__main__":
    sys.exit(main())
