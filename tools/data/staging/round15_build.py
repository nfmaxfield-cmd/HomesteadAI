"""Round 15 medicine DRAFTER build script (2026-12-24). STAGING ONLY - NOT merged, NOT vetted.

Item (the only one this round, lead ruling round 15): WHO Prequalification (WHO-PQ) isoniazid/rifampicin (HR)
75/150 continuation-phase weight bands, WHOPAR TB068 part 4 v2 (Lupin, July 2025) and TB085 part 4 'WHO-recomm'
(September 2025), added as ALTERNATIVES (append only) on the 4 live hr_fdc_tb_continuation_* adult-tablet entries.
Adult use is an INFERENCE (lead ruling): (1) the HR sheets say 'patients weighing 25 kg or over' with no age limit;
(2) the same publisher's companion HRZE sheets TB090 and TB070 state 'adults and children weighing more than 25 kg'
with the same band scheme (25 / 30 / 35 / 65 kg edges, 2 / 3 / 4 / 5 tablets).
Rows (each sheet read twice by the drafter, two fetches with different prompts, all four reads agree):
  'Less than 25 kg' alternative formulation; '25 to less than 30 kg' 150 mg/300 mg 2; '30 to less than 35 kg'
  225 mg/450 mg 3; '35 to less than 65 kg' 300 mg/600 mg 4; '65 kg and over' 375 mg/750 mg 5.
Each row is clipped to the entry's own band. Where WHO-PQ agrees with the live main dose (55 to under 65 kg: 4 = 4)
it is a warning, not a duplicate alternative. All entries stay Provisional.

Patch format and guards = round 14 after its merge (B1-B8, copied verbatim): ONLY 'append' (no 'set', no
'set_items'), patch items may hold only 'id' and 'append', no live value changes.

  python3 round15_build.py                  # write round15_live_patch.json, then validate + report + smoke
  python3 round15_build.py --validate-only  # validate the existing round15_live_patch.json only (writes nothing)

Two independent vetters must check round 15 before any merge (CLAUDE.md, Vetting).
After a merge, set ROUND15_BASE=<pre-merge backup> to re-validate the drafted state.
"""
import json, os, sys, copy, tempfile, subprocess, hashlib

D = "2026-12-24"
EX = " [fetch-tool excerpt; the fetch tool returns a model summary, not raw page text]"
W15 = " (drafter round 15, 2026-12-24)"
HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.abspath(os.path.join(HERE, "..", ".."))
LIVE_PATH = os.environ.get("ROUND15_BASE") or os.path.join(HERE, "..", "drug_doses.json")
OUT_PATH = os.path.join(HERE, "round15_live_patch.json")

U68 = "https://extranet.who.int/prequal/sites/default/files/whopar_files/TB068part4v2_1.pdf"
U85 = "https://extranet.who.int/prequal/sites/default/files/whopar_files/TB085part4_WHO-recomm.pdf"
U70 = "https://extranet.who.int/prequal/sites/default/files/whopar_files/TB070part4.pdf"
U90 = "https://extranet.who.int/prequal/sites/default/files/whopar_files/TB090part4v1.pdf"
ROWS = ("'Less than 25 kg' | 'An alternative formulation should be used to supply the appropriate dose'; "
        "'25 to less than 30 kg' | '150 mg/300 mg' | '2'; '30 to less than 35 kg' | '225 mg/450 mg' | '3'; "
        "'35 to less than 65 kg' | '300 mg/600 mg' | '4'; '65 kg and over' | '375 mg/750 mg' | '5'")
S68 = {
    "source": ("WHO Prequalification (WHO-PQ), WHOPAR TB068 part 4 v2, isoniazid/rifampicin 75 mg/150 mg tablets (Lupin "
               "Ltd., Mumbai), date of revision July 2025, sections 2, 4.1 and 4.2 (read twice by drafter round 15, two "
               "fetches, different prompts; the reads agree)"),
    "url": U68,
    "quote": ("4.2: '[TB068 trade name] is taken once daily in the following doses.' Table (weight | isoniazid/rifampicin "
              "| tablets): %s. 4.1: 'is indicated in patients weighing 25 kg or over' for the treatment of tuberculosis "
              "due to Mycobacterium tuberculosis; 'It is also indicated for the prevention of tuberculosis in persons at "
              "risk.' 4.2: 'For the subsequent continuation phase of treatment, [TB068 trade name] is used alone'; "
              "'Treatment is normally given for a total of 4 or 6 months, depending on the regimen.' Section 2: 'Each "
              "film-coated tablet contains 150 mg rifampicin and 75 mg isoniazid.' 'adults', 'children', 'paediatric' and "
              "'elderly' do not appear in 4.1-4.2.%s" % (ROWS, EX)),
    "tier": 1, "date": D}
