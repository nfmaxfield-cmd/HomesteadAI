"""Round 15 post-merge calculator run on the LIVE table (2026-12-24): vetter A's grid, continuation phase, generic indication."""
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")))
os.environ.pop("HOMESTEAD_TOOLDATA", None)
from homestead_tools.calc_safety import drug_dose
M, IND = "HR fixed-dose combination", "tuberculosis continuation phase fixed-dose combination"
W = (24.99, 25, 27, 29.99, 30, 32, 34.99, 35, 50, 54.99, 55, 64.99, 65, 70)
n = bad = refused = 0
print("== Round 15 merge, LIVE table, continuation phase, generic indication ==")
for a in (15, 19, 20, 40):
    for w in W:
        r = drug_dose(M, a, w, indication=IND); n += 1
        pq = [d["applies"] for d in r.get("other_doses", []) if d["label"].startswith("WHO-PQ")]
        pqd = [d["label"][:6] for d in r.get("doses", []) if d["label"].startswith("WHO-PQ")]
        if "doses" in r:
            s = "WITHHELD id=%s doses=%s" % (r["id"], [d["label"][:50] for d in r["doses"]])
            if not r["doses"]: bad += 1
        elif "fixed_dose" in r:
            s = "MAIN id=%s: %s | alts=%s" % (r["id"], r["fixed_dose"][:60], [(d["label"][:30], d["applies"]) for d in r.get("other_doses", [])])
        else:
            s = "ERROR id=%s %s" % (r.get("id"), str(r.get("error"))[:110])
            if w >= 25: bad += 1
            else: refused += 1
        print(a, w, ":: WHO-PQ applies=%s in_doses=%s ::" % (pq, pqd), s)
print("%d cases; 24.99 kg refused: %d; cases >=25 kg with no dose offered: %d" % (n, refused, bad))
