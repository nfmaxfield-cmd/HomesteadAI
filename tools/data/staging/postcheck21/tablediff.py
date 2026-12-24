import json, re, sys
T="/home/claude/homesteadai/tools/data/"
a=json.load(open(T+"drug_doses.before_21merge.json")); b=json.load(open(T+"drug_doses.json"))
diffs=[]
def walk(x,y,p):
    if isinstance(x,dict) and isinstance(y,dict):
        for k in sorted(set(x)|set(y)):
            if k not in x: diffs.append((p+"."+k,"ADDED",y[k]))
            elif k not in y: diffs.append((p+"."+k,"REMOVED",x[k]))
            else: walk(x[k],y[k],p+"."+k)
    elif isinstance(x,list) and isinstance(y,list):
        if len(x)!=len(y): diffs.append((p,"LEN %d->%d"%(len(x),len(y)),None))
        for i,(u,v) in enumerate(zip(x,y)): walk(u,v,"%s[%d]"%(p,i))
    elif x!=y: diffs.append((p,x,y))
ea={e["id"]:e for e in a["entries"]}; eb={e["id"]:e for e in b["entries"]}
print("ids same:", set(ea)==set(eb), len(ea), len(eb))
for i in ea: walk(ea[i],eb[i],i)
walk({k:v for k,v in a.items() if k!="entries"},{k:v for k,v in b.items() if k!="entries"},"TOP")
num=re.compile(r"\d+(?:[.,]\d+)?")
for p,x,y in diffs:
    if isinstance(x,str) and isinstance(y,str):
        nx,ny=num.findall(x),num.findall(y)
        newnums=[n for n in ny if n not in nx]
        print("TEXT",p,"| removed text:", x not in y, "| digits only-in-new:", newnums)
    else:
        print("VAL ",p, repr(x)[:120], "->", repr(y)[:200])
