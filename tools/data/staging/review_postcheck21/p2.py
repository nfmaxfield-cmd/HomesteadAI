import sys, os, json
T="/home/claude/homesteadai/tools"; sys.path.insert(0,T); os.environ["HOMESTEAD_TOOLDATA"]=T+"/data"
from homestead_tools import calc_safety as cs
import importlib.util
s=importlib.util.spec_from_file_location("old",T+"/homestead_tools/calc_safety.before_postcheck21.py"); old=importlib.util.module_from_spec(s); s.loader.exec_module(old)
B=dict(indication="paracetamol_oral_child", weight_unit="kg")
def short(r):
    if "error" in r: return "ERR "+r["error"][:90]
    d=r.get("dose") or {}
    return "DOSE "+json.dumps({k:d.get(k) for k in d if k in("tablets","ml","dose_mg","volume_ml","tablet_count","per_dose_ml","text","display")}, default=str)[:200]+" | "+str(d)[:250]
for k in ("strength_mg","strength_per_ml"):
  for v in (0,-0.0,"-0",1e-9,1e9,"250 mg"," 250 ","2,5",True,False,None,"1e3","0x10","１２","250","inf","-inf","nan",1e-320,1e308,[250],{"a":1}):
    try: a=short(old.drug_dose("paracetamol",5,18,**B,**{k:v}))
    except Exception as e: a="EXC "+repr(e)[:60]
    try: b=short(cs.drug_dose("paracetamol",5,18,**B,**{k:v}))
    except Exception as e: b="EXC "+repr(e)[:60]
    print(k,repr(v)); print("   old:",a[:300]); print("   new:",b[:400])
