"""Round 20a merge script (drafted 2026-12-24 by the round-20a drafter; NOT RUN). Run only after BOTH independent
medicine vets of round 20a (CLAUDE.md, Vetting) and after the merger has applied their FIX items to
round20a_final_patch.json (pre-vet it equals round20a_draft.json).

Steps:
  1. load round20a_final_patch.json and the live table;
  2. round20a_build.check(): round-14 guards (patch items hold only 'id' and 'append'; no live value changes; every
     appended alternative's source_url is among the entry's sources), new entries complete and Provisional, PEP and
     sick-day entries gated, hepatitis B age bands contiguous at 20, validate() clean;
  3. --merge only: back up the live table to drug_doses.before_20amerge.json, then write live = base + final patch.

  python3 round20a_merge.py            # validate only (default; writes nothing)
  python3 round20a_merge.py --merge    # validate, back up, write tools/data/drug_doses.json
After the merge, set ROUND20A_BASE=../drug_doses.before_20amerge.json to re-validate the drafted state with
round20a_build.py --validate-only. Then run: cd tools && python3 -m pytest -q.
"""
import json, os, sys, shutil, hashlib

HERE = os.path.dirname(os.path.abspath(__file__))
LIVEP = os.path.join(HERE, "..", "drug_doses.json")
BACKUP = os.path.join(HERE, "..", "drug_doses.before_20amerge.json")
FINAL = os.path.join(HERE, "round20a_final_patch.json")
sys.path.insert(0, HERE)
os.environ.setdefault("ROUND20A_BASE", BACKUP if os.path.exists(BACKUP) else LIVEP)
import round20a_build as rb  # noqa: E402  (builds rb.DRAFT in memory only; writes nothing)


def main():
    if os.path.exists(BACKUP) and "--merge" in sys.argv:
        print("ERROR: %s exists - round 20a looks merged already; refusing to merge twice." % BACKUP)
        return 1
    live_t = json.load(open(LIVEP, encoding="utf-8"))
    final = json.load(open(FINAL, encoding="utf-8"))
    errs, tmp = rb.check(live_t, final)
    print("round20a_final_patch.json: %d patches, %d new entries; check: %s" % (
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
