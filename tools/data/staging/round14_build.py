"""Round 14 medicine DRAFTER build script (2026-12-24). STAGING ONLY - NOT merged, NOT vetted.

Item (the only one this round): WHO Module 4 operational handbook Annex 4 Table A4.1 adult TB weight bands for
HRZE 75/150/400/275 and HR 75/150, to be added as alternatives (append only) on the live adult-tablet TB entries.

RESULT OF THE READ: Table A4.1 could NOT be read this round -> GAP on every band (no A4.1 number is drafted):
  - 8 searches never returned the 2025 accessible Module 4 handbook PDF URL (vetter B round 13 lead), so it was
    not fetched (fetch rule: only URLs returned by a search);
  - tbksp.who.int/en/node/3053 (Annex 4 page) re-opened: A4.1 is an image (A4_TableA4-1.gif), no cell text;
  - NCBI Bookshelf NBK613096: rate-limited, then a reCAPTCHA page.
What IS drafted (outside the brief, lead decides - strip patch items tagged 'WHO-PQ' if not wanted): one search
(for the A4.1 band strings) returned a WHO Prequalification document, WHOPAR TB090 part 4 (HRZE 275/75/400/150
tablet, section 4.2), read twice; it prints adult-and-child (>25 kg) weight bands for the intensive phase. Those
rows are appended as alternatives on the 5 HRZE entries. No HR (continuation) product sheet was read -> HR GAP.

Patch format = round 13 (hardened apply_patch B1-B5, copied verbatim): this round uses ONLY 'append'
(no 'set', no 'set_items'): no live value changes, so the declared-change set must be empty.

  python3 round14_build.py                  # write round14_live_patch.json, then validate + report + smoke
  python3 round14_build.py --validate-only  # validate the existing round14_live_patch.json only (writes nothing)

Two independent vetters must check round 14 before any merge (CLAUDE.md, Vetting).

Merge fixes (vetter B round 14, applied by the merger 2026-12-24): B6 the append-only guard is inside check()
(shape_errors), so any set/set_items is refused wherever check() is called; B7 a patch item may hold only 'id'
and 'append'; B8 under --validate-only a stored patch that differs from the built PATCH is an error (exit 1).
After the merge, set ROUND14_BASE=../drug_doses.before_14merge.json to re-validate the drafted state.
"""
import json, os, sys, copy, tempfile, subprocess, hashlib

D = "2026-12-24"
EX = " [fetch-tool excerpt; the fetch tool returns a model summary, not raw page text]"
W14 = " (drafter round 14, 2026-12-24)"
HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.abspath(os.path.join(HERE, "..", ".."))
# ROUND14_BASE: after a merge the live table no longer matches the drafted state; point this at the pre-merge backup.
LIVE_PATH = os.environ.get("ROUND14_BASE") or os.path.join(HERE, "..", "drug_doses.json")
OUT_PATH = os.path.join(HERE, "round14_live_patch.json")

PQ_URL = "https://extranet.who.int/prequal/sites/default/files/whopar_files/TB090part4v1.pdf"
PQ_FOR = ("'Typical recommended doses for initial (intensive phase) treatment in adults and children weighing more than "
          "25 kg:'")
PQ_ROWS = "'25–29.9 kg 2 tablets once daily' '30–34.9 kg 3 tablets once daily' '35–64.9 kg 4 tablets once daily' '65 kg and over 5 tablets once daily'"
PQ_SRC = {
    "source": ("WHO Prequalification (WHO-PQ), WHOPAR TB090 part 4, 'WHO-PQ recommended clinical and preclinical information "
               "for the health care provider', ethambutol hydrochloride/isoniazid/pyrazinamide/rifampicin 275 mg/75 mg/400 mg/"
               "150 mg film-coated tablets, date of revision March 2026, section 4.2 Posology (read twice by drafter round 14); "
               "fetch tool served a stored copy dated 2026-12-22"),
    "url": PQ_URL,
    "quote": ("Section 4.2: %s %s. 'is not suitable for patients with a body weight below 25 kg' (alternative formulations "
              "to be used). 'Initial (intensive phase) treatment with [TB090 trade name] is normally given for 2 months', "
              "generally followed by isoniazid and rifampicin (continuation phase). 4.1: 'a combination medicine for the "
              "initial treatment of tuberculosis due to Mycobacterium tuberculosis.' References: WHO consolidated guidelines "
              "Module 4 (2022), Module 5 (2022) and the related operational handbooks.%s" % (PQ_FOR, PQ_ROWS, EX)),
    "tier": 1, "date": D}
