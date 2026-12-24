# Medicine round 21: VETTER B (code and calculator safety), 2026-12-24

Independent vet of MED_DRAFT_21 (no web, no contact with vetter A). Live files not edited; nothing merged. Live sha256s still 486ebb95… (table) and 88c3136f… (calc_safety.py).
Work and diffs: /home/claude/scratch/vet21B/ (cloud scratch; the diffs are also copied in the appendix below so they are not lost).

## Premise
Round 21 changes 6 table fields and adds a bool-weight guard. I checked (1) that it merges cleanly and changes no dose number, (2) the adversarial calls I was given, on the direct, built-in stdio and MCP SDK paths, and (3) fixes for the SDK bool hole and the zinc 0.499–0.5 gap.

## Data
**Merge on a copy** (`round21_merge.py --merge` run on a full copy of the repo): no errors. `round21_build.py --validate-only` after the merge: no errors.
**Whole suite on the merged copy:** 527 passed, 1 skipped (`test_round21_build` live-is-base check, as expected), 1 failed (`test_round19_unit::test_merge_live_modules_are_round19`, as the drafter said). That is 529 tests. The draft reports "526 passed" for the same run, so the draft's count is one short; this is a counting difference only.
**Drafter's compare, re-run** on a fresh unmerged copy: the output is byte-identical to the stored `round21_compare.txt`. 163,719 calls; A→B 1,683 changed, 0 unexplained, 0 exceptions; B→C 0.
**My own compare** (`vb_compare.py`, a different grid: every name × 12 age/weight pairs × 9 general uses plus every id of that name; pregnant None/True/False for pregnancy-only names; 109,632 calls per setup):

