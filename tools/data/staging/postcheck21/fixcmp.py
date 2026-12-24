import sys, os, json, importlib.util
T="/home/claude/homesteadai/tools"; sys.path.insert(0,T+"/data/staging"); os.environ["HOMESTEAD_TOOLDATA"]=T+"/data"
import round21_compare as rc
def load(p,n):
    s=importlib.util.spec_from_file_location(n,p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
a=load(T+"/homestead_tools/calc_safety.py","merged"); b=load("/home/claude/scratch/post21/repo/tools/homestead_tools/calc_safety.py","fixed")
t=a.load_table()
allnames=sorted({n for e in t["entries"] for n in [e["name"]]+list(e.get("alternative_names") or [])})
LEV={"levonorgestrel","Levonelle","Norlevo","Plan B","Plan B One-Step","emergency contraceptive pill","morning after pill"}
names=sorted(LEV)+[n for i,n in enumerate(allnames) if i%25==0 and n not in LEV]
print("names",len(names))
extra=["emergency contraception, no rifampin","no enzyme inducers","emergency contraception, no inducers","on rifampin, no vomiting"]
same=diff=0; ex=[]
for n in names:
    lev = n in LEV
    inds = rc.GEN+extra if lev else rc.GEN_ALL
    for ag,w in rc.AW:
        for ind in inds:
            for kw in (({}, {"strength_mg":250}, {"strength_per_ml":24}) if lev or ind is None else ({},)):
                x=a.drug_dose(n,ag,w,indication=ind,weight_unit="kg",**kw); y=b.drug_dose(n,ag,w,indication=ind,weight_unit="kg",**kw)
                if json.dumps(x,sort_keys=True,default=str)==json.dumps(y,sort_keys=True,default=str): same+=1
                else: diff+=1; ex.append((n,ag,ind,kw,list(x)[0],list(y)[0]))
print("same",same,"diff",diff)
for e in ex[:30]: print(e)