PQ_WHEN = ("adults and children weighing more than 25 kg, initial (intensive) phase, WHO-PQ TB090 section 4.2 (applies to "
           "adults: yes, printed). Product-specific WHO-PQ text for one prequalified HRZE 75/150/400/275 tablet, not WHO "
           "handbook Table A4.1")
PQ_DUR = "Intensive phase: 'normally given for 2 months' (WHO-PQ TB090 section 4.2)."
A41_GAP = ("GAP (drafter round 14): WHO Module 4 operational handbook Annex 4 Table A4.1 (adults and children) NOT read. "
           "8 searches did not return the 2025 accessible handbook PDF on tbksp.who.int (round-13 vetter B lead), so it was "
           "not fetched (fetch rule: search-returned URLs only); tbksp.who.int/en/node/3053 re-opened: Table A4.1 is an image "
           "(A4_TableA4-1.gif), only its legend is text; NCBI Bookshelf NBK613096 rate-limited then reCAPTCHA. No A4.1 number "
           "is on this entry. Vetter B round 13's raw-text lead (HRZE and HR rows '2 3 4 / 4 5' over 25-<30, 30-<35, 35-<50, "
           "50-<65, 65+) is consistent with WHO-PQ TB090 but was not mapped cell-to-band by anyone; not used.")
HR_GAP = (A41_GAP + " Continuation phase: no WHO-PQ HR 75/150 product sheet was searched or read this round (search "
          "budget used up) - GAP, next round.")
TIER_NOTE = ("Drafter round 14: WHO-PQ TB090 part 4 entered as Tier 1 (WHO document). Vetters may rate it Tier 2 (it is "
             "product information for one prequalified tablet, like a manufacturer's label). WHO-PQ and the WHO M5 "
             "handbook (Table 5.7) are both WHO: treat as ONE publisher for agreement counting. Status stays Provisional.")
EDGE14 = ("Band edges (drafter choice, same rule as rounds 12-13): WHO-PQ prints '25–29.9', '30–34.9', '35–64.9' kg and '65 "
          "kg and over'; read as 25 to under 30, 30 to under 35, 35 to under 65 kg and 65 kg and over (a person at 29.95 kg "
          "is in the 25-29.9 row). Clipped to this entry's own band. Section 4.2 also says 'weighing more than 25 kg' while "
          "the first row starts at 25: exactly 25 kg is covered by the row, not by the sentence (noted, not resolved). A "
          "design of experiment would not help: this is a reading of printed bands, not a tuned number.")
LETTERS14 = ("inference (letter order): WHO-PQ 'ethambutol/isoniazid/pyrazinamide/rifampicin 275 mg/75 mg/400 mg/150 mg' is the "
             "same tablet as this entry's HRZE 75/150/400/275 and MSF/PIH's EHZR 275/75/400/150 (same mg per drug, different "
             "order).")
PQ_NOTE = ("Drafter round 14 2026-12-24: WHO-PQ TB090 part 4 section 4.2 read twice (two fetches, different prompts); both "
           "reads gave the same four rows, the same 'adults and children weighing more than 25 kg' sentence and the same "
           "under-25 kg exclusion. It is dated March 2026 and cites WHO Module 4 (2022) and Module 5 (2022): it is not WHO "
           "Annex 4 Table A4.1 (2025) and does not say which WHO table its bands come from. Added as an alternative OUTSIDE "
           "the round-14 brief (A4.1 only): the lead may strip every item labelled 'WHO-PQ'.")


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

