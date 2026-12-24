import sys, os
T="/home/claude/homesteadai/tools"; sys.path.insert(0,T); os.environ["HOMESTEAD_TOOLDATA"]=T+"/data"
from homestead_tools import calc_safety as cs
def tag(r):
    if "error" in r: return "noroute" if "No vetted" in r["error"] else "ERR"
    if "lead_dose" in r: return "LEAD"
    w=r.get("warnings") or []
    return "CHECK" if w and str(w[0]).startswith("CHECK") else "MAIN"
for pre in ["emergency contraception, ","emergency contraception "]:
  for p in ["no medicines such as rifampin","no medicine like rifampin","no drugs such as rifampin","takes no medicines such as rifampin",
 "no medication or rifampin","rifampin - none","rifampin none","no vomiting, rifampin","no vomiting on phenytoin","no other drugs on rifampin",
 "no enzyme inducing drugs or medicines","no enzyme inducing drugs such as rifampin","no medicines or rifampin","no medication such as rifampin or efavirenz",
 "not taking enzyme inducing drugs such as rifampin","she is not taking rifampin","rape no drugs such as rifampin","no drugs","no inducers","no rifampicin"]:
    print("%-7s %s%s"%(tag(cs.drug_dose("levonorgestrel",25,60,indication=pre+p,weight_unit="kg")),pre,p))