S85 = {
    "source": ("WHO Prequalification (WHO-PQ), WHOPAR TB085 part 4 'WHO-recomm' (WHO-recommended text), isoniazid/"
               "rifampicin tablet 75mg/150mg, date of revision September 2025, manufacturer not named (deferred to WHOPAR "
               "part 1), sections 2, 4.1 and 4.2 (read twice by drafter round 15; the reads agree); fetch tool served a "
               "stored copy dated 2026-12-23"),
    "url": U85,
    "quote": ("4.2: '[Isoniazid/Rifampicin tablet 75mg/150mg] is taken once daily in the following doses.' Table (\"Patient's "
              "weight\" | 'Daily dose of isoniazid/rifampicin' | 'Number of ... tablets'): %s. 4.1 (fetch-tool paraphrase): "
              "indicated for tuberculosis due to Mycobacterium tuberculosis in patients weighing 25 kg or over, and for "
              "prevention in persons at risk. 4.2 (paraphrase): for the continuation phase the tablet is used alone; "
              "treatment usually runs 4 or 6 months in total. 'adults', 'children', 'paediatric' and 'adolescent' do not "
              "appear in 4.1-4.2.%s" % (ROWS, EX)),
    "tier": 1, "date": D}
S70 = {
    "source": ("WHO-PQ WHOPAR TB070 part 4 (Lupin Limited), HRZE 275/75/400/150 tablets, date of revision July 2022, section "
               "4.2 (re-read once by drafter round 15). Companion HRZE sheet: cited here ONLY as fact (2) of the adult-use "
               "inference; no HR count comes from it"),
    "url": U70,
    "quote": ("4.2: 'Typical recommended doses for initial (intensive phase) treatment in adults and children weighing more "
              "than 25 kg:' '25–29.9 kg' '2 tablets once daily'; '30–34.9 kg' '3 tablets once daily'; '35–64.9 kg' '4 "
              "tablets once daily'; '65 kg and over' '5 tablets once daily'.%s" % EX),
    "tier": 1, "date": D}
S90 = {
    "source": ("WHO-PQ WHOPAR TB090 part 4, HRZE 275/75/400/150 tablets, date of revision March 2026, section 4.2 (re-read "
               "once by drafter round 15; fetch tool served a stored copy dated 2026-12-22). Companion HRZE sheet: cited "
               "here ONLY as fact (2) of the adult-use inference; no HR count comes from it"),
    "url": U90,
    "quote": ("4.2: 'Typical recommended doses for initial (intensive phase) treatment in adults and children weighing more "
              "than 25 kg:' '25–29.9 kg' : '2 tablets once daily'; '30–34.9 kg' : '3 tablets once daily'; '35–64.9 kg' : "
              "'4 tablets once daily'; '65 kg and over' : '5 tablets once daily'. Paraphrase: the intensive phase normally "
              "lasts 2 months and is generally followed by a continuation phase of isoniazid and rifampicin.%s" % EX),
    "tier": 1, "date": D}
INFER = ("inference (adult use; lead ruling round 15): the WHO-PQ HR 75/150 bands apply to adults. Facts it rests on: (1) "
         "TB068 and TB085 section 4.1 say 'patients weighing 25 kg or over' and print no age limit ('adults', 'children', "
         "'paediatric' do not appear in 4.1-4.2); (2) the same publisher's companion HRZE 75/150/400/275 sheets TB090 and "
         "TB070 (TB070 is Lupin, the same maker as TB068) print 'adults and children weighing more than 25 kg' with the "
         "same band edges (25, 30, 35, 65 kg) and the same counts (2, 3, 4, 5), and TB090 says the intensive phase is "
         "generally followed by isoniazid and rifampicin. Not printed on the HR sheets themselves.")