# (entry id, alt lo, alt hi, printed row, tablets, live main text, MSF count text, WHO 5.7 count, covers_outside_main)
HRZE = [
 ("hrze_fdc_tb_intensive_25to29kg", 25, 30, "25–29.9 kg 2 tablets once daily", 2, True),
 ("hrze_fdc_tb_intensive_30to34kg", 30, 35, "30–34.9 kg 3 tablets once daily", 3, False),
 ("hrze_fdc_tb_intensive_35to39kg", 35, 40, "35–64.9 kg 4 tablets once daily", 4, False),
 ("hrze_fdc_tb_intensive_40to54kg", 40, 55, "35–64.9 kg 4 tablets once daily", 4, False),
 ("hrze_fdc_tb_intensive_55kg", 65, None, "65 kg and over 5 tablets once daily", 5, False),
]
# Live facts each disagreement relies on (asserted, so a changed live table stops the build).
LIVE_MAIN = {
 "hrze_fdc_tb_intensive_25to29kg": "25 to under 30 kg: 2 adult HRZE tablets",
 "hrze_fdc_tb_intensive_30to34kg": "30 to under 35 kg: 2 tablets once daily (MSF/PIH Appendix 13).",
 "hrze_fdc_tb_intensive_35to39kg": "35 to under 40 kg: 2 1/2 tablets once daily (MSF/PIH Appendix 13).",
 "hrze_fdc_tb_intensive_40to54kg": "40 to under 55 kg: 3 tablets once daily (MSF/PIH Appendix 13).",
 "hrze_fdc_tb_intensive_55kg": "55 kg and over: 4 tablets once daily (MSF/PIH Appendix 13).",
}
for eid, txt in LIVE_MAIN.items():
    assert E[eid]["fixed_dose"].startswith(txt), eid
    assert E[eid]["status"] == "Provisional", eid
assert E["hrze_fdc_tb_intensive_25to29kg"]["max_age_years"] == 19.99
assert E["hrze_fdc_tb_intensive_25to29kg"]["alternative_doses"][0]["fixed_dose"].startswith(
    "25 to under 30 kg: 2 adult EHZR 275/75/400/150 tablets + 1 isoniazid (H) 100 mg tablet")
for eid in ("hrze_fdc_tb_intensive_30to34kg", "hrze_fdc_tb_intensive_35to39kg", "hrze_fdc_tb_intensive_40to54kg",
            "hrze_fdc_tb_intensive_55kg"):
    assert E[eid]["alternative_doses"][0]["max_age_years"] == 19.99, eid
for eid in ("hr_fdc_tb_continuation_25to29kg", "hr_fdc_tb_continuation_30to34kg", "hr_fdc_tb_continuation_35to54kg",
            "hr_fdc_tb_continuation_55kg"):
    assert eid in E and E[eid]["status"] == "Provisional", eid

