"""Round 19 merge: card edits (B R2-R4). Usage: python3 cards_edit.py CARDS_DIR. Idempotent."""
import os, re, sys
root = sys.argv[1]
# mechanical TOOL edit (B R3): anchored to drug_dose(, keyword form; handles "age, weight)" (H511, B R4)
RX = re.compile(r"(drug_dose\([^()]*?,\s*age,\s*weight)(?=\s*[,)])(?!\s*,\s*weight_unit)")
def mech(line):
    if not line.startswith("TOOL"):
        return line, 0
    return RX.subn(r"\1, weight_unit=unit", line)
SPECIFIC = {
 "H088": [
  ("weight in kg. | tools/homestead_tools/README.md; field_notes",
   "weight exactly as read on the scale and its unit (weight_unit kg, lb or g); never convert it. | tools/homestead_tools/README.md; field_notes; calc_safety.py (round 19)"),
  ("STEP | calc pregnant CLI | The command line (calc 3) has no pregnant option. | calc_safety.py; second vetter",
   "STEP | calc pregnant CLI | The command line (calc 3) takes --pregnant for a pregnant person. | calc_safety.py (round 19 merger: the CLI has --pregnant; old text said it had none)"),
  ("drug_dose('misoprostol', 25, 60, 'postpartum haemorrhage', pregnant=True)",
   "drug_dose('misoprostol', 25, 60, 'postpartum haemorrhage', pregnant=True, weight_unit='kg')"),
  ("calc_safety.py MEDICINE AGE_YEARS WEIGHT_KG [INDICATION] [ROUTE].",
   "calc_safety.py MEDICINE AGE_YEARS WEIGHT --unit kg|lb|g [INDICATION] [ROUTE] [--pregnant]."),
  ("WARN | pounds | Writer adaptation: the calculator wants kg; a wrong unit (pounds typed as kg) gives more than double the dose. Convert: kg = lb / 2.2 (writer arithmetic). | writer adaptation",
   "WARN | pounds | Give the number as weighed with weight_unit (kg, lb or g); never convert it yourself, the calculator converts. A wrong unit (pounds sent as kg) gives more than double the dose. A call with no unit gets WEIGHT UNIT MISSING and no dose. | calc_safety.py (round 19)"),
  ('Run: calc_safety.py amoxicillin 4 16 "ear infection".',
   'Run: calc_safety.py amoxicillin 4 16 --unit kg "ear infection".'),
 ],
 "H240": [
  ("FACT | dose calculator | drug_dose(medicine, age_years, weight_kg, indication, route, strength_mg, strength_per_ml, pregnant, weight_confirmed) returns a dose, a \"choose\" list (several uses/routes), a \"confirm\" question, or an error. | [R2],[R3] (VET2: weight_confirmed and confirm added from calc_safety.py 2026-12-24)",
   "FACT | dose calculator | drug_dose(medicine, age_years, weight, indication, route, strength_mg, strength_per_ml, pregnant, weight_confirmed, weight_unit=...) returns a dose, a \"choose\" list, a \"confirm\" question, or an error. | [R2],[R3] (VET2: weight_confirmed and confirm added 2026-12-24; round 19 merger: weight, weight_unit)\n"
   "FACT | dose calculator (cont.) | weight is the number as weighed; weight_unit (kg, lb or g) is required and is best given by name: drug_dose(\"ibuprofen\", 4, 16, weight_unit=\"kg\"). weight_kg is an old name, accepted only with kg. | [R3] (round 19 merger)\n"
   "FACT | no unit | A call with no weight_unit gets \"WEIGHT UNIT MISSING - NO DOSE GIVEN\": ask how the person was weighed and call again with the same number and its unit. kg is never assumed. | [R3] (round 19 merger)"),
  ("STEP | dose 1 | Give the medicine name, age in years and weight in kg (weigh the person; writer adaptation).",
   "STEP | dose 1 | Give the medicine name, age in years, and the weight as read on the scale with its unit (kg, lb or g); do not convert it (weigh the person; writer adaptation)."),
  ('call drug_dose("ibuprofen", 4, 16), pick',
   'call drug_dose("ibuprofen", 4, 16, weight_unit="kg"), pick'),
  ("A weight unusual for the age is held back until the indication carries the clause \"weight confirmed\" (after re-weighing). | [R3],[R6]",
   "A weight unusual for the age is held back until the indication carries the clause \"weight confirmed\" (after re-weighing and re-checking the number and its unit). | [R3],[R6]"),
  ("Second vetter ran it 2026-12-24: drug_dose(\"ibuprofen\",4,16) now returns \"choose\"; with indication=\"ibuprofen_oral_child\" it returns that entry (Provisional). | [R3] + vetter check",
   "Round 19 merger re-ran it 2026-12-24: drug_dose(\"ibuprofen\", 4, 16, weight_unit=\"kg\") returns \"choose\"; with indication=\"ibuprofen_oral_child\" it returns that entry (Provisional). | [R3] + merger check"),
 ],
 "H461": [
  ("(drug_dose(name, age, weight, indication)); keep a current weight for every family member, and weigh children often.",
   "(drug_dose(name, age, weight, weight_unit=unit, indication=use)); keep a current weight for every family member with the unit it was weighed in (kg, lb or g), and weigh children often."),
 ],
}
before = after = files = 0
for dp, _, fs in os.walk(root):
    for f in fs:
        if not f.endswith(".md"):
            continue
        p = os.path.join(dp, f)
        s = open(p, encoding="utf-8").read()
        before += len(re.findall(r"drug_dose\([^()]*?,\s*age,\s*weight\s*[,)]", s))
        t = s
        cid = f[:-3]
        for old, new in SPECIFIC.get(cid, []):
            if new.split("\n")[0] in t:
                continue
            assert t.count(old) == 1, (cid, old[:60])
            t = t.replace(old, new)
        lines, n = [], 0
        for ln in t.split("\n"):
            ln2, k = mech(ln)
            lines.append(ln2); n += k
        t = "\n".join(lines)
        after += n
        if t != s:
            files += 1
            open(p, "w", encoding="utf-8").write(t)
print("age, weight call texts found: %d; TOOL texts edited: %d; files changed: %d" % (before, after, files))