WHEN = ("patients weighing 25 kg or over (WHO-PQ TB068/TB085 section 4.1; no age limit printed), continuation phase; adult "
        "use is an inference (same publisher's HRZE sheets TB090/TB070 print 'adults and children weighing more than 25 "
        "kg' with the same bands). Product-specific WHO-PQ text for prequalified HR 75/150 tablets, not WHO handbook "
        "Table A4.1")
DUR = ("'Treatment is normally given for a total of 4 or 6 months, depending on the regimen' (WHO-PQ TB068 section 4.2; "
       "total for both phases).")
TIER15 = ("Drafter round 15: WHO-PQ TB068 and TB085 entered as Tier 1 (WHO document; vetter B round 14 ruling R1). WHO-PQ "
          "(TB068, TB085, TB070, TB090) and WHO Table 5.7 count as ONE publisher (WHO) for agreement counting (R2). TB085 "
          "names no maker and may be WHO's template text for the same scheme, so the two HR sheets confirm the read, not "
          "the fact. MSF/PIH (the live main dose) differs at most bands. Status stays Provisional.")
EDGE15 = ("Band edges: printed on the HR sheets as '25 to less than 30 kg', '30 to less than 35 kg', '35 to less than 65 "
          "kg', '65 kg and over' and 'Less than 25 kg' (alternative formulation): no drafter choice needed. Each row is "
          "clipped to this entry's own band. A design of experiment would not help: these are printed bands.")
NOTE15 = ("Drafter round 15 2026-12-24: TB068 part 4 v2 and TB085 part 4 section 4.2 each read twice (four fetches, two "
          "prompts per sheet); all four reads gave the same five rows (band, mg, tablets), the same 'patients weighing 25 kg "
          "or over' wording and 'used alone' for the continuation phase. TB090 and TB070 section 4.2 re-read once each: "
          "same 'adults and children weighing more than 25 kg' lead-in and same rows as already live on the HRZE entries. "
          "This supersedes the 'Lead for the next round (vetter B round 14, M3)' note on this entry: the lead ruled "
          "(round 15) that the bands may be added as an alternative with adult use labelled as an inference.")
PREV15 = ("Lead only, NOT drafted (drafter round 15): TB068/TB085 also indicate the tablet 'for the prevention of "
          "tuberculosis in persons at risk', 'taken alone once daily for 3 months' at the treatment doses. Not added as a "
          "dose here (this entry is TB treatment, continuation phase; prevention is a different use and was outside the "
          "round-15 brief). Next-round candidate for a separate HR prevention entry, two vetters.")


def ALT(label, when, url, quote, **kw):
    a = dict(label=label, when=when, dose_mg_per_kg=None, frequency=None, max_single_dose_mg=None, max_daily_mg=None,
             max_daily_mg_per_kg=None, duration=None, fixed_dose=None, source_url=url, quote=quote, min_age_years=None,
             max_age_years=None, min_weight_kg=None, max_weight_kg=None, covers_outside_main=False)
    a.update(kw)
    return a


def live():
    return json.load(open(LIVE_PATH, encoding="utf-8"))


LIVE = live()
E = {e["id"]: e for e in LIVE["entries"]}

# Live facts each disagreement relies on (asserted, so a changed live table stops the build).
LIVE_MAIN = {
 "hr_fdc_tb_continuation_25to29kg": "25 to under 30 kg: 2 adult HR tablets (isoniazid 75 mg / rifampicin 150 mg) once daily (WHO handbook 2022 Table 5.7",
 "hr_fdc_tb_continuation_30to34kg": "30 to under 35 kg: 2 tablets once daily (MSF/PIH Appendix 13).",
 "hr_fdc_tb_continuation_35to54kg": "35 to under 55 kg: 3 tablets once daily (MSF/PIH Appendix 13).",
 "hr_fdc_tb_continuation_55kg": "55 kg and over: 4 tablets once daily (MSF/PIH Appendix 13).",
}
BANDS = {"hr_fdc_tb_continuation_25to29kg": (25, 30), "hr_fdc_tb_continuation_30to34kg": (30, 35),
         "hr_fdc_tb_continuation_35to54kg": (35, 55), "hr_fdc_tb_continuation_55kg": (55, None)}