DIS = {
 "hrze_fdc_tb_intensive_25to29kg": [
   "25 to under 30 kg, intensive phase (include-all, drafter round 14): WHO-PQ TB090 '25–29.9 kg 2 tablets' (adults and "
   "children over 25 kg) gives the same count as the live WHO Table 5.7 main dose (2 adult HRZE; child/adolescent table, "
   "age-gated 19.99) and differs from MSF/PIH Appendix 13 '23-29' row (2 EHZR + 1 isoniazid 100 mg tablet): one isoniazid "
   "100 mg tablet more in MSF/PIH. Both kept, neither ranked (a tablet count, not a limit)."],
 "hrze_fdc_tb_intensive_30to34kg": [
   "30 to under 35 kg, intensive phase (include-all, drafter round 14): WHO-PQ TB090 '30–34.9 kg 3 tablets' (adults and "
   "children over 25 kg) differs from the live MSF/PIH main dose (2 tablets) and agrees with WHO Table 5.7 (3 tablets, "
   "child/adolescent table, age-gated 19.99). Unlike Table 5.7, the WHO-PQ row is printed for adults: from age 20 it shows "
   "applies True. Both kept, neither ranked."],
 "hrze_fdc_tb_intensive_35to39kg": [
   "35 to under 40 kg, intensive phase (include-all, drafter round 14): WHO-PQ TB090 '35–64.9 kg 4 tablets' (adults and "
   "children over 25 kg) differs from the live MSF/PIH main dose (2 1/2 tablets) and agrees with WHO Table 5.7 (4 tablets, "
   "child/adolescent table, age-gated 19.99). The WHO-PQ row is printed for adults. Both kept, neither ranked."],
 "hrze_fdc_tb_intensive_40to54kg": [
   "40 to under 55 kg, intensive phase (include-all, drafter round 14): WHO-PQ TB090 '35–64.9 kg 4 tablets' (adults and "
   "children over 25 kg) differs from the live MSF/PIH main dose (3 tablets) and agrees with WHO Table 5.7 (4 tablets, "
   "child/adolescent table, age-gated 19.99). The WHO-PQ row is printed for adults. Both kept, neither ranked."],
 "hrze_fdc_tb_intensive_55kg": [
   "65 kg and over, intensive phase (include-all, drafter round 14): WHO-PQ TB090 '65 kg and over 5 tablets' (adults and "
   "children over 25 kg) differs from the live MSF/PIH main dose (4 tablets at 55 kg and over) and agrees with WHO Table "
   "5.7 (5 tablets, child/adolescent table, age-gated 19.99). The WHO-PQ row is printed for adults. Both kept, neither "
   "ranked."],
}
EXTRA_W = {
 "hrze_fdc_tb_intensive_25to29kg": [
   "Adults (age 20 and over) at 25 to under 30 kg now get TWO unranked doses on the calculator's first call, both marked "
   "as covering ages outside the WHO Table 5.7 main dose: MSF/PIH Appendix 13 (2 EHZR + 1 isoniazid 100 mg) and WHO-PQ "
   "TB090 (2 HRZE 75/150/400/275, printed for adults and children over 25 kg). This supersedes the earlier warnings "
   "'This is the only dose read for this weight that is not limited to children/adolescents' and '... the MSF/PIH row "
   "as the dose'." + W14],
 "hrze_fdc_tb_intensive_30to34kg": [
   "From age 20 the WHO Table 5.7 alternative still shows applies False (child/adolescent table); the WHO-PQ TB090 "
   "alternative (3 tablets, printed for adults) shows applies True. The main dose (MSF/PIH, 2 tablets) is unchanged." + W14],
 "hrze_fdc_tb_intensive_55kg": [
   "55 to under 65 kg: WHO-PQ TB090 '35–64.9 kg 4 tablets once daily' (adults and children over 25 kg) AGREES with the "
   "live MSF/PIH main dose (4 tablets); recorded here, not as a duplicate alternative. From 65 kg WHO-PQ prints 5 "
   "tablets (see alternatives)." + W14],
}

PATCHES = []
for eid, lo, hi, row, n, cov in HRZE:
    band = ("%d to under %d kg" % (lo, hi)) if hi is not None else ("%d kg and over" % lo)
    when = PQ_WHEN + ("; also given for age 20 and over, where the WHO child/adolescent main dose is withheld (drafter "
                      "round 14)" if cov else "")
    alt = ALT("WHO-PQ TB090 section 4.2 (adults and children over 25 kg): %d tablets" % n, when, PQ_URL,
              "WHO-PQ TB090 part 4, section 4.2: %s '%s'%s" % (PQ_FOR, row, EX),
              fixed_dose="%s: %d HRZE 75/150/400/275 tablets once daily, intensive phase (WHO-PQ TB090 section 4.2, row "
                         "'%s')." % (band, n, row.replace(" once daily", "")),
              frequency="once daily", duration=PQ_DUR, min_weight_kg=lo, max_weight_kg=hi, covers_outside_main=cov)
    PATCHES.append({"id": eid, "append": {
        "alternative_doses": [alt],
        "disagreements": DIS[eid],
        "warnings": EXTRA_W.get(eid, []),
        "sources": [PQ_SRC],
        "field_notes": [PQ_NOTE, TIER_NOTE, EDGE14, LETTERS14, A41_GAP,
                        "Drafter round 14: append only; no live value edited. Status stays Provisional."]}})
