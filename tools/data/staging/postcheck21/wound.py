import sys, os, json
T="/home/claude/homesteadai/tools"; sys.path.insert(0,T); os.environ["HOMESTEAD_TOOLDATA"]=T+"/data"
from homestead_tools import calc_safety as cs
E={e["id"]:e for e in cs.load_table()["entries"]}
for i in ("benzylpenicillin_wound_prophylaxis_adult","metronidazole_wound_prophylaxis_adult"):
    e=E[i]; print(i,"|",e["indication"][:120],"|",e["confirm_condition"])
U=E["metronidazole_wound_prophylaxis_adult"]["indication"]
base=cs._base_use(U)
calls=["prophylaxis, no wound","prophylaxis without a wound","prophylaxis, non-wound","prophylaxis, non wound",
 U+", no wound", U+", without a wound", U+", non-wound", base+", no wound", base+", non-wound infection",
 "wound, not cleaned yet","no tetanus shot, dirty wound","dirty wound, no tetanus shot","wound prophylaxis","prophylaxis, dirty wound","prophylaxis, wound not cleaned yet",
 "prophylaxis, no tetanus shot, dirty wound","prophylaxis, deep wound with no cleaning","prophylaxis, wound with no dressing","prophylaxis, no antibiotics yet for the wound",
 "prophylaxis, wound, no fever", "prophylaxis for a wound, no allergy", base+", dirty wound, no tetanus shot", base+", wound not cleaned yet", base, "prophylaxis"]
def k(r):
    if r.get("confirm"): return "CONFIRM(veto/needs)"
    if "error" in r and "fixed_dose" not in r and "dose" not in r: return "ERR "+r["error"][:60]
    return "DOSE "+str(r.get("id"))
for m in ("metronidazole","penicillin G"):
    print("==",m)
    for c in calls:
        r=cs.drug_dose(m,30,70,indication=c,weight_unit="kg")
        print("  %-75s %s  negwords=%s"%(c[:75],k(r), sorted(cs._negated_words(c.lower()))))