for eid, txt in LIVE_MAIN.items():
    e = E[eid]
    assert e["fixed_dose"].startswith(txt), eid
    assert e["status"] == "Provisional", eid
    assert (e["min_weight_kg"], e["max_weight_kg"]) == BANDS[eid], eid
    assert not any("prequal" in s["url"] for s in e["sources"]), eid  # nothing WHO-PQ live on HR yet
assert E["hr_fdc_tb_continuation_25to29kg"]["max_age_years"] == 19.99
a0 = E["hr_fdc_tb_continuation_25to29kg"]["alternative_doses"][0]
assert a0["fixed_dose"].startswith("25 to under 30 kg: 3 adult HR 75/150 tablets") and a0["covers_outside_main"] is True
for eid, n in (("hr_fdc_tb_continuation_30to34kg", "3"), ("hr_fdc_tb_continuation_35to54kg", "4"),
               ("hr_fdc_tb_continuation_55kg", "5")):
    a = E[eid]["alternative_doses"][0]
    assert a["max_age_years"] == 19.99 and ": %s adult HR 75/150 tablets" % n in a["fixed_dose"], eid
assert E["hr_fdc_tb_continuation_55kg"]["alternative_doses"][0]["min_weight_kg"] == 65
for eid in ("hr_fdc_tb_continuation_25to29kg",):
    assert "SHINE" in E[eid]["warnings"][3] and "2 tablets in both phases" in E[eid]["warnings"][3]
for eid in ("hr_fdc_tb_continuation_30to34kg", "hr_fdc_tb_continuation_35to54kg"):
    assert "continuation HR 75/150 2 tablets" in E[eid]["disagreements"][0], eid
assert E["hr_fdc_tb_continuation_25to29kg"]["warnings"][16].startswith("Age gate (drafter round 13")
assert "only dose read for this weight that is not limited to children/adolescents" in E["hr_fdc_tb_continuation_25to29kg"]["warnings"][16]
assert E["hr_fdc_tb_continuation_25to29kg"]["warnings"][17].startswith("Age 20 and over, 25 to under 30 kg")

# (entry id, alt lo, alt hi, printed row, tablets, printed mg, covers_outside_main)
HR = [
 ("hr_fdc_tb_continuation_25to29kg", 25, 30, "25 to less than 30 kg", 2, "150 mg/300 mg", True),
 ("hr_fdc_tb_continuation_30to34kg", 30, 35, "30 to less than 35 kg", 3, "225 mg/450 mg", False),
 ("hr_fdc_tb_continuation_35to54kg", 35, 55, "35 to less than 65 kg", 4, "300 mg/600 mg", False),
 ("hr_fdc_tb_continuation_55kg", 65, None, "65 kg and over", 5, "375 mg/750 mg", False),
]

