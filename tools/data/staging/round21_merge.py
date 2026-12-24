"""Round 21 merge script (drafted 2026-12-24 by the round-21 drafter; updated the same day by the round-21 merger for
the lead's rulings: vetter B R5 - the server module is staged, backed up and copied too).

  python3 round21_merge.py            # validate only (default; writes nothing)
  python3 round21_merge.py --merge    # validate, back up, write the live table and both live modules
Backups: tools/data/drug_doses.before_21merge.json, tools/homestead_tools/calc_safety.before_21merge.py,
tools/homestead_tools/server.before_21merge.py.
After the merge: python3 round21_build.py --validate-only (it reads the backups); cd tools && python3 -m pytest -q.
staging/test_round19_unit.py::test_merge_live_modules_are_round19 is a chain check (vetter B R4): the first later
backup must be round 19's module and live must be the newest staged roundNN_<name>.py.
"""
import hashlib, json, os, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import round21_build as rb  # noqa: E402  (builds in memory only; writes nothing on import)

BACKUP_T = rb.BACKUP
BACKUP_C = rb.CALC_BACKUP
BACKUP_S = rb.SERVER_BACKUP


def _sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def main():
    merge = "--merge" in sys.argv
    if merge and any(os.path.exists(p) for p in (BACKUP_T, BACKUP_C, BACKUP_S)):
        print("ERROR: a round 21 backup exists - round 21 looks merged already; refusing to merge twice.")
        return 1
    live_t = json.load(open(rb.LIVE_REAL, encoding="utf-8"))
    stored = json.load(open(rb.PATCH_PATH, encoding="utf-8"))
    errs, tmp = rb.check(live_t, stored, base_path=rb.LIVE_REAL)
    errs += rb.stored_equal_build()
    if _sha(rb.CALC_REAL) != stored["base_calc_sha256"]:
        errs.append("live calc_safety.py sha256 is not the expected base (rebase round 21)")
    if _sha(rb.SERVER_REAL) != stored["base_server_sha256"]:
        errs.append("live server.py sha256 is not the expected base (rebase round 21)")
    print("round21_patch.json: %d sets (%d dropped, not applied), %d append blocks; staged modules %s, %s; check: %s" % (
        len(stored["sets"]), len(stored.get("dropped", [])), len(stored["appends"]), os.path.basename(rb.CALC_OUT),
        os.path.basename(rb.SERVER_OUT), "no errors" if not errs else "%d errors" % len(errs)))
    for m in errs:
        print("  ", m)
    if errs or tmp is None:
        return 1
    for s in stored["sets"]:
        print("  set %s %s %s: %s -> %s" % (s["sid"], s["id"], "/".join(map(str, s["path"])),
                                            json.dumps(s["before"])[:60], json.dumps(s["after"])[:60]))
    if not merge:
        print("validate only; live table and live modules not written.")
        return 0
    h = {p: _sha(p) for p in (rb.LIVE_REAL, rb.CALC_REAL, rb.SERVER_REAL)}
    shutil.copyfile(rb.LIVE_REAL, BACKUP_T)
    shutil.copyfile(rb.CALC_REAL, BACKUP_C)
    shutil.copyfile(rb.SERVER_REAL, BACKUP_S)
    assert _sha(BACKUP_T) == h[rb.LIVE_REAL] and _sha(BACKUP_C) == h[rb.CALC_REAL] and _sha(BACKUP_S) == h[rb.SERVER_REAL]
    open(rb.LIVE_REAL, "w", encoding="utf-8").write(json.dumps(tmp, indent=2, ensure_ascii=False) + "\n")
    shutil.copyfile(rb.CALC_OUT, rb.CALC_REAL)
    shutil.copyfile(rb.SERVER_OUT, rb.SERVER_REAL)
    print("merged: %d entries (%d sets); live calc_safety.py = %s, server.py = %s; backups %s, %s, %s" % (
        len(tmp["entries"]), len(stored["sets"]), os.path.basename(rb.CALC_OUT), os.path.basename(rb.SERVER_OUT),
        BACKUP_T, BACKUP_C, BACKUP_S))
    return 0


if __name__ == "__main__":
    sys.exit(main())
