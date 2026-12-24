import sys, os
T="/home/claude/homesteadai/tools"; sys.path.insert(0,T); os.environ["HOMESTEAD_TOOLDATA"]=T+"/data"
from homestead_tools import calc_safety as cs
e=[x for x in cs.load_table()["entries"] if x["id"]=="levonorgestrel_emergency_contraception"][0]
L={w.lower() for a in e["alternative_doses"] for w in a.get("lead_if_any_word") or []}
def dec(p, new=True):
    q=" ".join(("emergency contraception, "+p).lower().split()); rest=cs._strip_own_use(e,q)
    hit=L & set(cs._words(rest))
    if not hit: return "none"
    neg = cs._negated(rest) or (new and bool(hit & cs._negated_words(rest)))
    return "CHECK" if neg else "LEAD"
for p in ["no rifampin but on efavirenz","not without rifampin","rifampin, no","no, on rifampin","no vomiting, on carbamazepine",
 "on rifampin; no inducers otherwise","without rifampin","non inducer","non-inducer","no inducing drugs","no rifampin or efavirenz",
 "no other drugs on rifampin","no vomiting on phenytoin","no vomiting, rifampin","no medicines such as rifampin",
 "no medicine like rifampin", "no enzyme-inducing drugs", "no drugs such as rifampin", "takes no medicines such as rifampin",
 "no medication or rifampin","no meds rifampin","rifampin no","rifampin - none","rifampin none","none of: rifampin",
 "free of rifampin","off rifampin","stopped rifampin","rifampin stopped","denies rifampin","negative for inducers",
 "has no history of rifampin use","no use of enzyme inducers", "no use of any enzyme inducing drugs"]:
    print("%-6s %-6s %s"%(dec(p,False),dec(p),p))