DIS = {
 "hr_fdc_tb_continuation_25to29kg": [
   "25 to under 30 kg, continuation phase (include-all, drafter round 15): WHO-PQ TB068/TB085 '25 to less than 30 kg' 2 "
   "HR 75/150 tablets (patients 25 kg or over; adult use by inference) differs from MSF/PIH Appendix 13 22-29 kg row (3 "
   "tablets, any age) by one tablet. It gives the same count as the live WHO Table 5.7 main dose (2; child/adolescent "
   "table, age-gated 19.99) and the SHINE paper row 25.0-36.9 kg (2; children's trial, unverified copy). Both kept, "
   "neither ranked (a tablet count, not a limit)."],
 "hr_fdc_tb_continuation_30to34kg": [
   "30 to under 35 kg, continuation phase (include-all, drafter round 15): WHO-PQ TB068/TB085 '30 to less than 35 kg' 3 HR "
   "75/150 tablets (patients 25 kg or over; adult use by inference) differs from the live MSF/PIH main dose (2 tablets) "
   "and from the SHINE paper row 25.0-36.9 kg (2; children's trial, unverified copy); it agrees with WHO Table 5.7 (3; "
   "child/adolescent table, age-gated 19.99). Unlike Table 5.7, the WHO-PQ row has no age gate: from age 20 it shows "
   "applies True. Different uses and band layouts; all kept, neither ranked."],
 "hr_fdc_tb_continuation_35to54kg": [
   "35 to under 55 kg, continuation phase (include-all, drafter round 15): WHO-PQ TB068/TB085 '35 to less than 65 kg' 4 HR "
   "75/150 tablets (patients 25 kg or over; adult use by inference) differs from the live MSF/PIH main dose (3 tablets, "
   "35-39 and 40-54 kg rows) and, at 35 to 36.9 kg, from the SHINE paper row 25.0-36.9 kg (2; children's trial, "
   "unverified copy); it agrees with WHO Table 5.7 (4 at 35-<50 and 50-<65 kg; child/adolescent table, age-gated 19.99). "
   "The WHO-PQ row has no age gate. Different uses and band layouts; all kept, neither ranked."],
 "hr_fdc_tb_continuation_55kg": [
   "65 kg and over, continuation phase (include-all, drafter round 15): WHO-PQ TB068/TB085 '65 kg and over' 5 HR 75/150 "
   "tablets (patients 25 kg or over; adult use by inference) differs from the live MSF/PIH main dose (4 tablets, 55-70 "
   "and over 70 kg rows) and agrees with WHO Table 5.7 (5 at >=65 kg; child/adolescent table, age-gated 19.99). The "
   "WHO-PQ row has no age gate. Both kept, neither ranked."],
}
EXTRA_W = {
 "hr_fdc_tb_continuation_25to29kg": [
   "Adults (age 20 and over) at 25 to under 30 kg now get TWO unranked continuation doses on the calculator's first call, "
   "both marked as covering ages outside the WHO Table 5.7 main dose: MSF/PIH Appendix 13 (3 adult HR 75/150 tablets, "
   "22-29 kg row) and WHO-PQ TB068/TB085 (2 HR 75/150 tablets, patients 25 kg or over; adult use by inference). Under 20 "
   "the WHO-PQ count equals the WHO Table 5.7 main dose (2). This supersedes the sentence 'This is the only dose read for "
   "this weight that is not limited to children/adolescents' in the age-gate warning and 'the MSF/PIH row as the dose' "
   "in the age-20 warning; old text kept as is." + W15],
 "hr_fdc_tb_continuation_30to34kg": [
   "From age 20 the WHO Table 5.7 alternative still shows applies False (child/adolescent table); the WHO-PQ TB068/TB085 "
   "alternative (3 tablets, no age limit printed, adult use by inference) shows applies True. The main dose (MSF/PIH, 2 "
   "tablets) is unchanged." + W15],
 "hr_fdc_tb_continuation_35to54kg": [
   "From age 20 the WHO Table 5.7 alternative still shows applies False; the WHO-PQ TB068/TB085 alternative (4 tablets, "
   "no age limit printed, adult use by inference) shows applies True. The main dose (MSF/PIH, 3 tablets) is unchanged." + W15],
 "hr_fdc_tb_continuation_55kg": [
   "55 to under 65 kg: WHO-PQ TB068/TB085 '35 to less than 65 kg' 4 HR 75/150 tablets ('300 mg/600 mg') AGREES with the "
   "live MSF/PIH main dose (4 tablets) and with WHO Table 5.7 (50-<65 kg, 4); recorded here, not as a duplicate "
   "alternative. From 65 kg WHO-PQ prints 5 tablets (see alternatives)." + W15],
}

PATCHES = []
for eid, lo, hi, row, n, mg, cov in HR:
    band = ("%d to under %d kg" % (lo, hi)) if hi is not None else ("%d kg and over" % lo)
    when = WHEN + ("; also given for age 20 and over, where the WHO child/adolescent main dose is withheld (drafter "
                   "round 15)" if cov else "")
    alt = ALT("WHO-PQ TB068/TB085 section 4.2 (patients 25 kg or over; adult use by inference): %d tablets" % n, when, U68,
              "WHO-PQ TB068 part 4 v2 section 4.2 (TB085 prints the same row): '%s' | '%s' | '%d'. 4.1: 'patients "
              "weighing 25 kg or over'%s" % (row, mg, n, EX),
              fixed_dose="%s: %d HR 75/150 tablets once daily (isoniazid/rifampicin %s), continuation phase (WHO-PQ "
                         "TB068/TB085 section 4.2, row '%s')." % (band, n, mg, row),
              frequency="once daily", duration=DUR, min_weight_kg=lo, max_weight_kg=hi, covers_outside_main=cov)
    PATCHES.append({"id": eid, "append": {
        "alternative_doses": [alt],
        "disagreements": DIS[eid],
        "warnings": EXTRA_W[eid] + [INFER + W15],
        "sources": [S68, S85, S70, S90],
        "field_notes": [NOTE15, TIER15, EDGE15, PREV15,
                        "Drafter round 15: append only; no live value edited. Status stays Provisional."]}})

