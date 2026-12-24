"""Round 19 (drafter, 2026-12-24): mechanical test migration for the weight-unit merge.
Rewrites test files so every call on the LIVE calculator / server names the unit kg (the old implicit unit):
  - drug_dose( / cs.drug_dose( / calc_safety.drug_dose( / server.drug_dose(  ->  ..., weight_unit='kg')
    (calls on archived or draft modules - before., live., m., r6., draft. - are left alone: they have no unit)
  - "weight_kg": N in call_tool / JSON-RPC argument dicts  ->  also "weight_unit": "kg"
  - the CLI subprocess call in test_weight_guard.py  ->  adds "--unit", "kg"
Usage: python3 round19_migrate_tests.py FILE [FILE ...]   (edits the files in place; run it on a copy or at merge).
Round 19 merge (vetter B R5): idempotent - a call, argument dict or CLI line that already names the unit is left
alone, so a second run changes nothing (tested). Dead branch removed (B O5)."""
import re
import sys

LIVE_PREFIX = re.compile(r"(?<![\w.])((?:cs|calc_safety|server)\.)?drug_dose\(")


def _close(s, i):
    """index of the ')' closing the '(' at s[i-1]; skips strings."""
    depth, q, j = 1, None, i
    while j < len(s):
        c = s[j]
        if q:
            if c == "\\":
                j += 2
                continue
            if c == q:
                q = None
        elif c in "'\"":
            q = c
        elif c == "(":
            depth += 1
        elif c == ")":
            depth -= 1
            if depth == 0:
                return j
        j += 1
    raise ValueError("unbalanced call at %d" % i)


def migrate(src):
    out, pos, n = [], 0, 0
    for m in LIVE_PREFIX.finditer(src):
        if m.start() < pos:
            continue
        line_start = src.rfind("\n", 0, m.start()) + 1
        before = src[line_start:m.start()]
        if before.strip().startswith("def ") or before.rstrip().endswith("def"):
            continue
        end = _close(src, m.end())
        body = src[m.end():end]
        if "weight_unit" in body or body.strip() == "":
            continue
        out.append(src[pos:end])
        out.append(", weight_unit='kg'")
        pos = end
        n += 1
    out.append(src[pos:])
    s = "".join(out)
    k = c = 0

    def _dict(m):
        nonlocal k
        lo = s.rfind("{", 0, m.start())
        hi = s.find("}", m.end())
        if "weight_unit" in s[lo:hi if hi >= 0 else len(s)]:
            return m.group(0)              # this argument dict already names the unit
        k += 1
        return m.group(1) + ', "weight_unit": "kg"'

    s = re.sub(r'("weight_kg":\s*[^,}]+)', _dict, s)

    def _cli(m):
        nonlocal c
        ls = s.rfind("\n", 0, m.start()) + 1
        le = s.find("\n", m.end())
        if '"--unit"' in s[ls:le if le >= 0 else len(s)]:
            return m.group(0)              # this CLI call already passes --unit
        c += 1
        return m.group(1) + '"--unit", "kg", '

    s = re.sub(r'(os\.path\.join\(HERE, "calc_safety\.py"\), )', _cli, s)
    return s, n, k, c


if __name__ == "__main__":
    for f in sys.argv[1:]:
        s = open(f, encoding="utf-8").read()
        t, n, k, c = migrate(s)
        if t != s:
            open(f, "w", encoding="utf-8").write(t)
        print("%s: %d calls, %d argument dicts, %d CLI calls" % (f, n, k, c))
