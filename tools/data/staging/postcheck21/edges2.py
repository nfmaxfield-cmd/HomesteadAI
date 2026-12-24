import sys, os, json
T="/home/claude/homesteadai/tools"; sys.path.insert(0,T); os.environ["HOMESTEAD_TOOLDATA"]=T+"/data"
from homestead_tools import calc_safety as cs
def show(r):
    keys=list(r)
    out=["keys=%s"%keys[:8]]
    if "error" in r: out.append("ERROR="+r["error"][:160])
    if r.get("main_dose_withheld"): out.append("WITHHELD="+str(r["main_dose_withheld"]))
    if r.get("fixed_dose"): out.append("MAIN="+r["fixed_dose"][:60])
    for o in (r.get("other_doses") or r.get("doses") or []):
        out.append("  alt applies=%s [%s] %s | %s" % (o.get("applies"), o.get("label","")[:45], (o.get("fixed_dose") or "")[:40], {k:v for k,v in o.items() if k in ("not_applies_reason","limits","age_range","why_not")}))
    return "\n    ".join(out)
for a,w in ((0.4995,7),(0.49999,7),(0.5,7),(0.5001,7)):
    print("ZINC",a, show(cs.drug_dose("zinc",a,w,indication="diarrhoea",weight_unit="kg")))
for a in (0.4995,0.5):
  for i in ("vitamin_a_measles_under6m","vitamin_a_measles_6to11m","vitamin_a_routine_under6m","vitamin_a_routine_6to11m"):
    print("VA",a,i, show(cs.drug_dose("vitamin A",a,7,indication=i,weight_unit="kg")))
for a in (0.2499,0.25,0.2501):
  for i in ("vitamin_d_rickets_under3m","vitamin_d_rickets_3to11m"):
    print("VD",a,i, show(cs.drug_dose("vitamin D",a,5.5,indication=i,weight_unit="kg")))