PATCH = {
 "title": "Proposed patch to live tools/data/drug_doses.json from round 15 drafter (2026-12-24). NOT applied. Apply only after both round 15 vets.",
 "how_to_apply": ("Find each live entry by id. 'append': add each list item to the named list field. Round 15 has no 'set' "
                  "and no 'set_items': no live value changes, nothing is removed, no new entries. WHO-PQ HR 75/150 "
                  "continuation bands (TB068/TB085) added as alternatives; adult use is a labelled inference."),
 "patches": PATCHES,
}


# ================================================================== apply + validate (never writes the live table)
def _same(a, b):
    """Type-strict equality (merge fix B4, vetter B round 13): False != 0, 1 != 1.0, None only equals None."""
    return json.dumps(a, sort_keys=True) == json.dumps(b, sort_keys=True)


def apply_patch(live_t, patch):
    """Apply the patch to a deep copy. Hardened at merge (vetter B round 13, B1-B5): an index must be a real
    int with 0 <= index < len (B1); a dict edit never writes a key that is not in 'expect' (B2); every scalar
    'set' needs a matching 'set_expect' (B3); all comparisons are type-strict (B4); on ANY error the copy is
    discarded and None is returned with the errors, so a partly applied copy can never be used (B5)."""
    tmp = copy.deepcopy(live_t)
    ids = {e["id"]: e for e in tmp["entries"]}
    errs = []
    for p in patch["patches"]:
        if p["id"] not in ids:
            errs.append("patch id not live: %s" % p["id"]); continue
        if p.get("archive_and_remove"):
            errs.append("round 15 removes nothing: %s" % p["id"]); continue
        e = ids[p["id"]]
        for k, v in p.get("set", {}).items():
            if isinstance(e.get(k), (list, dict)):
                errs.append("%s: 'set' on list/dict field %s (use set_items)" % (p["id"], k)); continue
            if k not in p.get("set_expect", {}) or not _same(e.get(k, "<absent>"), p["set_expect"][k]):
                errs.append("%s: set %s: set_expect missing or does not match live" % (p["id"], k)); continue
            e[k] = v
        for si in p.get("set_items", []):
            lst, i = e.get(si.get("field")), si.get("index")
            if not isinstance(lst, list) or type(i) is not int or not 0 <= i < len(lst):
                errs.append("%s: set_items %s[%r] missing or bad index" % (p["id"], si.get("field"), i)); continue
            item, exp = lst[i], si.get("expect")
            if isinstance(exp, str):
                if not isinstance(item, str) or item != exp or "replace" not in si or "set" in si:
                    errs.append("%s: set_items %s[%d] expect mismatch" % (p["id"], si["field"], i)); continue
                lst[i] = si["replace"]
            elif isinstance(exp, dict):
                if (not isinstance(item, dict) or "set" not in si or "replace" in si
                        or any(not _same(item.get(k, "<missing>"), v) for k, v in exp.items())):
                    errs.append("%s: set_items %s[%d] expect mismatch" % (p["id"], si["field"], i)); continue
                if set(si["set"]) - set(exp):
                    errs.append("%s: set_items %s[%d] sets keys not in expect" % (p["id"], si["field"], i)); continue
                for k, v in si["set"].items():
                    item[k] = v
            else:
                errs.append("%s: set_items %s[%d] expect must be a string or dict" % (p["id"], si["field"], i)); continue
        for k, v in p.get("append", {}).items():
            if not isinstance(e.setdefault(k, []), list):
                errs.append("%s: append to non-list %s" % (p["id"], k)); continue
            e[k] += copy.deepcopy(v)
    if errs:
        return None, errs
    return tmp, errs


def _fmt(v):
    s = json.dumps(v, ensure_ascii=False)
    return s if len(s) <= 90 else s[:60] + " ... " + s[-25:]


