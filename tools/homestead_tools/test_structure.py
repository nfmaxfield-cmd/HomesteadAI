"""Schema checks for tools/data/drug_doses.json (and the fake test fixture).

Run:  PYTHONPATH=tools python3 tools/homestead_tools/test_structure.py
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
REAL = os.path.join(os.path.dirname(HERE), "data", "drug_doses.json")
FIXTURE = os.path.join(HERE, "test_data", "drug_doses.json")

REQUIRED = [
    "id", "name", "alternative_names", "route", "indication", "dose_mg_per_kg",
    "frequency", "max_single_dose_mg", "max_daily_mg", "max_daily_mg_per_kg",
    "min_age_years", "max_age_years", "min_weight_kg", "max_weight_kg", "newborn_ok",
    "adult_dose_mg", "adult_dose", "fixed_dose", "duration", "strengths",
    "contraindications", "warnings", "seek_help", "sources", "disagreements",
    "status", "alternative_doses",
]
LIST_FIELDS = ["alternative_names", "contraindications", "warnings", "seek_help",
               "sources", "disagreements", "alternative_doses"]
ALT_REQUIRED = [
    "label", "when", "dose_mg_per_kg", "frequency", "max_single_dose_mg", "max_daily_mg",
    "max_daily_mg_per_kg", "duration", "fixed_dose", "source_url", "quote",
    "min_age_years", "max_age_years", "min_weight_kg", "max_weight_kg", "covers_outside_main",
]
# Optional keys (round 21 merge): allowed, type-checked, and documented in the table's field_notes when used.
OPTIONAL = ["max_age_exclusive"]            # entries and alternatives
ALT_OPTIONAL = ["max_age_exclusive", "lead_if_any_word"]   # alternatives only: lead_if_any_word
SOURCE_REQUIRED = ["source", "url", "quote", "tier", "date"]
STATUSES = {"Verified", "Provisional", "Unverified"}
NUMERIC = ["max_single_dose_mg", "max_daily_mg", "max_daily_mg_per_kg", "min_age_years",
           "max_age_years", "min_weight_kg", "max_weight_kg", "adult_dose_mg"]

# Opioids and other controlled substances (US/Canada schedules). Diazepam is
# allowed ONLY rectally for seizures.
CONTROLLED = [
    "morphine", "codeine", "oxycodone", "hydrocodone", "hydromorphone", "oxymorphone",
    "fentanyl", "sufentanil", "remifentanil", "tramadol", "tapentadol", "methadone",
    "buprenorphine", "pethidine", "meperidine", "diamorphine", "heroin", "levorphanol",
    "butorphanol", "pentazocine", "nalbuphine", "dihydrocodeine", "opium", "laudanum",
    "paregoric", "diphenoxylate", "ketamine", "esketamine", "lorazepam", "midazolam",
    "alprazolam", "clonazepam", "chlordiazepoxide", "temazepam", "oxazepam", "triazolam",
    "clobazam", "nitrazepam", "flurazepam", "phenobarbital", "phenobarbitone",
    "butalbital", "secobarbital", "pentobarbital", "amphetamine", "dextroamphetamine",
    "lisdexamfetamine", "methamphetamine", "methylphenidate", "cocaine", "cannabis",
    "dronabinol", "nabilone", "tetrahydrocannabinol", "zolpidem", "zopiclone",
    "eszopiclone", "zaleplon", "modafinil", "armodafinil", "pregabalin", "testosterone",
    "nandrolone", "oxandrolone", "carisoprodol", "gamma-hydroxybutyrate", "sodium oxybate",
    "lomotil", "percocet", "vicodin", "oxycontin", "tylenol 3", "xanax", "valium", "ativan",
]


def _num(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool)


def _check_mgkg(v, where, errs):
    if v is None:
        return
    if not (isinstance(v, list) and len(v) == 2 and all(_num(x) for x in v)):
        errs.append("%s: dose_mg_per_kg must be [low, high] or null" % where)
    elif v[0] > v[1] or v[0] <= 0:
        errs.append("%s: dose_mg_per_kg low must be >0 and <= high" % where)


def _check_optional(spec, where, errs, fn):
    """max_age_exclusive (round 21 merge): only ever true, only where max_age_years is set, documented."""
    if "max_age_exclusive" in spec:
        if spec["max_age_exclusive"] is not True:
            errs.append("%s: max_age_exclusive may only be true" % where)
        if spec.get("max_age_years") is None:
            errs.append("%s: max_age_exclusive needs max_age_years" % where)
        if "max_age_exclusive" not in fn:
            errs.append("field_notes does not document max_age_exclusive")


def validate(table, allow_test=False):
    errs = []
    for k in ("field_notes", "status_meanings", "excluded", "entries"):
        if k not in table:
            errs.append("top level missing %s" % k)
    fn = table.get("field_notes", {})
    for f in REQUIRED + ["field_notes"]:
        if f not in fn:
            errs.append("field_notes does not document %s" % f)
    for s in STATUSES:
        if s not in table.get("status_meanings", {}):
            errs.append("status_meanings missing %s" % s)
    ids = set()
    for i, e in enumerate(table.get("entries", [])):
        where = "entry %d (%s)" % (i, e.get("id"))
        for f in REQUIRED:
            if f not in e:
                errs.append("%s: missing field %s" % (where, f))
        for f in LIST_FIELDS:
            if f in e and not isinstance(e[f], list):
                errs.append("%s: %s must be a list" % (where, f))
        for f in NUMERIC:
            if e.get(f) is not None and not _num(e[f]):
                errs.append("%s: %s must be a number or null" % (where, f))
        eid = e.get("id")
        if not eid or not isinstance(eid, str):
            errs.append("%s: bad id" % where)
        elif eid in ids:
            errs.append("%s: duplicate id" % where)
        ids.add(eid)
        if isinstance(eid, str) and eid.startswith("TEST-") and not allow_test:
            errs.append("%s: TEST entries are not allowed in the real data file" % where)
        if not e.get("name") or not e.get("indication") or not e.get("route"):
            errs.append("%s: name, route and indication must be filled" % where)
        if e.get("status") not in STATUSES:
            errs.append("%s: status %r not in %s" % (where, e.get("status"), sorted(STATUSES)))
        _check_mgkg(e.get("dose_mg_per_kg"), where, errs)
        if e.get("dose_mg_per_kg") is None and not (e.get("fixed_dose") or e.get("adult_dose")):
            errs.append("%s: needs dose_mg_per_kg or fixed_dose/adult_dose" % where)
        if (e.get("min_age_years") is not None and e.get("max_age_years") is not None
                and e["min_age_years"] > e["max_age_years"]):
            errs.append("%s: min_age_years > max_age_years" % where)
        if (e.get("min_weight_kg") is not None and e.get("max_weight_kg") is not None
                and e["min_weight_kg"] >= e["max_weight_kg"]):
            errs.append("%s: min_weight_kg >= max_weight_kg" % where)
        if not isinstance(e.get("newborn_ok"), bool):
            errs.append("%s: newborn_ok must be true/false" % where)
        srcs = e.get("sources") or []
        if not srcs:
            errs.append("%s: no sources" % where)
        for j, s in enumerate(srcs):
            for f in SOURCE_REQUIRED:
                if not s.get(f) and s.get(f) != 0:
                    errs.append("%s source %d: missing %s" % (where, j, f))
            if not str(s.get("url", "")).startswith(("http://", "https://")):
                errs.append("%s source %d: url must start with http(s)://" % (where, j))
            if s.get("tier") not in (1, 2, 3):
                errs.append("%s source %d: tier must be 1, 2 or 3" % (where, j))
            if s.get("date") and not re.match(r"^\d{4}-\d{2}-\d{2}$", str(s["date"])):
                errs.append("%s source %d: date must be YYYY-MM-DD" % (where, j))
        if srcs and all(s.get("tier") == 3 for s in srcs):
            errs.append("%s: Tier 3 cannot be the only support" % where)
        good = [s for s in srcs if s.get("tier") in (1, 2)]
        if e.get("status") == "Verified" and len({s.get("url") for s in good}) < 2:
            errs.append("%s: Verified needs two Tier 1/2 sources (a single-source dose is Provisional)" % where)
        for j, a in enumerate(e.get("alternative_doses") or []):
            aw = "%s alternative %d" % (where, j)
            for f in ALT_REQUIRED:
                if f not in a:
                    errs.append("%s: missing %s" % (aw, f))
            if not str(a.get("source_url", "")).startswith(("http://", "https://")):
                errs.append("%s: source_url must start with http(s)://" % aw)
            if not a.get("quote"):
                errs.append("%s: quote missing" % aw)
            _check_mgkg(a.get("dose_mg_per_kg"), aw, errs)
            if a.get("dose_mg_per_kg") is None and not a.get("fixed_dose"):
                errs.append("%s: needs dose_mg_per_kg or fixed_dose" % aw)
            if not isinstance(a.get("covers_outside_main"), bool):
                errs.append("%s: covers_outside_main must be true/false" % aw)
            _check_optional(a, aw, errs, fn)
            if "lead_if_any_word" in a:
                lw = a["lead_if_any_word"]
                if not (isinstance(lw, list) and lw and all(isinstance(w, str) and re.fullmatch(r"[a-z0-9]+", w)
                                                            for w in lw)):
                    errs.append("%s: lead_if_any_word must be a non-empty list of lower-case whole words" % aw)
                if "lead_if_any_word" not in fn:
                    errs.append("field_notes does not document lead_if_any_word")
        _check_optional(e, where, errs, fn)
        if "lead_if_any_word" in e:
            errs.append("%s: lead_if_any_word is for alternatives only" % where)
        # controlled substances
        names = " | ".join([str(e.get("name", ""))] + [str(x) for x in e.get("alternative_names") or []]).lower()
        for c in CONTROLLED:
            if re.search(r"(^|[^a-z])" + re.escape(c) + r"($|[^a-z])", names):
                errs.append("%s: controlled substance '%s' is excluded" % (where, c))
        if "diazepam" in names:
            if not (str(e.get("route", "")).lower() == "rectal" and "seizure" in str(e.get("indication", "")).lower()):
                errs.append("%s: diazepam allowed only rectally for seizures" % where)
    return errs


def test_real_file():
    t = json.load(open(REAL, encoding="utf-8"))
    errs = validate(t, allow_test=False)
    assert not errs, "\n".join(errs)


def test_fixture_file():
    t = json.load(open(FIXTURE, encoding="utf-8"))
    errs = validate(t, allow_test=True)
    assert not errs, "\n".join(errs)
    assert all(e["id"].startswith("TEST-") for e in t["entries"])


def test_validator_catches_problems():
    t = json.load(open(FIXTURE, encoding="utf-8"))
    e = dict(t["entries"][0])
    bad = {"field_notes": t["field_notes"], "status_meanings": t["status_meanings"],
           "excluded": "x", "entries": []}
    def errs_for(**kw):
        x = dict(e); x.update(kw); bad["entries"] = [x]
        return validate(bad, allow_test=True)
    assert errs_for() == []
    assert errs_for(status="Maybe")
    assert errs_for(dose_mg_per_kg=[20, 10])
    assert errs_for(sources=[{"source": "a", "url": "", "quote": "q", "tier": 1, "date": "2026-01-01"}])
    assert errs_for(sources=[{"source": "a", "url": "https://x.org", "quote": "", "tier": 1, "date": "2026-01-01"}])
    assert errs_for(sources=[{"source": "a", "url": "https://x.org", "quote": "q", "tier": 3, "date": "2026-01-01"}])
    assert errs_for(status="Verified")  # only one source
    assert errs_for(name="morphine")
    assert errs_for(alternative_names=["Oxycodone HCl"])
    assert errs_for(name="diazepam", route="oral")
    assert not errs_for(name="diazepam", route="rectal", indication="seizure lasting over 5 minutes")
    assert validate(bad, allow_test=False)  # TEST id refused in real file
    # optional keys (round 21 merge)
    fn2 = dict(t["field_notes"], max_age_exclusive="x", lead_if_any_word="x")
    bad["field_notes"] = fn2
    assert errs_for(max_age_years=0.5, max_age_exclusive=True) == []
    assert errs_for(max_age_years=0.5, max_age_exclusive=False)
    assert errs_for(max_age_years=None, max_age_exclusive=True)
    alt = dict(e["alternative_doses"][0]) if e.get("alternative_doses") else None
    if alt is not None:
        assert errs_for(alternative_doses=[dict(alt, lead_if_any_word=["efavirenz"])]) == []
        assert errs_for(alternative_doses=[dict(alt, lead_if_any_word=["Enzyme inducers"])])
        assert errs_for(alternative_doses=[dict(alt, lead_if_any_word=[])])
    assert errs_for(lead_if_any_word=["x"])
    bad["field_notes"] = t["field_notes"]
    assert errs_for(max_age_years=0.5, max_age_exclusive=True)   # undocumented
    x = dict(e); del x["warnings"]; bad["entries"] = [x]
    assert validate(bad, allow_test=True)
    bad["entries"] = [e, dict(e)]
    assert any("duplicate" in m for m in validate(bad, allow_test=True))


if __name__ == "__main__":
    n = 0
    for name, fn in sorted(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn()
            n += 1
            print("ok", name)
    print("%d tests passed" % n)
