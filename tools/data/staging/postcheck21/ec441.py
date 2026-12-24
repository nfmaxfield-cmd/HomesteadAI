import sys, os, json, importlib.util, collections, re, tempfile, shutil
T="/home/claude/homesteadai/tools"; sys.path.insert(0,T); sys.path.insert(0,T+"/data/staging")
import round21_compare as rc
def load(p,n):
    s=importlib.util.spec_from_file_location(n,p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
# old module on old table, new on live table
d=tempfile.mkdtemp(); shutil.copy(T+"/data/drug_doses.before_21merge.json", d+"/drug_doses.json"); shutil.copy(T+"/data/growth_limits.json", d)
os.environ["HOMESTEAD_TOOLDATA"]=d; old=load(T+"/homestead_tools/calc_safety.before_21merge.py","old"); old_t=old.load_table()
os.environ["HOMESTEAD_TOOLDATA"]=T+"/data"; new=load(T+"/homestead_tools/calc_safety.py","new")
def call(m,*a,**k):
    os.environ["HOMESTEAD_TOOLDATA"]= d if m is old else T+"/data"
    return m.drug_dose(*a,**k)
L=[e for e in old_t["entries"] if e["id"].startswith("levonorgestrel")]
names=sorted({n for e in L for n in [e["name"]]+list(e.get("alternative_names") or [])})
inds=rc.GEN+sorted({e["id"] for e in L})+sorted({re.split(r"[:,]",e["indication"])[0].strip() for e in L})
newL=[e for e in new.load_table()["entries"] if e["id"].startswith("levonorgestrel")]
inds+=sorted({re.split(r"[:,]",e["indication"])[0].strip() for e in newL})
inds=list(dict.fromkeys(inds))
print("names",names)
cnt=collections.Counter(); ages=collections.Counter(); samples={}
bad=[]
for n in names:
  for a,w in rc.AW:
    for ind in inds:
      ro=call(old,n,a,w,indication=ind,weight_unit="kg"); rn=call(new,n,a,w,indication=ind,weight_unit="kg")
      if "error" in ro and str(ro["error"]).startswith("No vetted") and "error" in rn and not str(rn["error"]).startswith("No vetted") and "fixed_dose" not in rn:
          cnt["441-class"]+=1; ages[a]+=1; samples.setdefault(a, (n,ind,rn["error"][:200]))
          if a>=10: bad.append((n,a,ind,rn["error"][:200]))
print(cnt, sorted(ages.items()))
for a,s in sorted(samples.items()): print(a, s)
print("refusals at age>=10:", len(bad)); [print(" ",b) for b in bad[:10]]
# Over-limit check: fine grid 10..90, every EC phrasing, must never be an age refusal
over=[]
import numpy as np
for a in list(np.round(np.arange(10,16,0.25),3))+[15.99,15.995,15.999,16,16.0001,16.5,18,25,40,55,90]:
  for ind in inds:
    r=call(new,"levonorgestrel",float(a),50 if a<16 else 60,indication=ind,weight_unit="kg")
    if "error" in r and "fixed_dose" not in r and ("age" in r["error"].lower()[:60]) and not r["error"].startswith("No vetted"):
        over.append((a,ind,r["error"][:150]))
print("age refusals at 10+:",len(over)); [print(" ",o) for o in over[:15]]
r=call(new,"levonorgestrel",12,40,indication="after rape, on efavirenz",weight_unit="kg"); print("girl 12 inducer:", list(r)[:3], r.get("main_dose_withheld"), [ (o["label"][:40],o.get("applies")) for o in r.get("other_doses") or []])