def diff_live(live_t, tmp, patch):
    """Every live value that changed (excluding appended items), as (id, path, old, new)."""
    out = []
    pids = {p["id"] for p in patch["patches"]}
    T = {e["id"]: e for e in tmp["entries"]}
    for old in live_t["entries"]:
        new = T.get(old["id"])
        if new is None:
            out.append((old["id"], "<entry>", "present", "MISSING")); continue
        if old["id"] not in pids:
            if new != old:
                out.append((old["id"], "<entry>", "unpatched entry changed", "!"))
            continue
        for k in set(old) | set(new):
            ov, nv = old.get(k, "<absent>"), new.get(k, "<absent>")
            if isinstance(ov, list) and isinstance(nv, list):
                if len(nv) < len(ov):
                    out.append((old["id"], k, "len %d" % len(ov), "len %d" % len(nv)))
                for i, oi in enumerate(ov[:len(nv)]):
                    ni = nv[i]
                    if oi == ni:
                        continue
                    if isinstance(oi, dict) and isinstance(ni, dict):
                        for kk in sorted(set(oi) | set(ni)):
                            if oi.get(kk, "<absent>") != ni.get(kk, "<absent>"):
                                out.append((old["id"], "%s[%d].%s" % (k, i, kk), oi.get(kk, "<absent>"), ni.get(kk, "<absent>")))
                    else:
                        out.append((old["id"], "%s[%d]" % (k, i), oi, ni))
            elif ov != nv and not (ov == "<absent>" and isinstance(nv, list)):
                out.append((old["id"], k, ov, nv))
    return out


def declared(patch):
    s = set()
    for p in patch["patches"]:
        for k in p.get("set", {}):
            s.add((p["id"], k))
        for si in p.get("set_items", []):
            if isinstance(si["expect"], str):
                s.add((p["id"], "%s[%d]" % (si["field"], si["index"])))
            else:
                for k in si["set"]:
                    s.add((p["id"], "%s[%d].%s" % (si["field"], si["index"], k)))
    return s


ALLOWED_PATCH_KEYS = {"id", "append"}  # merge fix B7 (vetter B round 14), kept: round 15 is append-only


def shape_errors(patch):
    """Merge fixes B6/B7 (vetter B round 14): every patch item may hold only 'id' and 'append' (so 'set',
    'set_expect', 'set_items', 'archive_and_remove', 'remove' and typos such as 'apend' are all refused),
    'append' must be a dict of lists, and nothing may be declared as a live change. Checked inside check(),
    so the guard holds wherever check() is called (build script, merge script, tests)."""
    errs = []
    if not isinstance(patch, dict) or not isinstance(patch.get("patches"), list):
        return ["patch has no 'patches' list"]
    for n, p in enumerate(patch["patches"]):
        if not isinstance(p, dict) or not isinstance(p.get("id"), str):
            errs.append("patch %d: not a dict with a string id" % n); continue
        bad = sorted(set(p) - ALLOWED_PATCH_KEYS)
        if bad:
            errs.append("%s: round 15 is append-only; keys not allowed: %s" % (p["id"], bad))
        ap = p.get("append")
        if not isinstance(ap, dict) or not ap or any(not isinstance(v, list) for v in ap.values()):
            errs.append("%s: 'append' must be a non-empty dict of lists" % p["id"])
    try:
        dec = declared(patch)
    except Exception as ex:  # malformed set_items: still refused
        dec = {("?", "malformed set_items: %r" % ex)}
    if dec:
        errs.append("round 15 is append-only but declares set/set_items: %s" % sorted(dec))
    return errs


