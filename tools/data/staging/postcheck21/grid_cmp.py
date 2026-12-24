import json, sys, collections
A=json.load(open(sys.argv[1])); B=json.load(open(sys.argv[2]))
assert set(A)==set(B)
c=collections.Counter(); ex=collections.defaultdict(list); numchg=[]
for k in A:
    a,b=A[k],B[k]
    if "EXC" in a or "EXC" in b: c["exception"]+=1; ex["exception"].append((k,a,b)); continue
    if a==b: c["same"]+=1; continue
    n,age,w,ind,p,route=json.loads(k)
    key="%s -> %s"%(a["kind"],b["kind"])
    if a["kind"]=="dose" and b["kind"]=="dose" and a["id"]==b["id"]:
        # same entry: every main/lead/applying-alt number that exists on both must be equal
        if a["main"] is not None and b["main"] is not None and a["main"]!=b["main"]: numchg.append((k,"main",a["main"],b["main"]))
        da=dict(a["alts"]); db=dict(b["alts"])
        for lab in set(da)&set(db):
            if da[lab]!=db[lab]: numchg.append((k,"alt "+lab,da[lab],db[lab]))
        key+=" same id: main %s->%s, applying alts %d->%d, lead %s->%s"%("on" if a["main"] is not None else "off","on" if b["main"] is not None else "off",len(da),len(db),bool(a["lead"]),bool(b["lead"]))
    elif a["kind"]=="dose" and b["kind"]=="dose": key+=" id %s->%s"%(a["id"],b["id"])
    else: key+=" | %s"%(b["id"] or a["id"])
    c[key]+=1; ex[key].append((n,age,ind[:50],p, a["err"][:60], b["err"][:60]))
print("calls",len(A)); 
for k,v in c.most_common(): print("%6d  %s"%(v,k)); [print("         e.g.",x) for x in ex[k][:2]] if k!="same" else None
print("NUMBER CHANGES within the same entry's dose blocks:",len(numchg))
for x in numchg[:20]: print("  ",x)
