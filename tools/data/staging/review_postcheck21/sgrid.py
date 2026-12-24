import sys, os, json, re, importlib.util, collections
T="/home/claude/homesteadai/tools"; os.environ["HOMESTEAD_TOOLDATA"]=T+"/data"
def load(p,n):
    s=importlib.util.spec_from_file_location(n,p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
a=load(T+"/homestead_tools/calc_safety.before_postcheck21.py","old"); b=load(T+"/homestead_tools/calc_safety.py","new")
t=b.load_table()
AGES=[0.1,0.5,1,3,5,8,12,16,25,60]
def wt(x):
    pts=[(0,3.4),(0.25,6),(0.5,7.6),(1,9.6),(2,12),(5,18),(8,25),(10,32),(12,40),(15,55),(18,65),(99,70)]
    for (a0,w0),(a1,w1) in zip(pts,pts[1:]):
        if x<=a1: return round(w0+(w1-w0)*(x-a0)/(a1-a0),2)
TAB=re.compile(r"([\d.]+)\s*mg\b(?!\s*/)",re.I); LIQ=re.compile(r"([\d.]+)\s*mg\s*/\s*([\d.]*)\s*m[lL]")
c=collections.Counter(); diffs=[]; nstr=0
for e in t["entries"]:
    kws=[{}]
    for s in e.get("strengths") or []:
        for m in LIQ.finditer(s): kws.append({"strength_per_ml": float(m.group(1))/float(m.group(2) or 1)})
        for m in TAB.finditer(s): kws.append({"strength_mg": float(m.group(1))})
    nstr+=len(kws)-1
    for ag in AGES:
        for kw in kws:
            for ind in (e["id"], e["indication"]):
                args=(e["name"],ag,wt(ag)); k=dict(indication=ind,weight_unit="kg",weight_confirmed=True,pregnant=True if e.get("pregnancy_only") else None,**kw)
                try: x=json.dumps(a.drug_dose(*args,**k),sort_keys=True,default=str)
                except Exception as ex: x="EXC"+repr(ex)
                try: y=json.dumps(b.drug_dose(*args,**k),sort_keys=True,default=str)
                except Exception as ex: y="EXC"+repr(ex)
                c["calls"]+=1
                if x==y: c["same"]+=1
                else: c["diff"]+=1; diffs.append((e["id"],ag,ind[:40],kw))
                if "give_tablets" in y or "give_ml" in y: c["with_count"]+=1
print("parsed strengths",nstr,dict(c)); [print(d) for d in diffs[:20]]