def check(live_t, patch):
    sys.path.insert(0, TOOLS)
    from homestead_tools.test_structure import validate
    errs = shape_errors(patch)  # B6/B7: refuse before anything is applied
    if errs:
        return errs, None, []
    tmp, errs = apply_patch(live_t, patch)
    if tmp is None:  # B5: never validate, diff or use a partly applied copy
        return errs, None, []
    errs += validate(tmp, allow_test=False)
    ids = [p["id"] for p in patch["patches"]]
    errs += ["duplicate patch id %s" % i for i in set(ids) if ids.count(i) > 1]
    L = {e["id"]: e for e in live_t["entries"]}
    for p in patch["patches"]:
        for s in p.get("append", {}).get("sources", []):
            if s["date"] != D:
                errs.append("%s: new source date not %s" % (p["id"], D))
        urls = {s["url"] for s in p.get("append", {}).get("sources", [])} | {s["url"] for s in L[p["id"]]["sources"]}
        for a in p.get("append", {}).get("alternative_doses", []):
            if a["source_url"] not in urls:
                errs.append("%s: alternative source_url not among the entry's sources: %s" % (p["id"], a["source_url"]))
        if L[p["id"]]["status"] != "Provisional":
            errs.append("%s: live status not Provisional" % p["id"])
    if len(tmp["entries"]) != len(live_t["entries"]):
        errs.append("entry count changed")
    changes = diff_live(live_t, tmp, patch)
    got = {(i, path) for i, path, _, _ in changes}
    want = declared(patch)
    if got != want:
        errs.append("live changes differ from declared set/set_items: extra %s missing %s" % (sorted(got - want), sorted(want - got)))
    return errs, tmp, changes



IND = "tuberculosis continuation phase fixed-dose combination"
SMOKE = [("HR fixed-dose combination", a, w, IND) for a in (15, 40)
         for w in (24.99, 25, 27, 29.99, 30, 32, 34.99, 35, 37, 50, 54.99, 55, 60, 64.99, 65, 70)]


def smoke(tmp):
    with tempfile.TemporaryDirectory() as d:
        json.dump(tmp, open(os.path.join(d, "drug_doses.json"), "w"), ensure_ascii=False)
        code = ("import json,sys; sys.path.insert(0, %r)\nfrom homestead_tools.calc_safety import drug_dose\n"
                "for m,a,w,i in json.loads(sys.argv[1]):\n"
                "    r = drug_dose(m, a, w, indication=i)\n"
                "    keep = {}\n"
                "    if 'use_instead' in r: keep['use_instead'] = [x['id'] for x in r['use_instead']]\n"
                "    if 'doses' in r: keep['doses'] = [x.get('label')[:40] for x in r['doses']]\n"
                "    keep.update({k: r.get(k) for k in ('id','main_dose_withheld','error','fixed_dose') if r.get(k) is not None})\n"
                "    alts = [(x.get('label')[:40], x.get('applies')) for x in (r.get('other_doses') or []) if isinstance(x, dict)]\n"
                "    print(a, w, '->', json.dumps(keep, ensure_ascii=False)[:260], '| alts:', alts)\n") % TOOLS
        env = dict(os.environ, HOMESTEAD_TOOLDATA=d)
        p = subprocess.run([sys.executable, "-c", code, json.dumps(SMOKE)], env=env, capture_output=True, text=True)
        print(p.stdout + p.stderr)


if __name__ == "__main__":
    h0 = hashlib.sha256(open(LIVE_PATH, "rb").read()).hexdigest()
    pre = []
    if "--validate-only" in sys.argv:
        patch = json.load(open(OUT_PATH, encoding="utf-8"))
        if json.dumps(patch, sort_keys=True) != json.dumps(PATCH, sort_keys=True):  # merge fix B8: an error
            pre.append("stored round15_live_patch.json differs from the PATCH this script builds")
    else:
        patch = PATCH
        json.dump(PATCH, open(OUT_PATH, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
        print("wrote", OUT_PATH)
    errs, tmp, changes = check(LIVE, patch)  # B6/B7 guard now inside check()
    errs = pre + errs
    print("%d patches; validate() on live+round15 temp copy: %s" % (len(patch["patches"]), "no errors" if not errs else "%d errors" % len(errs)))
    for m in errs:
        print("  ", m)
    print("LIVE FIELDS THAT CHANGE (old -> new), %d:" % len(changes))
    for i, path, o, n in changes:
        print("  %s  %s: %s -> %s" % (i, path, _fmt(o), _fmt(n)))
    na = sum(len(v) for p in patch["patches"] for v in p.get("append", {}).values())
    print("appended list items: %d (no live item removed)" % na)
    if tmp is not None:
        smoke(tmp)
    assert hashlib.sha256(open(LIVE_PATH, "rb").read()).hexdigest() == h0, "live table changed!"
    print("live drug_doses.json NOT written (hash unchanged %s)." % h0[:16])
    sys.exit(1 if errs else 0)