| step | changed | exceptions | dose→dose with a changed number in an applying dose block |
|---|---|---|---|
| A base → B round 21 | 1,000 (by reply id: only the 6 touched entries, plus 504 id-less replies, which fit the 7 levonorgestrel names × 12 ages × 6 uses whose "Listed uses" text changed; I did not check these one by one, the drafter's compare checks names) | 0 | 18: all are zinc at exactly 0.5 y, where the WHO 10 mg line stops applying (set a1, intended) |
| B → C vetter B module (same table) | 132 (text only: refusal age display, O2) | 0 | 0 |
| C → D + exclusive-bound table edits (O1) | 114 (zinc and vitamin A only, around 0.5 y) | 0 | 0 |

A→B has 70 non-dose→dose changes (levonorgestrel). In every one of them the dose numbers match the base's own reply for that entry id at the same age: **0 differ.**
**Conclusion: no dose number changes in round 21 beyond the intended zinc 0.5 y line.**

### Adversarial calls (round 21 as staged)
- **EC:** "re-dose", "she vomited", "vomiting after the tablet", "double dose", "on rifampicin" and "repeat dose" now give the levonorgestrel reply. Negated phrasings ("no vomiting", "has not vomited", "no double dose") give the *same* reply. That is safe: the reply does not depend on the phrasing, because `applies` on the 3 mg block is age-based and the `when` text carries the condition. These still miss and get a "Listed uses" error: **"enzyme inducers"** and "on enzyme inducers" (the indication says "enzyme-inducing"), "threw up", and a bare "re-dose". "not on enzyme inducers" also errors. That direction is safe.
- **Penicillin:** behaves exactly like metronidazole on 33 phrasings × 2 ages, and metronidazole is unchanged base→patched. Ids (also upper-case, padded, or partial id "wound_prophylaxis_adult") give the dose without a confirm, which is the convention. One pre-existing hole is now copied onto penicillin: **"wound at high risk of infection, no wound" → DOSE**, because `_NEG_RE` only treats "no" as negation at the start of a clause or alone, and the comma does not count (see O3). "…, not a wound" → confirm.
- **Oxytocin** (ages 5, 11.9, 11.99, 11.999, 12, 12.0001, 40): under 12 is refused with pregnant=True; 12 and over gets the dose. `pregnant` must be exactly `True`: 1, "true", "yes", 0 and False are all refused on the direct and stdio paths. Display bug: at **11.999 the refusal says "under age 12 years (person is 12)"** (O2).
- **Zinc:** 0.49 and 0.499 → 10 mg lines. **0.4995 and 0.49999 → "Not covered under age 0.5 years (person is 0.5) … get help"** (the gap, and a misleading display). 0.5, "0.5", 6/12, 26/52 and Decimal/Fraction 0.5 → 20 mg only. 182/365 → 10 mg; 183/365 → 20 mg. "6 months" as a string → "must be numbers", no dose.
- **Bools and types, all four paths** (`probes/paths.py`: direct, `server.call_tool`, built-in stdio, SDK stdio client):

| input | direct / call_tool / built-in | SDK as staged |
|---|---|---|
| weight true / false, weight_kg true | refused (new guard) | **read as 1.0 kg / 0 kg** (CHECK THE WEIGHT / "more than 0" error, no dose) |
| **age_years true** | **DOSE for a 1-year-old** (paracetamol, 10 kg) | same |
| **age_years false** | **DOSE for a newborn** (3.5 kg) | same |
| strength_mg true | dose with "270 tablets of 1 mg" | same |
| pregnant 1 / "true" / "yes" | refused | **pregnant=True → oxytocin dose** |
| weight_confirmed 1 / "true" | gate kept | **gate passed → dose for 60 kg at 5 y** |
| weight "true" / "18 kg", age "6 months" | "must be numbers" | bare pydantic validation error |

## Required fixes
- **R1 – bool age and strengths (all paths).** Refuse `age_years`, `strength_mg` and `strength_per_ml` given as True/False, next to the weight guard (appendix diff A). Before the fix, age_years=True gave a real dose for a 1-year-old. No numeric call changes (B→C: 0 dose-number differences).
- **R2 – SDK path (drafter weak spot 4).** Pass the number and true/false arguments to calc_safety raw (`typing.Any`), as the built-in path does, and copy the whole property schema (type, enum, description) from the built-in schema in `sdk_schema_patch`, so the advertised types stay number/boolean (diff B). Tested with the real mcp 2.3.0 / pydantic 2.13.5 stdio client: all 22 cases give the same reply on all four paths. Other options I weighed: `StrictFloat` would answer with a bare pydantic error instead of the refusal text; `float | bool` would pass True through, but it would also advertise boolean as a valid weight; `Any` + schema copy has neither problem. If the private-attribute schema patch ever fails, the SDK advertises untyped fields; calc_safety still refuses bad input.
- **R3 – do not merge a1 as 0.499 by itself.** It moves the overlap at 0.5 into a refusal band from 0.499 to 0.5. Adopt O1 (keep 0.5 and add `max_age_exclusive: true`). If O1 is not adopted, the lead needs to rule explicitly to accept the gap.
- **R4 – test_round19 live-module check.** Replace the fixed equality with a chain check (diff C). If there is no backup `<name>.before_NNmerge.py` with NN > 19, live must equal round 19's module. Otherwise the first later backup must equal round 19's module, and live must equal the newest round's staged `roundNN_<name>.py`. Checked: it passes on the unmerged base and on the drafter's merged copy (169/169). It fails if the live module or the backup is changed by one line. It needs no edit in later rounds.
- **R5 – if R1/R2 are adopted:** `round21_build.py` must build both modules, and the staged files must be rebuilt. `test_round21_build::test_staged_module_is_live_plus_the_guard_only` and `test_stored_files_equal_build_and_base_shas` fail until then (2 failures seen in my fixed copy). For R2, `round21_merge.py` must also back up `server.py` as `server.before_21merge.py` and copy in `round21_server.py`.

## Optional fixes
- **O1 – exclusive upper bound** (diff A). A spec may carry `max_age_exclusive: true`. Then `max_age_years` is a printed "under X" limit: age ≥ X − 1e-9 is over, using the same tolerance as the min check, so there is no gap and no overlap. `_range_text` then says "to under X", and the refusal says "Only covers age under X". Tested table edits: zinc WHO line 0.5 + flag (set a1 dropped), zinc MSF under-6-months line 0.499→0.5 + flag, vitamin_a_measles_under6m 0.499→0.5 + flag. 0.5 is "6 months" as printed; 0.499 was an encoding. Results: zinc at 0.4995/0.49999 → both 10 mg lines; at 0.5 → 20 mg only. Vitamin A at 0.4995 → under-6-months entry; at 0.5 → 6–11 months. C→D: 0 number changes. Same encoding, to review later for "under" wording: vitamin_a_routine_under6m, vitamin_d_prevention_infant and levothyroxine_3to6m (0.499), plus 4 limits at .49 and 2 at .249/.2499.
- **O2 – refusal age display.** `_fmt_age` shows up to 6 significant figures when rounding would make the age look equal to the limit ("person is 0.4995", "person is 11.999"). Text only; this is the 132 B→C changes.
- **O3 – "no wound".** In `_confirmed`, a requires_any_word directly after "no", "without" or "non" should not count. This is pre-existing (metronidazole); round 21 copies it to penicillin. I checked legit phrasings ("…, no wound infection yet", "wound not infected"): they already fail to match, so the change costs nothing there. Not coded.
- **O4 – EC routing.** Add "or enzyme inducers" to the d1 indication. "inducers" is already in the entry's WHO SmPC warning line, and it adds no digit. Longer term, a separate `match_words` field would route without the long run-on indication that now shows in every levonorgestrel reply and error.

## Proposed tests
`/home/claude/scratch/vet21B/diffs/test_vetB_round21.py` has 20 tests: bool refusals on direct and call_tool; SDK stdio parity with call_tool and that the advertised schema equals the built-in one; zinc with no gap at 0.25 / 0.499 / 0.4995 / 0.49999 / 182/365; 20 mg only at 0.5 / 0.5001 / 183/365 / "0.5"; vitamin A with no gap and no overlap; `_over_max` boundaries; and the 11.999 display. All pass on my fixed copy; 10 fail on round 21 as staged. Whole suite on the fixed copy: 546 passed, 1 skipped, 2 failed (the R5 build checks only).

## What's next
Lead: rule on R1–R5 and O1–O4. The drafter folds the adopted ones into round21_build.py and rebuilds. Then a re-compare and both vets' sign-off before `--merge`.

## New tests that may now be needed
- Once O1 is adopted, a structure test that `max_age_exclusive` is only ever `true`, and only where `max_age_years` is set.
- A test that an exclusive line and a line or entry starting at the same `min_age_years` together cover the boundary age (a whole-table check over all min/max pairs).
- A test that `sdk_schema_patch` returns True in CI, so a silent fallback to untyped fields is caught.

## Possible inaccuracies relied on
- The 1e-9 tolerance and the 6-significant-figure display are my choices (mechanics), not sourced. A design of experiment would not help; they are boundary conventions.
- 0.5 years = "6 months" is a unit reading of the printed limit. 182/365 vs 183/365 shows the edge depends on how a caller converts days.
- The SDK results are for mcp 2.3.0 and pydantic 2.13.5 as installed here; other versions may coerce differently, which is why R2 removes coercion instead of relying on it.
- My compare grid uses median-ish weights, so weight-gated paths are less covered than in the drafter's grid.

## Appendix A – diff of round21_calc_safety.py (R1, O1, O2)
```diff
--- a/tools/data/staging/round21_calc_safety.py
+++ b/tools/data/staging/round21_calc_safety.py (vetter B)
@@ -119,6 +119,15 @@
     return str(int(x)) if x == int(x) else ("%g" % x)
 
 
+def _fmt_age(age, limit):
+    """Age in a refusal (vetter B round 21, O2): as _fmt, but if rounding would make the age look equal to the
+    limit it was refused against (0.4995 -> 'person is 0.5' under a 0.5 limit), up to 6 significant figures."""
+    a = _fmt(age)
+    if limit is not None and float(age) != float(limit) and a == _fmt(limit):
+        return "%.6g" % float(age)
+    return a
+
+
 def _fmt_w(x):
     """Weights in the unit and guard texts (round 19 merge, vetter A O1): under 0.01 kg, 3 significant figures
     (so 3.5 g shows as 0.0035 kg, not 0 kg); otherwise the same as _fmt."""
@@ -128,14 +137,19 @@
 
 
 # ---------------------------------------------------------------- limits
-def _over_max(age, mx):
+def _over_max(age, mx, exclusive=False):
     """True if age is above the maximum age mx.
 
     A maximum with a fractional part >= .98 (e.g. 5.99) means 'under the next
     whole year': age >= ceil(mx) is over, so 5.995 is still covered.
+    exclusive=True (the spec's max_age_exclusive, vetter B round 21): mx is a printed 'under X' limit, so
+    age >= mx is over, with the same 1e-9 tolerance as the min_age check: an entry or line starting at
+    min_age_years == mx picks up exactly where this one stops (no gap, no overlap).
     """
     if mx is None or age is None:
         return False
+    if exclusive:
+        return age >= mx - 1e-9
     if mx - math.floor(mx) >= 0.98 - 1e-9:
         return age >= math.ceil(mx)
     return age > mx
@@ -152,10 +166,12 @@
     this age/weight, else None. Uses only spec's own limits."""
     mn = spec.get("min_age_years")
     if mn is not None and age < mn - 1e-9:
-        return "Not covered under age %s years (person is %s)." % (_fmt(mn), _fmt(age))
+        return "Not covered under age %s years (person is %s)." % (_fmt(mn), _fmt_age(age, mn))
     mx = spec.get("max_age_years")
-    if _over_max(age, mx):
-        return "Not covered above age %s years (person is %s)." % (_fmt(mx), _fmt(age))
+    if _over_max(age, mx, spec.get("max_age_exclusive") is True):
+        if spec.get("max_age_exclusive") is True:
+            return "Only covers age under %s years (person is %s)." % (_fmt(mx), _fmt_age(age, mx))
+        return "Not covered above age %s years (person is %s)." % (_fmt(mx), _fmt_age(age, mx))
     mw = spec.get("min_weight_kg")
     if mw is not None and weight < mw - 1e-9:
         return "Not covered under %s kg (person is %s kg)." % (_fmt(mw), _fmt(weight))
@@ -174,12 +190,13 @@
     """Plain text of an entry's age/weight limits, e.g. 'age 1 to 6.99 years, 15 kg and over'."""
     parts = []
     mn, mx = e.get("min_age_years"), e.get("max_age_years")
+    under = "under " if e.get("max_age_exclusive") is True else ""
     if mn is not None and mx is not None:
-        parts.append("age %s to %s years" % (_fmt(mn), _fmt(mx)))
+        parts.append("age %s to %s%s years" % (_fmt(mn), under, _fmt(mx)))
     elif mn is not None:
         parts.append("age %s years and over" % _fmt(mn))
     elif mx is not None:
-        parts.append("age up to %s years" % _fmt(mx))
+        parts.append("age %s%s years" % (under or "up to ", _fmt(mx)))
     mw, xw = e.get("min_weight_kg"), e.get("max_weight_kg")
     if mw is not None and xw is not None:
         parts.append("%s to under %s kg" % (_fmt(mw), _fmt(xw)))
@@ -202,8 +219,8 @@
     mn, mx = e.get("min_age_years"), e.get("max_age_years")
     if mn is not None and age < mn:
         d = max(d, (mn - age) / max(mn, 1e-3))
-    if mx is not None and _over_max(age, mx):
-        d = max(d, (age - mx) / max(age, 1e-3))
+    if mx is not None and _over_max(age, mx, e.get("max_age_exclusive") is True):
+        d = max(d, (age - mx) / max(age, 1e-3) + (1e-6 if e.get("max_age_exclusive") is True else 0.0))
     mw, xw = e.get("min_weight_kg"), e.get("max_weight_kg")
     if mw is not None and weight < mw:
         d = max(d, (mw - weight) / mw)
@@ -842,6 +859,12 @@
                          "the number on the scale. Call again with weight set to the number exactly as weighed "
                          "and weight_unit. %s" % (weight if isinstance(weight, bool) else weight_kg, _UNIT_HELP),
                 "weight_unit_options": list(WEIGHT_UNITS)}
+    # vetter B round 21 (R1): the same for age and the strength numbers. age_years=True was read as 1 year (a
+    # dose for a 1-year-old), False as a newborn; strength_mg=True as a 1 mg tablet (tablet count off).
+    for _nm, _v in (("age_years", age_years), ("strength_mg", strength_mg), ("strength_per_ml", strength_per_ml)):
+        if isinstance(_v, bool):
+            return {"error": "%s IS NOT A NUMBER - NO DOSE GIVEN. %s was given as true/false (%r), not as a "
+                             "number. Call again with %s set to the number." % (_nm.upper(), _nm, _v, _nm)}
     if weight is not None and weight_kg is not None and weight is not weight_kg:
         same = False
         try:
```

## Appendix B – diff of server.py (R2)
```diff
--- a/tools/homestead_tools/server.py
+++ b/tools/data/staging/round21_server.py (vetter B proposal)
@@ -16,6 +16,7 @@
 import json
 import os
 import sys
+from typing import Any
 
 HERE = os.path.dirname(os.path.abspath(__file__))
 if os.path.dirname(HERE) not in sys.path:
@@ -288,9 +289,9 @@
         params["required"] = list(built["required"])
         params["properties"].pop("weight_kg", None)      # legacy name: accepted, not offered (vetter B O1)
         params["properties"]["weight_unit"]["enum"] = list(built["properties"]["weight_unit"]["enum"])
-        for k, v in built["properties"].items():   # same field descriptions as the built-in schema
-            if k in params["properties"] and v.get("description"):
-                params["properties"][k]["description"] = v["description"]
+        for k, v in built["properties"].items():   # same field schema (type, enum, description) as built-in
+            if k in params["properties"]:
+                params["properties"][k] = json.loads(json.dumps(v))   # vetter B round 21 R2: Any has no type
         return True
     except Exception as e:  # noqa: BLE001 - a schema patch must never stop the server
         sys.stderr.write("SDK schema patch skipped (%s: %s); calc_safety still refuses a missing unit.\n"
@@ -306,11 +307,16 @@
     app = MCPServer(SERVER_NAME, instructions=INSTRUCTIONS, version=SERVER_VERSION)
 
     @app.tool(name="drug_dose", description=TOOL_BY_NAME["drug_dose"]["description"])
-    def _drug_dose(medicine: str, age_years: float, weight: float | None = None,
+    # vetter B round 21 (R2): the number and true/false arguments are passed through RAW (Any), as on the
+    # built-in path. With float/bool annotations pydantic (lax mode) turned JSON true into 1.0 (a 1 kg weight or a
+    # 1-year age) and "yes"/1 into pregnant=True before calc_safety could see them. calc_safety does all the type
+    # checks itself (bool refusal, "must be numbers", pregnant must be exactly True). The advertised schema is
+    # copied from the built-in one by sdk_schema_patch, so the model still sees number/boolean types.
+    def _drug_dose(medicine: str, age_years: Any, weight: Any = None,
                    weight_unit: str | None = None, indication: str | None = None,
-                   route: str | None = None, strength_mg: float | None = None,
-                   strength_per_ml: float | None = None, pregnant: bool | None = None,
-                   weight_confirmed: bool | None = None, weight_kg: float | None = None) -> str:
+                   route: str | None = None, strength_mg: Any = None,
+                   strength_per_ml: Any = None, pregnant: Any = None,
+                   weight_confirmed: Any = None, weight_kg: Any = None) -> str:
         # round 19: weight and weight_unit have Python defaults so a missing one reaches calc_safety's refusal
         # text (the SDK would otherwise answer with a bare validation error). The advertised schema is patched
         # below to mark them required, with the unit enum (lead ruling A R2). weight_kg stays accepted for older
```

## Appendix C – diff of test_round19_unit.py (R4)
```diff
--- a/tools/data/staging/test_round19_unit.py	2026-12-24 13:30:51.335795984 -0500
+++ b/tools/data/staging/test_round19_unit.py	2026-12-24 13:30:51.373922938 -0500
@@ -5,6 +5,7 @@
 import json
 import math
 import os
+import re
 import shutil
 import subprocess
 import sys
@@ -630,9 +631,31 @@
     assert twice == once and (n2, k2, c2) == (0, 0, 0)
 
 
+def _later_backups(live_name):
+    """(round, path) of every <name>.before_<NN>merge.py with NN > 19, oldest first (vetter B round 21)."""
+    stem = live_name[:-3]
+    out = []
+    for f in os.listdir(LIVE_DIR):
+        m = re.match(r"%s\.before_(\d+)[a-z]?merge\.py$" % re.escape(stem), f)
+        if m and int(m.group(1)) > 19:
+            out.append((int(m.group(1)), os.path.join(LIVE_DIR, f)))
+    return sorted(out)
+
+
 def test_merge_live_modules_are_round19():
+    """Round 19's modules went live at the round 19 merge. A later merge that replaces one backs it up as
+    <name>.before_<NN>merge.py (NN > 19): then the first such backup must be the round 19 module (round 19's
+    code is what was replaced, unedited), and the live module must be that newest round's staged
+    roundNN_<name>.py. With no later backup, the live module must still be the round 19 module."""
     if not os.path.exists(_BEFORE):
         pytest.skip("not merged yet")
+    rd = lambda p: open(p, encoding="utf-8").read()  # noqa: E731
     for a, b in (("round19_calc_safety.py", "calc_safety.py"), ("round19_server.py", "server.py")):
-        assert open(os.path.join(HERE, a), encoding="utf-8").read() == \
-            open(os.path.join(LIVE_DIR, b), encoding="utf-8").read(), b
+        later = _later_backups(b)
+        if not later:
+            assert rd(os.path.join(HERE, a)) == rd(os.path.join(LIVE_DIR, b)), b
+            continue
+        assert rd(later[0][1]) == rd(os.path.join(HERE, a)), "%s: first later backup is not round 19's" % b
+        newest = os.path.join(HERE, "round%d_%s" % (later[-1][0], b))
+        assert os.path.exists(newest), "%s: no staged module for the round %d merge" % (b, later[-1][0])
+        assert rd(newest) == rd(os.path.join(LIVE_DIR, b)), "%s: live is not round %d's staged module" % (b, later[-1][0])
```

## Appendix D – table edits tested with O1
```
Table edits tested with the exclusive-bound fix (on the round-21-patched table):
zinc_oral_diarrhoea_child.alternative_doses[0].max_age_exclusive: None -> True
zinc_oral_diarrhoea_child.alternative_doses[0].max_age_years: 0.499 -> 0.5
zinc_oral_diarrhoea_child.alternative_doses[3].max_age_exclusive: None -> True
zinc_oral_diarrhoea_child.alternative_doses[3].max_age_years: 0.499 -> 0.5
vitamin_a_measles_under6m.max_age_years: 0.499 -> 0.5
vitamin_a_measles_under6m.max_age_exclusive: None -> True
```
