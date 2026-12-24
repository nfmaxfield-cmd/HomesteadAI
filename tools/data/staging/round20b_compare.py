"""Round 20b whole-table compare (merger 2026-12-24): drug_doses.before_20bmerge.json vs drug_doses.json.
Lists added/removed entries and, per changed entry, which fields changed (appended items vs changed values).
  python3 round20b_compare.py
"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
a = json.load(open(os.path.join(HERE, "..", "drug_doses.before_20bmerge.json"), encoding="utf-8"))
b = json.load(open(os.path.join(HERE, "..", "drug_doses.json"), encoding="utf-8"))
print("top-level keys other than entries unchanged:",
      {k: v for k, v in a.items() if k != "entries"} == {k: v for k, v in b.items() if k != "entries"})
A = {e["id"]: e for e in a["entries"]}; B = {e["id"]: e for e in b["entries"]}
print("entries: %d -> %d" % (len(A), len(B)))
print("removed:", sorted(set(A) - set(B)) or "none")
print("added:", sorted(set(B) - set(A)))
print("old entries keep their order:", [e["id"] for e in b["entries"][:len(a["entries"])]] == [e["id"] for e in a["entries"]])
for i in A:
    if A[i] != B[i]:
        ch = []
        for k in sorted(set(A[i]) | set(B[i])):
            ov, nv = A[i].get(k), B[i].get(k)
            if ov != nv:
                ch.append("%s +%d appended" % (k, len(nv) - len(ov)) if isinstance(ov, list) and nv[:len(ov)] == ov
                          else "%s VALUE CHANGED" % k)
        print("changed:", i, ch)
