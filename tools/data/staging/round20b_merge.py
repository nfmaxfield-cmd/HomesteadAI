"""Round 20b merge script (drafted 2026-12-24 by the round-20b drafter; NOT RUN). Run only after BOTH independent
medicine vets of round 20b (CLAUDE.md, Vetting) and after the merger has applied their FIX items to
round20b_final_patch.json (pre-vet it equals round20b_draft.json).

  python3 round20b_merge.py            # validate only (default; writes nothing)
  python3 round20b_merge.py --merge    # validate, back up to drug_doses.before_20bmerge.json, write the live table
After the merge: ROUND20B_BASE=../drug_doses.before_20bmerge.json python3 round20b_build.py --validate-only;
then cd tools && python3 -m pytest -q.
"""
import json, os, sys, shutil, hashlib

HERE = os.path.dirname(os.path.abspath(__file__))
LIVEP = os.path.join(HERE, "..", "drug_doses.json")
BACKUP = os.path.join(HERE, "..", "drug_doses.before_20bmerge.json")
FINAL = os.path.join(HERE, "round20b_final_patch.json")
sys.path.insert(0, HERE)
os.environ.setdefault("ROUND20B_BASE", BACKUP if os.path.exists(BACKUP) else LIVEP)
import round20b_build as rb  # noqa: E402  (builds rb.DRAFT in memory only; writes nothing)


def main():
    if os.path.exists(BACKUP) and "--merge" in sys.argv:
        print("ERROR: %s exists - round 20b looks merged already; refusing to merge twice." % BACKUP)
        return 1
    live_t = json.load(open(LIVEP, encoding="utf-8"))
    final = json.load(open(FINAL, encoding="utf-8"))
    errs, tmp = rb.check(live_t, final)
    print("round20b_final_patch.json: %d patches, %d new entries; check: %s" % (
        len(final["patches"]), len(final["new_entries"]), "no errors" if not errs else "%d errors" % len(errs)))
    for m in errs:
        print("  ", m)
    if errs or tmp is None:
        return 1
    if "--merge" not in sys.argv:
        print("validate only; live table not written.")
        return 0
    h0 = hashlib.sha256(open(LIVEP, "rb").read()).hexdigest()
    shutil.copyfile(LIVEP, BACKUP)
    assert hashlib.sha256(open(BACKUP, "rb").read()).hexdigest() == h0
    open(LIVEP, "w", encoding="utf-8").write(json.dumps(tmp, indent=2, ensure_ascii=False) + "\n")
    print("merged: %d -> %d entries; backup %s" % (len(live_t["entries"]), len(tmp["entries"]), BACKUP))
    return 0


if __name__ == "__main__":
    sys.exit(main())
