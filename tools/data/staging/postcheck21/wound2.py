import sys, os, json, importlib.util
T="/home/claude/homesteadai/tools"; sys.path.insert(0,T); os.environ["HOMESTEAD_TOOLDATA"]=T+"/data"
def load(p,n):
    s=importlib.util.spec_from_file_location(n,p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
new=load(T+"/homestead_tools/calc_safety.py","new"); old=load(T+"/homestead_tools/calc_safety.before_21merge.py","old")
calls=["high risk wound","high risk wound, not infected","high risk wound, no infection","no infection, high risk wound","high risk wound without infection",
"high risk wound, no wound infection","high risk wound, no wound infection yet","high risk injury, no wound infection","wound with no infection, high risk","high risk wound, non infected",
"high risk wound at risk of infection","injury at high risk of infection","fracture at high risk of infection","high risk laceration, no infection","trauma, high risk of infection, no wound",
"high risk of infection, wound","high risk of infection, no wound","high risk of infection without a wound","high risk of infection, non-wound","high risk, no wounds",
"wound at high risk of infection, prophylaxis","prophylaxis IV once, wound","prophylaxis IV once, no wound","antibiotic prophylaxis, wound","antibiotic prophylaxis, no wound","antibiotic prophylaxis, without wound","antibiotic prophylaxis, non wound","antibiotic prophylaxis, wound, no infection","antibiotic prophylaxis for wound without infection","antibiotic prophylaxis, wound not infected"]
def k(r):
    if r.get("confirm"): return "CONFIRM"
    if "error" in r and "fixed_dose" not in r: return "ERR "+r["error"][:40]
    return "DOSE "+str(r.get("id"))[:30]
for m in ("metronidazole","penicillin G"):
    print("==",m)
    for c in calls:
        print("  %-55s old=%-38s new=%s"%(c,k(old.drug_dose(m,30,70,indication=c,weight_unit="kg")),k(new.drug_dose(m,30,70,indication=c,weight_unit="kg"))))
