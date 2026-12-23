"""Round 10 merge (2026-12-23): adds round10.json, applies round10_live_patch.json and removes the two
archived merged chlamydia entries, in one step. Backup: tools/data/drug_doses.before_10merge.json."""
import json, os, copy
HERE = os.path.dirname(os.path.abspath(__file__))
LIVEP = os.path.join(HERE, "..", "drug_doses.json")
live = json.load(open(LIVEP))
new = json.load(open(os.path.join(HERE, "round10.json")))
patch = json.load(open(os.path.join(HERE, "round10_live_patch.json")))
arch = json.load(open(os.path.join(HERE, "round10_archived_entries.json")))
ids = {e["id"]: e for e in live["entries"]}
for e in new: assert e["id"] not in ids, e["id"]
remove = set()
for p in patch["patches"]:
    e = ids[p["id"]]
    if p.get("archive_and_remove"):
        a = [x for x in arch["entries"] if x["id"] == p["id"]]
        assert a and a[0] == e, "archive copy differs from live: " + p["id"]
        assert all(r in {n["id"] for n in new} for r in p["replaced_by"])
        remove.add(p["id"]); continue
    for k, v in p.get("set", {}).items(): e[k] = v
    for k, v in p.get("append", {}).items(): e.setdefault(k, []); e[k] += copy.deepcopy(v)
# routing fix: ceftriaxone_neonatal_conjunctivitis pointed to the retired azithromycin entry (append, nothing removed)
c = ids["ceftriaxone_neonatal_conjunctivitis"]
i = next(n for n, w in enumerate(c["warnings"]) if "azithromycin_chlamydia_newborn_infant" in w)
c["warnings"].insert(i + 1, "Round 10 merge: azithromycin_chlamydia_newborn_infant was split and archived; the 8 to 28 day azithromycin dose is now azithromycin_chlamydia_eye_newborn, and erythromycin is erythromycin_chlamydia_eye_newborn (routing only; merger round 10, 2026-12-23).")
before = len(live["entries"])
live["entries"] = [e for e in live["entries"] if e["id"] not in remove] + new
live["merge_log"].append({"date": "2026-12-23", "by": "lead", "change":
  "merged round 10 (17 entries: newborn chlamydia split into eye/pneumonia for erythromycin and azithromycin, child H. pylori omeprazole x2 + metronidazole, TB HRZE/HR 25-29 kg, lactulose under 1 and 1-6, macrogol paediatric x6) and round10_live_patch.json (doxycycline_epididymitis_adult pregnancy flag and cautions; levofloxacin_epididymitis_adult kidney alternatives; lactulose_constipation_child_7to14 Bristol SmPC; TB 16-24.9/30-34 kg pointers and WHO 30-<35 kg disagreement) after med vet A and B (MED_VET_10_A.md, MED_VET_10_B.md; vetter B changes 1-7 applied in round10_build.py). Removed the merged erythromycin_/azithromycin_chlamydia_newborn_infant entries (archived in staging/round10_archived_entries.json); ceftriaxone_neonatal_conjunctivitis routing line added. %d -> %d entries." % (before, before - len(remove) + len(new))})
open(LIVEP, "w").write(json.dumps(live, indent=2, ensure_ascii=False) + "\n")
print(before, "->", len(live["entries"]))
