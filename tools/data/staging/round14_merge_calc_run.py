"""Round 14 post-merge calculator run on the LIVE table (2026-12-24): vetter A's grid (ages 15/19/20/40 x 11
weights, generic indication) for the intensive phase, the same grid for the continuation phase (unchanged by
round 14), and a count of first calls that withhold a dose and offer nothing. Output: round14_merge_calc_run.txt."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, "..", "..")))
os.environ.pop("HOMESTEAD_TOOLDATA", None)
from homestead_tools.calc_safety import drug_dose  # noqa: E402


def short(r):
    if "use_instead" in r:
        return "USE_INSTEAD %s | %s" % ([x["id"] for x in r["use_instead"]], r["error"][:90])
    if "doses" in r:
        return "WITHHELD(%s) id=%s doses=%s disagree_note=%s" % (
            r["main_dose_withheld"], r["id"], [d["label"][:60] for d in r["doses"]], bool(r.get("sources_disagree_on_limit")))
    if "fixed_dose" in r:
        return "MAIN id=%s: %s | alts=%s" % (r["id"], r["fixed_dose"][:70],
                                             [(d["label"][:45], d["applies"]) for d in r.get("other_doses", [])])
    return "ERROR id=%s %s" % (r.get("id"), str(r.get("error"))[:140])


P = {"intensive": ("HRZE fixed-dose combination", "tuberculosis intensive phase fixed-dose combination"),
     "continuation": ("HR fixed-dose combination", "tuberculosis continuation phase fixed-dose combination")}
W = (25, 27, 29.99, 30, 32, 34.99, 35, 50, 64.99, 65, 70)
for ph, (m, ind) in P.items():
    bad = n = 0
    print("== %s phase, generic indication ==" % ph)
    for a in (15, 19, 20, 40):
        for w in W:
            r = drug_dose(m, a, w, indication=ind)
            s = short(r)
            n += 1
            if s.startswith(("ERROR", "USE_INSTEAD")) or ("doses" in r and not r["doses"]):
                bad += 1
            pq = [d["applies"] for d in r.get("other_doses", []) if d["label"].startswith("WHO-PQ")]
            pqd = [d["label"][:6] for d in r.get("doses", []) if d["label"].startswith("WHO-PQ")]
            print(ph, a, w, ":: WHO-PQ applies=%s in_doses=%s ::" % (pq, pqd), s)
    print("%s: %d cases; first calls with no dose offered: %d\n" % (ph, n, bad))
