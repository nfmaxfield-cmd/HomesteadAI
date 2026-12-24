"""Round 13 post-merge calculator run on the LIVE table (2026-12-24): drafter smoke checks, vetter A grid,
child band edges. Output: round13_merge_calc_run.txt."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, "..", "..")))
os.environ.pop("HOMESTEAD_TOOLDATA", None)
from homestead_tools.calc_safety import drug_dose  # noqa: E402

def short(r):
    if "use_instead" in r:
        return "USE_INSTEAD %s | %s" % ([x["id"] for x in r["use_instead"]], r["error"][:90])
    if "doses" in r:
        return "WITHHELD(%s) id=%s doses=%s fixed=%s disagree_note=%s" % (
            r["main_dose_withheld"], r["id"], [d["label"] for d in r["doses"]],
            [d.get("fixed_dose") for d in r["doses"]], bool(r.get("sources_disagree_on_limit")))
    if "fixed_dose" in r:
        return "MAIN id=%s: %s | alts=%s" % (r["id"], r["fixed_dose"][:110],
                                             [(d["label"][:55], d["applies"]) for d in r.get("other_doses", [])])
    return "ERROR id=%s %s" % (r.get("id"), str(r.get("error"))[:140])

sys.path.insert(0, HERE)
print("== drafter smoke checks (round13_build.SMOKE) ==")
SMOKE = [("HRZE fixed-dose combination", 15, 27, "hrze_fdc_tb_intensive_25to29kg"),
 ("HRZE fixed-dose combination", 19.995, 27, "hrze_fdc_tb_intensive_25to29kg"),
 ("HRZE fixed-dose combination", 20, 27, "hrze_fdc_tb_intensive_25to29kg"),
 ("HRZE fixed-dose combination", 40, 27, "tuberculosis intensive phase fixed-dose combination"),
 ("HR fixed-dose combination", 15, 27, "hr_fdc_tb_continuation_25to29kg"),
 ("HR fixed-dose combination", 40, 27, "hr_fdc_tb_continuation_25to29kg"),
 ("HRZE fixed-dose combination", 15, 32, "hrze_fdc_tb_intensive_30to34kg"),
 ("HRZE fixed-dose combination", 40, 32, "hrze_fdc_tb_intensive_30to34kg"),
 ("HR fixed-dose combination", 15, 32, "hr_fdc_tb_continuation_30to34kg"),
 ("HR fixed-dose combination", 40, 32, "hr_fdc_tb_continuation_30to34kg"),
 ("HRZ child fixed-dose combination", 4, 13, "hrz_fdc_tb_child_12to15_9kg"),
 ("HRZ child fixed-dose combination", 4, 15, "hrz_fdc_tb_child_12to15_9kg"),
 ("HRZ child fixed-dose combination", 5, 17, "hrz_fdc_tb_child_16to24_9kg"),
 ("HRZ child fixed-dose combination", 6, 20, "hrz_fdc_tb_child_16to24_9kg"),
 ("HRZ child fixed-dose combination", 7, 24, "hrz_fdc_tb_child_16to24_9kg")]
for m, a, w, i in SMOKE:
    print(m, a, w, i, "->", short(drug_dose(m, a, w, indication=i)))

print("\n== vetter A grid: generic indication, ages x weights x phases (first call only; C1) ==")
P = {"intensive": ("HRZE fixed-dose combination", "tuberculosis intensive phase fixed-dose combination"),
     "continuation": ("HR fixed-dose combination", "tuberculosis continuation phase fixed-dose combination")}
bad = 0
for ph, (m, ind) in P.items():
    for a in (15, 19, 19.995, 20, 40):
        for w in (25, 29.99, 30, 34.9):
            r = drug_dose(m, a, w, indication=ind)
            s = short(r)
            if s.startswith(("ERROR", "USE_INSTEAD")):
                bad += 1
            print(ph, a, w, "::", s)
print("grid first calls without a dose:", bad)

print("\n== child band edges 12-24.99 kg (ages 5, 15, 40) ==")
for a in (5, 15, 40):
    for w in (12, 13.99, 14, 15, 15.99, 16, 17.99, 18, 21.99, 22, 22.99, 23, 24.99):
        r = drug_dose("HRZ child fixed-dose combination", a, w)
        alts = [d["label"].split(" - ")[0] + " " + d["label"].split("(")[1].split(")")[0]
                for d in r.get("other_doses", []) if d["applies"] and "MSF/PIH" in d["label"]]
        print(a, w, "::", "id=%s" % r.get("id"), "| MSF/PIH alts applying:", alts if "fixed_dose" in r else short(r))