for p in PATCHES:  # drop empty lists so the patch only names fields it adds to
    p["append"] = {k: v for k, v in p["append"].items() if v}
for eid in ("hr_fdc_tb_continuation_25to29kg", "hr_fdc_tb_continuation_30to34kg", "hr_fdc_tb_continuation_35to54kg",
            "hr_fdc_tb_continuation_55kg"):
    PATCHES.append({"id": eid, "append": {"field_notes": [HR_GAP + W14]}})

PATCH = {
 "title": "Proposed patch to live tools/data/drug_doses.json from round 14 drafter (2026-12-24). NOT applied. Apply only after both round 14 vets.",
 "how_to_apply": ("Find each live entry by id. 'append': add each list item to the named list field. Round 14 has no 'set' "
                  "and no 'set_items': no live value changes, nothing is removed, no new entries. WHO Table A4.1 = GAP "
                  "(not read). Items labelled 'WHO-PQ' are outside the round-14 brief; the lead may strip them."),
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
            errs.append("round 14 removes nothing: %s" % p["id"]); continue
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


ALLOWED_PATCH_KEYS = {"id", "append"}  # merge fix B7 (vetter B round 14): round 14 is append-only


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
            errs.append("%s: round 14 is append-only; keys not allowed: %s" % (p["id"], bad))
        ap = p.get("append")
        if not isinstance(ap, dict) or not ap or any(not isinstance(v, list) for v in ap.values()):
            errs.append("%s: 'append' must be a non-empty dict of lists" % p["id"])
    try:
        dec = declared(patch)
    except Exception as ex:  # malformed set_items: still refused
        dec = {("?", "malformed set_items: %r" % ex)}
    if dec:
        errs.append("round 14 is append-only but declares set/set_items: %s" % sorted(dec))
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



SMOKE = [  # (medicine, age, weight, indication)
 ("HRZE fixed-dose combination", 15, 27, "tuberculosis intensive phase fixed-dose combination"),
 ("HRZE fixed-dose combination", 40, 27, "tuberculosis intensive phase fixed-dose combination"),
 ("HRZE fixed-dose combination", 40, 29.95, "tuberculosis intensive phase fixed-dose combination"),
 ("HRZE fixed-dose combination", 15, 32, "tuberculosis intensive phase fixed-dose combination"),
 ("HRZE fixed-dose combination", 40, 32, "tuberculosis intensive phase fixed-dose combination"),
 ("HRZE fixed-dose combination", 40, 34.95, "tuberculosis intensive phase fixed-dose combination"),
 ("HRZE fixed-dose combination", 40, 37, "tuberculosis intensive phase fixed-dose combination"),
 ("HRZE fixed-dose combination", 40, 50, "tuberculosis intensive phase fixed-dose combination"),
 ("HRZE fixed-dose combination", 40, 60, "tuberculosis intensive phase fixed-dose combination"),
 ("HRZE fixed-dose combination", 40, 64.95, "tuberculosis intensive phase fixed-dose combination"),
 ("HRZE fixed-dose combination", 40, 65, "tuberculosis intensive phase fixed-dose combination"),
 ("HRZE fixed-dose combination", 15, 70, "tuberculosis intensive phase fixed-dose combination"),
 ("HR fixed-dose combination", 40, 27, "hr_fdc_tb_continuation_25to29kg"),
 ("HR fixed-dose combination", 40, 32, "hr_fdc_tb_continuation_30to34kg"),
]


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
            pre.append("stored round14_live_patch.json differs from the PATCH this script builds")
    else:
        patch = PATCH
        json.dump(PATCH, open(OUT_PATH, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
        print("wrote", OUT_PATH)
    errs, tmp, changes = check(LIVE, patch)  # B6/B7 guard now inside check()
    errs = pre + errs
    print("%d patches; validate() on live+round14 temp copy: %s" % (len(patch["patches"]), "no errors" if not errs else "%d errors" % len(errs)))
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
