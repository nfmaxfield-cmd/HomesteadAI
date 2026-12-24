"""Medicine dose calculator for the homestead AI (Python 3 stdlib only).

All numbers come from tools/data/drug_doses.json (schema documented in that
file's "field_notes"). This module never contains a dose of its own.

Data directory: env HOMESTEAD_TOOLDATA, else tools/data next to this package.
Main entry point: drug_dose(...) (round 19: weight_unit 'kg'/'lb'/'g' required), which returns a dict (never raises for bad
input; problems come back as {"error": ...} or {"choose": [...]}).
"""

import json
import math
import os
import re
import unicodedata

NEWBORN_YEARS = 1.0 / 12.0
ADULT_YEARS = 18

STOPWORDS = {
    "after", "with", "from", "that", "this", "when", "have", "been", "child",
    "children", "adult", "adults", "person", "people", "year", "years", "dose",
    "doses", "treat", "treatment", "tablet", "tablets", "give", "the", "and",
    "for", "not", "old", "day", "per", "any", "use", "get", "has", "had", "who",
    "his", "her",
}

SOURCES_DISAGREE_TEXT = (
    "The sources disagree on whether this age or weight is covered. The main "
    "source says no; the dose(s) below come from a source that does cover it. "
    "Tell the caregiver both facts."
)

_WORD_NUMBERS = {"once": 1, "one": 1, "twice": 2, "two": 2, "three": 3,
                 "four": 4, "five": 5, "six": 6}


# ---------------------------------------------------------------- data
def _data_dir():
    d = os.environ.get("HOMESTEAD_TOOLDATA")
    if d:
        return d
    return os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")


def load_table(path=None):
    path = path or os.path.join(_data_dir(), "drug_doses.json")
    with open(path, encoding="utf-8") as f:
        return json.load(f)


# ---------------------------------------------------------------- text helpers
def _n(s):
    """Case- and space-insensitive key."""
    return re.sub(r"\s+", "", str(s or "")).lower()


def _base_use(indication):
    """Main use = indication text before the first ':' or ','."""
    return re.split(r"[:,]", str(indication or ""), maxsplit=1)[0].strip()


def _words(s):
    return re.findall(r"[a-z0-9]+", str(s or "").lower())


def _content_words(s):
    return [w for w in re.findall(r"[a-z]+", str(s or "").lower())
            if len(w) >= 3 and w not in STOPWORDS]


# Negation guard for confirm keywords (added 2026-12-24, round 16 merge, vetter B build finding):
# a keyword does not confirm when the indication negates or doubts it ("not ruled out",
# "ruled out? no", "(no)", "no, ...", "unsure", "unknown"). "no" counts only as an answer
# (at the start, after ?:(=- or before end/punctuation), so "no severe signs" still confirms.
_DOUBT_WORDS = {"not", "never", "unsure", "unknown", "uncertain", "unclear", "unconfirmed", "maybe",
                "perhaps", "possibly", "possible", "suspected", "pending", "if"}
_NEG_RE = re.compile(r"\?|[a-z]n['\u2019]t\b"
                     r"|\b(?:is|was|were|are|has|have|had|can|do|does|did|could|would|wo)nt\b"
                     r"|(?:^|[(:=\-\u2013\u2014])\s*no\b|\bno\s*(?:$|[),.;:!])")
# "preventive treatment" (WHO's own name, TPT) is prevention, not disease treatment
_PREVENTIVE_PHRASE_RE = re.compile(r"\b(?:preventive|preventative|prevention|prophylactic)\s+(?:treatment|therapy)\b")


def _negated(q):
    q = str(q or "").lower()
    return bool(_NEG_RE.search(q)) or bool(_DOUBT_WORDS & set(_words(q)))


_REQ_NEG_WORDS = {"no", "without", "non"}


def _negated_words(q):
    """Whole words of q that have 'no', 'without' or 'non' among the two words before them in the same clause
    (round 21 merge, lead ruling 6; vetter B O3): 'no wound', 'without a wound', 'no open wound' -> 'wound'.
    Used for requires_any_word only: a required word named this way vetoes the confirmation."""
    out = set()
    for clause in re.split(r"[,;.:!?()\n]", str(q or "").lower()):
        ws = _words(clause)
        for i, w in enumerate(ws):
            if _REQ_NEG_WORDS & set(ws[max(0, i - 2):i]):
                out.add(w)
    return out


def _clause_negated_words(q):
    """Whole words of q that come anywhere after 'no', 'without' or 'non' in the same clause (review of
    post-check 21, 2026-12-24). Used for lead_if_any_word only: 'no medicines such as rifampin' and 'no drugs
    such as rifampin' put the lead word 3+ words after 'no', past _negated_words' 2-word window, and gave
    LEAD DOSE. A comma, semicolon etc. ends the clause, so 'no vomiting, on carbamazepine' still leads."""
    out = set()
    for clause in re.split(r"[,;.:!?()\n]", str(q or "").lower()):
        ws = _words(clause)
        for i, w in enumerate(ws):
            if _REQ_NEG_WORDS & set(ws[:i]):
                out.add(w)
    return out


def _excluded_by_words(e, q):
    """True if the indication carries one of the entry's excluded_if_any_word (e.g. 'treatment' on a
    prevention entry). The entry id itself never excludes."""
    bad = {w.lower() for w in (e.get("confirm_condition") or {}).get("excluded_if_any_word") or []}
    if not bad or q == str(e.get("id", "")).lower():
        return False
    return bool(bad & set(_words(_PREVENTIVE_PHRASE_RE.sub(" ", q))))


def _strip_own_use(e, q):
    """q (already lower-cased, spaces normalised) with every exact occurrence of the entry's own use
    texts removed: the full indication and its main use (the 'use' a choose reply shows). Longest
    first, so the full indication goes before its main use. Confirm keywords are looked for in what
    is left, so copying the use text alone never counts as confirming the condition."""
    uses = {" ".join(str(s).lower().split()) for s in (e.get("indication"), _base_use(e.get("indication")))}
    for u in sorted((u for u in uses if u), key=len, reverse=True):
        q = q.replace(u, " ")
    return q


def _is_emergency(use):
    u = use.lower()
    return "radiation" in u or "emergency" in u


def _fmt(x):
    if x is None:
        return "None"
    x = round(float(x), 2)
    return str(int(x)) if x == int(x) else ("%g" % x)


def _fmt_w(x):
    """Weights in the unit and guard texts (round 19 merge, vetter A O1): under 0.01 kg, 3 significant figures
    (so 3.5 g shows as 0.0035 kg, not 0 kg); otherwise the same as _fmt."""
    if x is not None and 0 < abs(float(x)) < 0.01:
        return "%.3g" % float(x)
    return _fmt(x)


def _fmt_age(x, limit=None):
    """Ages in refusal and limit texts (round 21 merge, lead ruling 3; vetter A R3, vetter B O2): under 1 year,
    4 significant figures (0.0218 shows as 0.0218, not 0.02; 0.4995 as 0.4995, not 0.5); otherwise as _fmt. If the
    age would still look equal to the limit it is refused against (11.999 under 12), up to 6 significant figures.
    Display only: no limit is changed."""
    if x is None:
        return "None"
    v = float(x)
    s = ("%.4g" % v) if 0 < abs(v) < 1 else _fmt(v)
    if limit is not None and v != float(limit) and s == _fmt_age(limit):
        s = "%.6g" % v
    return s


# ---------------------------------------------------------------- limits
def _over_max(age, mx, exclusive=False):
    """True if age is above the maximum age mx.

    A maximum with a fractional part >= .98 (e.g. 5.99) means 'under the next
    whole year': age >= ceil(mx) is over, so 5.995 is still covered.
    exclusive=True (the spec's max_age_exclusive; round 21 merge, vetter B O1 / vetter A O3): mx is a printed
    'under X' limit, so age >= mx is over, with the same 1e-9 tolerance as the min_age check: an entry or line
    starting at min_age_years == mx picks up exactly where this one stops (no gap, no overlap).
    """
    if mx is None or age is None:
        return False
    if exclusive:
        return age >= mx - 1e-9
    if mx - math.floor(mx) >= 0.98 - 1e-9:
        return age >= math.ceil(mx)
    return age > mx


def _adult_only_fixed(spec):
    fd = spec.get("fixed_dose")
    return (spec.get("dose_mg_per_kg") is None and isinstance(fd, str)
            and fd.strip().lower().startswith("adult"))


def _refusal(spec, age, weight, newborn_ok=False):
    """Return a reason string if spec (entry or alternative) does not cover
    this age/weight, else None. Uses only spec's own limits."""
    mn = spec.get("min_age_years")
    if mn is not None and age < mn - 1e-9:
        return "Not covered under age %s years (person is %s)." % (_fmt_age(mn), _fmt_age(age, mn))
    mx = spec.get("max_age_years")
    if _over_max(age, mx, spec.get("max_age_exclusive") is True):
        if spec.get("max_age_exclusive") is True:
            return "Only covers age under %s years (person is %s)." % (_fmt_age(mx), _fmt_age(age, mx))
        return "Not covered above age %s years (person is %s)." % (_fmt_age(mx), _fmt_age(age, mx))
    mw = spec.get("min_weight_kg")
    if mw is not None and weight < mw - 1e-9:
        return "Not covered under %s kg (person is %s kg)." % (_fmt(mw), _fmt(weight))
    xw = spec.get("max_weight_kg")
    if xw is not None and weight >= xw:
        return "Only covers weight under %s kg (person is %s kg)." % (_fmt(xw), _fmt(weight))
    if _adult_only_fixed(spec) and age < ADULT_YEARS:
        return "This is an adult-only fixed dose; the source gives no dose under 18 (person is %s)." % _fmt_age(age, ADULT_YEARS)
    if age < NEWBORN_YEARS and not newborn_ok and mn is None:
        return "Newborns (under 1 month) are not covered by this source."
    return None



def _range_text(e):
    """Plain text of an entry's age/weight limits, e.g. 'age 1 to 6.99 years, 15 kg and over'."""
    parts = []
    mn, mx = e.get("min_age_years"), e.get("max_age_years")
    under = "under " if e.get("max_age_exclusive") is True else ""
    if mn is not None and mx is not None:
        parts.append("age %s to %s%s years" % (_fmt_age(mn), under, _fmt_age(mx)))
    elif mn is not None:
        parts.append("age %s years and over" % _fmt_age(mn))
    elif mx is not None:
        parts.append("age %s%s years" % (under or "up to ", _fmt_age(mx)))
    mw, xw = e.get("min_weight_kg"), e.get("max_weight_kg")
    if mw is not None and xw is not None:
        parts.append("%s to under %s kg" % (_fmt(mw), _fmt(xw)))
    elif mw is not None:
        parts.append("%s kg and over" % _fmt(mw))
    elif xw is not None:
        parts.append("under %s kg" % _fmt(xw))
    if _adult_only_fixed(e):
        parts.append("adult-only fixed dose (18 and over)")
    if mn is None and not e.get("newborn_ok"):
        parts.append("not newborns under 1 month")
    return ", ".join(parts) or "no age or weight limit"


def _distance(e, age, weight):
    """How far the person is outside an entry's limits, relative to the person's own age and
    weight (0 = inside). Used only to name the nearest entry in a refusal (added 2026-12-23,
    merger round 10). Mechanics choice, not a dose rule."""
    d = 0.0
    mn, mx = e.get("min_age_years"), e.get("max_age_years")
    if mn is not None and age < mn:
        d = max(d, (mn - age) / max(mn, 1e-3))
    if mx is not None and _over_max(age, mx, e.get("max_age_exclusive") is True):
        d = max(d, (age - mx) / max(age, 1e-3) + (1e-6 if e.get("max_age_exclusive") is True else 0.0))
    mw, xw = e.get("min_weight_kg"), e.get("max_weight_kg")
    if mw is not None and weight < mw:
        d = max(d, (mw - weight) / mw)
    if xw is not None and weight >= xw:
        d = max(d, (weight - xw) / weight + 1e-6)
    if _adult_only_fixed(e) and age < ADULT_YEARS:
        d = max(d, (ADULT_YEARS - age) / ADULT_YEARS)
    if age < NEWBORN_YEARS and not e.get("newborn_ok") and mn is None:
        d = max(d, (NEWBORN_YEARS - age) / NEWBORN_YEARS)
    return d


_PREG_ONLY_MSG = ("This dose is only for pregnancy, labour or just after giving birth. "
                  "Confirm the person is pregnant or has just given birth (pregnant=True); "
                  "otherwise there is no vetted dose here - get help.")


_AVOID_PREG_MSG = ("PREGNANCY WARNING: at least one source says to avoid this medicine in pregnancy "
                   "(exact wording, trimester and exceptions in pregnancy_cautions). The dose is shown "
                   "because the owner's rule is to give all information; prefer another vetted "
                   "medicine unless the sources' exceptions apply.")


def _entry_refusal(e, age, weight, pregnant=None):
    if e.get("pregnancy_only") and pregnant is not True:
        return _PREG_ONLY_MSG
    return _refusal(e, age, weight, newborn_ok=bool(e.get("newborn_ok")))



def _r_mg(x):
    """Round mg for display without losing small doses (fixed 2026-12-17: 0.075 mg epinephrine showed as 0.1, 0.03 mg as 0.0)."""
    if x is None: return None
    if x < 1: return round(x, 3)
    if x < 10: return round(x, 2)
    return round(x, 1)


def _floor_ml(v):
    """Round mL DOWN (never above the dose): to 0.01 mL under 1 mL, else 0.1 mL."""
    if v < 1: return math.floor(v * 100 + 1e-9) / 100
    return math.floor(v * 10 + 1e-9) / 10

# ---------------------------------------------------------------- arithmetic
def _doses_per_day(spec):
    """[low, high] doses in 24 h from doses_per_day or frequency text, or None."""
    dpd = spec.get("doses_per_day")
    if isinstance(dpd, (list, tuple)) and len(dpd) == 2:
        return [float(dpd[0]), float(dpd[1])]
    if isinstance(dpd, (int, float)):
        return [float(dpd), float(dpd)]
    f = str(spec.get("frequency") or "").lower()
    m = re.search(r"every\s+(\d+(?:\.\d+)?)\s*(?:(?:-|to)\s*(\d+(?:\.\d+)?))?\s*h", f)
    if m:
        a = float(m.group(1))
        b = float(m.group(2)) if m.group(2) else a
        return [24.0 / max(a, b), 24.0 / min(a, b)]
    # weekly or monthly schedules ("once a week", "weekly x 3") have no per-day count:
    # return None so no daily total is computed (fixed 2026-12-23: "once a week" was read as once a day)
    if re.search(r"\b(week|weekly|weeks|month|monthly)\b", f) and not re.search(r"(?:a|per|each)\s*day|daily|every\s+\d", f):
        return None
    W = r"(\d+|once|one|twice|two|three|four|five|six)"
    # "2 or 3 times daily", "3-4 times a day", "twice daily", "3 times per day" (fixed 2026-12-17: "daily" forms were read as once a day)
    m = re.search(W + r"(?:\s*(?:or|to|-)\s*" + W + r")?\s*(?:times?\s*)?(?:(?:a|per|each)\s*day|daily)\b", f)
    if m:
        num = lambda g: float(g) if g.isdigit() else float(_WORD_NUMBERS[g])
        a = num(m.group(1)); b = num(m.group(2)) if m.group(2) else a
        return [min(a, b), max(a, b)]
    if re.search(r"\b(once|single dose|one dose)\b", f) or re.search(r"\bdaily\b", f):
        return [1.0, 1.0]
    return None


def _tablets(mg, strength_mg):
    """Round DOWN to the nearest half tablet."""
    t = math.floor((mg / strength_mg) * 2 + 1e-9) / 2.0
    return t


def _compute(spec, age, weight, strength_mg=None, strength_per_ml=None):
    """Dose block for an entry or an alternative (its own numbers only)."""
    out = {"frequency": spec.get("frequency"), "duration": spec.get("duration")}
    lines = []
    per_kg = spec.get("dose_mg_per_kg")
    if per_kg is None:
        out["fixed_dose"] = spec.get("fixed_dose")
        if spec.get("adult_dose_mg") is not None:
            out["adult_dose_mg"] = spec.get("adult_dose_mg")
        if spec.get("adult_dose"):
            out["adult_dose"] = spec.get("adult_dose")
        out["arithmetic"] = "Fixed dose (not weight-based): %s" % (spec.get("fixed_dose") or spec.get("adult_dose"))
        mg_low = mg_high = spec.get("adult_dose_mg") if _adult_only_fixed(spec) else None
        if mg_high is not None:
            out["mg_low"] = out["mg_high"] = mg_high
    else:
        lo, hi = float(per_kg[0]), float(per_kg[1])
        mg_low, mg_high = lo * weight, hi * weight
        lines.append("%s-%s mg/kg x %s kg = %s-%s mg per dose" % (
            _fmt(lo), _fmt(hi), _fmt(weight), _fmt(mg_low), _fmt(mg_high)))
        cap = spec.get("max_single_dose_mg")
        out["capped_at_max_single_dose"] = False
        if cap is not None and (mg_high > cap or mg_low > cap):
            out["capped_at_max_single_dose"] = True
            lines.append("capped at the maximum single dose of %s mg" % _fmt(cap))
            mg_low, mg_high = min(mg_low, cap), min(mg_high, cap)
        out["mg_per_kg"] = [lo, hi]
        out["mg_low"] = _r_mg(mg_low)
        out["mg_high"] = _r_mg(mg_high)

    # daily totals
    limits = []
    if spec.get("max_daily_mg") is not None:
        limits.append(float(spec["max_daily_mg"]))
    if spec.get("max_daily_mg_per_kg") is not None:
        v = float(spec["max_daily_mg_per_kg"]) * weight
        limits.append(v)
        lines.append("daily maximum %s mg/kg x %s kg = %s mg" % (
            _fmt(spec["max_daily_mg_per_kg"]), _fmt(weight), _fmt(v)))
    daily_max = min(limits) if limits else None
    out["max_daily_mg_for_this_person"] = _r_mg(daily_max) if daily_max is not None else None
    dpd = _doses_per_day(spec)
    out["doses_per_day"] = dpd
    out["daily_limit_reached"] = False
    if mg_high is not None and dpd:
        total_hi = mg_high * dpd[1]
        total_lo = (mg_low or 0) * dpd[1]
        out["daily_total_mg_at_top_dose"] = _r_mg(total_hi)
        lines.append("%s mg x %s doses a day = %s mg a day" % (_fmt(mg_high), _fmt(dpd[1]), _fmt(total_hi)))
        if daily_max is not None and total_hi > daily_max + 1e-9:
            out["daily_limit_reached"] = True
            out["daily_limit_note"] = (
                "Giving %s mg %s times a day (%s mg) would go over the daily maximum of %s mg. "
                "Keep the 24-hour total at or under %s mg (about %s mg per dose at %s doses a day)." % (
                    _fmt(mg_high), _fmt(dpd[1]), _fmt(total_hi), _fmt(daily_max), _fmt(daily_max),
                    _fmt(math.floor(daily_max / dpd[1] * 10) / 10), _fmt(dpd[1])))
            if total_lo > daily_max + 1e-9:
                out["daily_limit_note"] += " Even the low dose goes over: check with a clinician."
    elif daily_max is not None:
        out["daily_limit_note"] = ("Do not go over %s mg in 24 hours (doses per day could not be read "
                                   "from the frequency)." % _fmt(daily_max))

    # measuring
    if mg_high is not None and mg_low is not None:
        if strength_per_ml:
            ml_lo = _floor_ml(mg_low / strength_per_ml)
            ml_hi = _floor_ml(mg_high / strength_per_ml)
            out["give_ml"] = [ml_lo, ml_hi]
            lines.append("%s-%s mg / %s mg per ml = %s-%s ml (rounded down: to 0.01 ml under 1 ml, else 0.1 ml)" % (
                _fmt(mg_low), _fmt(mg_high), _fmt(strength_per_ml), _fmt(ml_lo), _fmt(ml_hi)))
        if strength_mg:
            t_lo, t_hi = _tablets(mg_low, strength_mg), _tablets(mg_high, strength_mg)
            out["give_tablets"] = [t_lo, t_hi]
            out["tablet_mg"] = [t_lo * strength_mg, t_hi * strength_mg]
            note = ("%s-%s mg / %s mg tablet = %s-%s tablets, rounded DOWN to the nearest half tablet "
                    "(%s-%s mg)" % (_fmt(mg_low), _fmt(mg_high), _fmt(strength_mg),
                                    _fmt(mg_low / strength_mg), _fmt(mg_high / strength_mg),
                                    _fmt(t_lo), _fmt(t_hi)))
            note = note.replace("(%s-%s mg)" % (_fmt(t_lo), _fmt(t_hi)),
                                "(%s-%s tablets = %s-%s mg)" % (_fmt(t_lo), _fmt(t_hi),
                                                                _fmt(t_lo * strength_mg), _fmt(t_hi * strength_mg)))
            lines.append(note)
            out["tablet_note"] = "Rounded down to the nearest half tablet."
            if t_hi == 0:
                out["tablet_note"] += " The tablet is too strong for this dose: use a liquid or smaller tablet."
    if lines:
        out["arithmetic"] = "; ".join(lines)
    return out


def _alt_block(alt, age, weight, newborn_ok, strength_mg, strength_per_ml):
    b = {"label": alt.get("label"), "when": alt.get("when"),
         "source_url": alt.get("source_url"), "quote": alt.get("quote")}
    r = _refusal(alt, age, weight, newborn_ok=newborn_ok)
    if r:
        b["applies"] = False
        b["not_for_this_person"] = r
        return b
    b["applies"] = True
    b.update(_compute(alt, age, weight, strength_mg, strength_per_ml))
    return b


def _alt_covers(e, age, weight, pregnant=None):
    """True if an entry's covers_outside_main alternative covers this person."""
    if e.get("pregnancy_only") and pregnant is not True:
        return False
    for a in e.get("alternative_doses") or []:
        if a.get("covers_outside_main") and _refusal(a, age, weight,
                                                     newborn_ok=bool(e.get("newborn_ok"))) is None:
            return True
    return False


def _common(e):
    return {
        "id": e.get("id"), "name": e.get("name"), "route": e.get("route"),
        "indication": e.get("indication"), "status": e.get("status"),
        "strengths": e.get("strengths"),
        "contraindications": list(e.get("contraindications") or []),
        "warnings": list(e.get("warnings") or []),
        "seek_help": list(e.get("seek_help") or []),
        "disagreements": list(e.get("disagreements") or []),
        "sources": list(e.get("sources") or []),
    }


# ---------------------------------------------------------------- matching
def _uses_list(entries):
    seen = {}
    for e in entries:
        key = (_base_use(e.get("indication")), e.get("route"))
        seen.setdefault(key, []).append(e.get("id"))
    items = [{"use": u, "route": r, "ids": ids} for (u, r), ids in seen.items()]
    items.sort(key=lambda it: 0 if _is_emergency(it["use"]) else 1)  # stable
    return items


def _match_indication(cands, indication):
    q = " ".join(str(indication).lower().split())
    exact = [e for e in cands if str(e.get("id", "")).lower() == q]
    if exact:
        return exact
    sub = [e for e in cands
           if q in " ".join(str(e.get("indication", "")).lower().split())
           or q in str(e.get("id", "")).lower()]
    if sub:
        return sub
    words = _content_words(q)
    if not words:
        return []
    return [e for e in cands
            if all(w in set(_words(_base_use(e.get("indication")))) for w in words)]


# ---------------------------------------------------------------- weight-for-age guard
# Added round 18 (merged 2026-12-24; vetter B round 17 C1; draft MED_DRAFT_18, vets MED_VET_18_A/B, merge
# MED_MERGE_18): a weight that is not plausible for the age (weight entered in grams or pounds, or with a
# slipped decimal point) gets no dose; the reply asks to check the units and shows the weight converted from
# g and lb (arithmetic, labelled). Limits come only from tools/data/growth_limits.json (sources and values in
# that file). Sex is not an input, so the widest of the male/female values is used. A real but unusual weight
# is let through when the indication carries a clause that is exactly "weight confirmed" (see
# _split_weight_confirm), unless the weight is one that cannot be a real kg weight (grams rule, 10 x rules).
WEIGHT_CONFIRM_PHRASE = "weight confirmed"
# Toggle kept per the owner's keep-features rule (lead ruling 1, round 18): True brings back the draft's
# warning-only path for adults above the 95th percentile (dose given with a CHECK UNITS warning). Default OFF:
# adults above the 95th are gated and need the confirm phrase, like children.
ADULT_HIGH_WARN_ONLY = False
# Toggle (lead follow-up ruling, round 18 - ruling 6 reverted): how the ceiling for ages over 5 and under 18 is
# smoothed. None (default, OFF) = the age's own-year 95th percentile (vetted draft). "next_year" = higher of this
# and next year's 95th (old ruling 6). "running_max" = highest 95th of all years from 5 to this age, plus the WHO
# 3 SD at 60 months. Smoothing removes the 5.0 y step and the 16 y dip but lets more pound entries through for
# ordinary-weight children; OFF only costs extra "weight confirmed" requests (the safe direction).
CEILING_SMOOTHING = None
# Toggle (round 19 merge, lead ruling A R3 / B R6 = vetter A's floor): under 5 y, a weight at or under one tenth
# of the WHO band cannot be confirmed. "hi_from_1y" (default) = under 1 y: -3 SD / 10; from 1 y to 5 y: 3 SD / 10.
# "lo" = -3 SD / 10 at every age under 5 (drafter's version). None = off (round 18: any low weight confirmable).
UNDER5_FLOOR = "hi_from_1y"
# Toggle (round 19 merge, lead ruling A R4; the owner may overturn): an 'lb' entry whose number, read as kg, is
# inside the sourced range is gated (confirmable) instead of warning-only. Overrides round 18 ruling 5 (over 5 y,
# under the 5th percentile = warning only) for lb entries only. False = ruling 5 for lb entries too.
LB_KG_READING_GATE = True
# a whole clause (split on ; , . newline) that is exactly the phrase, optionally followed by "yes"
_WCONF_EXACT_RE = re.compile(r"^\s*weight\s+confirmed(?:\s*[:=\-]?\s*yes)?\s*$", re.I)
_WCONF_ANY_RE = re.compile(r"\bweight\s+confirmed\b", re.I)
_CLAUSE_SPLIT_RE = re.compile(r"([;,.\n])")
_GROWTH = {}


def load_growth(path=None):
    if path is None:
        path = os.environ.get("HOMESTEAD_GROWTH") or os.path.join(_data_dir(), "growth_limits.json")
        if not os.path.exists(path):
            # growth limits are not part of a test fixture's data folder: use the package's own data
            path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data",
                                "growth_limits.json")
    if path not in _GROWTH:
        with open(path, encoding="utf-8") as f:
            _GROWTH[path] = json.load(f)
    return _GROWTH[path]


def _split_weight_confirm(indication):
    """(indication without the exact 'weight confirmed' clauses, True/False/None).
    Allow-list (lead ruling 3, round 18; vetter B B3/B4, vetter A F2): a confirmation counts only when a whole
    clause (split on ; , . newline) is exactly 'weight confirmed' (case-insensitive, optional ': yes' / ' yes').
    Only those clauses are removed. False (refused) when any other clause still carries the phrase (it stays in
    the indication, so condition matching and the condition-negation guard still see it), when a remaining
    clause about the weight is negated or doubted, or when a bare 'no'/'not' clause comes right before the
    exact clause. None = no exact clause and no phrase."""
    if indication is None:
        return None, None
    text = str(indication)
    parts = _CLAUSE_SPLIT_RE.split(text)          # [clause, sep, clause, sep, ..., clause]
    clauses, seps = parts[0::2], parts[1::2]
    exact = [i for i, c in enumerate(clauses) if _WCONF_EXACT_RE.match(c)]
    other_phrase = any(_WCONF_ANY_RE.search(c) for i, c in enumerate(clauses) if i not in exact)
    if not exact:
        return indication, (False if other_phrase else None)
    ok = not other_phrase
    for i in exact:
        # a bare negative answer just before the clause ("no, weight confirmed")
        j = i - 1
        while j >= 0 and not clauses[j].strip():
            j -= 1
        if j >= 0 and re.match(r"^\s*(?:no|not|nope|none|n)\s*[:\-]?\s*$", clauses[j], re.I):
            ok = False
    keep = [c for i, c in enumerate(clauses) if i not in exact]
    # negation guard on the remaining text: a remaining clause about the weight that is negated or doubted
    if any(re.search(r"\bweigh", c, re.I) and _negated(c) for c in keep):
        ok = False
    out = ""
    for i, c in enumerate(clauses):
        if i in exact:
            continue
        out += (seps[i - 1] if i > 0 else "") + c
    rest = re.sub(r"\s*([;,.\n])(\s*[;,.\n])+", r"\1", out)      # collapse separators left behind
    rest = re.sub(r"^[\s;,.]+|[\s;,.]+$", "", rest)
    return (rest or None), ok


def _who_band(age, g):
    """Widest WHO -3 SD .. 3 SD band (boys/girls) for the bracketing whole months (no interpolation)."""
    w = g["who_0_5"]
    m = age * 12.0
    lo_m, hi_m = int(math.floor(m + 1e-9)), int(math.ceil(m - 1e-9))
    lo_m, hi_m = max(0, min(60, lo_m)), max(0, min(60, hi_m))
    lo = min(w["boys"][str(lo_m)][0], w["girls"][str(lo_m)][0])
    hi = max(w["boys"][str(hi_m)][1], w["girls"][str(hi_m)][1])
    return lo, hi, "WHO Child Growth Standards weight-for-age simplified field tables, -3 SD to 3 SD (months %d-%d, boys and girls)" % (lo_m, hi_m)


def _adult_group(age):
    if age >= 80:
        return "80+"
    d = int(math.floor(age / 10.0)) * 10
    return "%d-%d" % (d, d + 9)


def _nhanes_rows(age, g):
    """[(label, [p5, p95]) ...] for this age's row (completed years, or adult age group), both sexes."""
    n = g["nhanes_5_plus"]
    if age < 20:
        k = str(int(math.floor(age)))
        return [("male age %s" % k, n["male"][k]), ("female age %s" % k, n["female"][k])]
    k = _adult_group(age)
    return [("men %s" % k, n["adult_male"][k]), ("women %s" % k, n["adult_female"][k])]


def _p95_ceiling_child(age, g, mode=None):
    """Ages over 5 and under 18: (ceiling, rows it rests on, label).
    mode None (default, CEILING_SMOOTHING OFF; lead follow-up ruling, round 18): this completed year's own 95th
    percentile, as in the vetted draft. "next_year" (old ruling 6 / vetter A F4): the higher of this year's and the
    next year's 95th (next year capped at 19). "running_max": the highest 95th of every year from 5 up to this
    one, and the WHO 3 SD at 60 months. Both smoothing modes remove the 5.0 y step and the NHANES dips (e.g.
    males 16 y) but let more pound entries through; mechanics only, no lower limit is changed."""
    n = g["nhanes_5_plus"]
    k = int(math.floor(age))

    def yr(y):
        return [("male age %d" % y, n["male"][str(y)]), ("female age %d" % y, n["female"][str(y)])]

    if mode is None:
        rows = yr(k)
        label = "95th percentile"
    elif mode == "next_year":
        rows = yr(k) + yr(min(19, k + 1))
        label = "95th percentile, higher of this year and next year"
    elif mode == "running_max":
        rows = [r for y in range(5, k + 1) for r in yr(y)]
        w = g["who_0_5"]
        rows += [("WHO boys 60 months 3 SD", [None, w["boys"]["60"][1]]),
                 ("WHO girls 60 months 3 SD", [None, w["girls"]["60"][1]])]
        label = "95th percentile, highest of all years from 5 to this age (and WHO 3 SD at 60 months)"
    else:
        raise ValueError("CEILING_SMOOTHING must be None, 'next_year' or 'running_max'")
    return max(r[1][1] for r in rows), rows, label


def weight_check(age, weight):
    """None if the weight is plausible for the age, else a dict describing the problem.
    'gate' True = no dose without the confirm phrase; False = warning only (dose still given).
    'confirmable' False = the confirm phrase cannot let this weight through."""
    g = load_growth()
    lbkg = float(g["units"]["pound_kg"])
    birth_lo = min(g["who_0_5"]["boys"]["0"][0], g["who_0_5"]["girls"]["0"][0])
    confirmable = True
    if age <= 5.0 + 1e-9:
        lo, hi, src = _who_band(age, g)
        ceil_label = "WHO 3 SD"
        gate = True
        if weight >= 1000.0 * birth_lo - 1e-9:
            prob, confirmable = "high", False
            rule = _gram_rule(g, birth_lo)
        elif weight >= 10.0 * hi - 1e-9:
            prob, confirmable = "high", False
            rule = _ten_x_rule(hi, ceil_label)
        elif UNDER5_FLOOR and weight <= (lo if UNDER5_FLOOR == "lo" or age < 1.0 else hi) / 10.0 + 1e-9:
            prob, confirmable = "low", False
            rule = _under5_floor_rule(lo if UNDER5_FLOOR == "lo" or age < 1.0 else hi,
                                      UNDER5_FLOOR == "lo" or age < 1.0)
        elif weight < lo - 1e-9:
            prob, rule = "low", "below the lowest sourced value for this age (%s kg, -3 SD)" % _fmt_w(lo)
        elif weight > hi + 1e-9:
            prob, rule = "high", "above the highest sourced value for this age (%s kg, 3 SD)" % _fmt_w(hi)
        else:
            return None
    else:
        rows = _nhanes_rows(age, g)
        p5 = min(r[1][0] for r in rows)
        p95_own = max(r[1][1] for r in rows)
        if age < ADULT_YEARS:
            p95, crow, ceil_label = _p95_ceiling_child(age, g, CEILING_SMOOTHING)
            src_rows = rows + [r for r in crow if r not in rows]
        else:
            p95, ceil_label, src_rows = p95_own, "95th percentile", rows
        lo, hi = p5, p95
        src = ("CDC/NCHS Anthropometric Reference Data 2015-2018, weight 5th-95th percentile (%s)" %
               ", ".join(r[0] for r in src_rows))
        gate = True
        if weight >= 1000.0 * birth_lo - 1e-9:
            prob, confirmable = "high", False
            rule = _gram_rule(g, birth_lo)
        elif weight >= 10.0 * p95 - 1e-9:
            prob, confirmable = "high", False
            rule = _ten_x_rule(p95, ceil_label)
        elif weight <= p95_own / 10.0 + 1e-9:
            prob, confirmable = "low", False
            rule = ("at or under one tenth of the 95th percentile for this age (%s kg / 10 = %s kg): inference - "
                    "no real person of this age weighs that little; a slipped decimal point is likely" % (
                        _fmt_w(p95_own), _fmt_w(p95_own / 10.0)))
        elif weight > p95 + 1e-9:
            prob = "high"
            if age < ADULT_YEARS:
                rule = ("above the 95th percentile for this age (%s kg)" % _fmt_w(p95) if CEILING_SMOOTHING is None
                        else "above the 95th percentile for this age (%s kg, %s)" % (_fmt_w(p95), ceil_label))
            else:
                rule = ("above the 95th percentile for this age (%s kg); no sourced adult ceiling is held - "
                        "confirm if real" % _fmt_w(p95))
                if ADULT_HIGH_WARN_ONLY:
                    gate = False
        elif weight < p5 - 1e-9:
            # lead ruling 5 / vetter B M1: over 5 y, under the 5th percentile -> warning only, dose still given
            prob, gate = "low", False
            rule = ("below the 5th percentile for this age (%s kg); about 5%% of real people of this age are lighter, "
                    "so the dose is given - check the units" % _fmt_w(p5))
        else:
            return None
    hints = {"if_entered_in_grams_kg": round(weight / 1000.0, 3),
             "if_entered_in_pounds_kg": round(weight * lbkg, 2)}
    if prob == "low":
        hints["if_decimal_point_slipped_kg"] = round(weight * 10.0, 2)
    inside = {k: (lo - 1e-9 <= v <= hi + 1e-9) for k, v in hints.items()}
    arith = "; ".join(
        ["%s / 1000 = %s kg (if grams)" % (_fmt_w(weight), _fmt_w(hints["if_entered_in_grams_kg"])),
         "%s x %s = %s kg (if pounds; 1 lb = %s kg, NIST)" % (_fmt_w(weight), lbkg, _fmt_w(hints["if_entered_in_pounds_kg"]), lbkg)]
        + (["%s x 10 = %s kg (if the decimal point slipped)" % (_fmt_w(weight), _fmt_w(hints["if_decimal_point_slipped_kg"]))]
           if prob == "low" else []))
    return {"problem": prob, "gate": gate, "confirmable": confirmable, "rule": rule, "sourced_range_kg": [lo, hi], "range_source": src,
            "hints_kg": hints, "hint_inside_sourced_range": inside, "hint_arithmetic": arith}


def _gram_rule(g, birth_lo):
    return ("at or over %s kg = 1000 x %s kg (the lowest sourced weight at any age, WHO -3 SD at birth): "
            "inference - read as grams it is a possible human weight, read as kg it is over %s times the "
            "highest 95th percentile held (%s kg), so it cannot be confirmed as kg" % (
                _fmt(1000.0 * birth_lo), _fmt(birth_lo),
                _fmt(math.floor(1000.0 * birth_lo / _max_p95(g))), _fmt(_max_p95(g))))


def _ten_x_rule(ceiling, label):
    # lead ruling 2 / vetter B B1, vetter A F5, vetter B L3: same one-decimal error model as the low rule
    return ("at or over 10 x the highest sourced value for this age (10 x %s kg = %s kg, %s): inference - "
            "the same decimal-slip error model as the low rule (factor 10); no real person of this age weighs "
            "that much, so it cannot be confirmed as kg" % (_fmt(ceiling), _fmt(10.0 * ceiling), label))


def _under5_floor_rule(base, bottom):
    # round 19 merge, lead ruling A R3 / B R6 (vetter A's version): no new number - 10 is the existing
    # decimal-slip factor and both band ends are the sourced WHO values already used above
    if bottom:
        return ("at or under one tenth of the lowest sourced value for this age (WHO -3 SD %s kg / 10 = %s kg): "
                "inference - the same decimal-slip error model as the other rules (factor 10); under 1 year the "
                "floor uses the bottom of the band to leave room for premature babies, but no real baby weighs "
                "this little, so it cannot be confirmed" % (_fmt_w(base), _fmt_w(base / 10.0)))
    return ("at or under one tenth of the highest sourced value for this age (WHO 3 SD %s kg / 10 = %s kg): "
            "inference - a one-decimal slip of any real weight at this age lands here (the same rule as over 5 "
            "years, which uses the top of the band); no real child of this age weighs this little, so it cannot "
            "be confirmed" % (_fmt_w(base), _fmt_w(base / 10.0)))


def _max_p95(g):
    n = g["nhanes_5_plus"]
    return max(v[1] for part in ("male", "female", "adult_male", "adult_female") for v in n[part].values())


_BABY_CONFIRMED_CAUTION = (
    "Baby under 1 year with a weight outside the sourced range: premature, very small or unusually large babies - "
    "check this entry's own weight and newborn limits, and get help from a trained person if you can.")


# ---------------------------------------------------------------- weight unit (round 19)
# Added round 19 (draft MED_DRAFT_19): the round 18 guard cannot catch a light person whose weight in pounds
# still looks like a plausible kg weight (MED_MERGE_18 "known weak spots"). The fix makes the unit explicit:
# every call names the unit the person was weighed in (weight_unit "kg", "lb" or "g"); the tool converts to kg
# (1 lb = 0.45359237 kg, NIST Handbook 44, from growth_limits.json "units"; 1 g = 1/1000 kg, the same arithmetic
# the round 18 guard already uses) BEFORE every check (round 18 guard, confirms, negation guard, bands). A call
# with no unit gets no dose and is asked for the unit; kg is never assumed.
# Toggle kept per the owner's keep-features rule: True = old behaviour (a missing unit is read as kg, the reply
# is the pre-round-19 reply plus a 'weight_unit_note'). Default OFF.
ASSUME_KG_WHEN_UNIT_MISSING = False
WEIGHT_UNITS = ("kg", "lb", "g")
_UNIT_ALIASES = {
    "kg": "kg", "kgs": "kg", "kilo": "kg", "kilos": "kg", "kilogram": "kg", "kilograms": "kg",
    "kilogramme": "kg", "kilogrammes": "kg",
    "lb": "lb", "lbs": "lb", "pound": "lb", "pounds": "lb",
    "g": "g", "gram": "g", "grams": "g", "gramme": "g", "grammes": "g",
}
# units that are real but not accepted: each gets its own message (a wrong reading would be a factor-of-1000 or
# mixed-unit error); no conversion factor is held for them
_UNIT_REFUSED = {
    "mg": "milligrams", "milligram": "milligrams", "milligrams": "milligrams",
    "mcg": "micrograms", "ug": "micrograms", "\u00b5g": "micrograms", "\u03bcg": "micrograms", "microgram": "micrograms",
    "micrograms": "micrograms",
    "oz": "ounces", "ounce": "ounces", "ounces": "ounces",
    "st": "stone", "stone": "stone", "stones": "stone",
    "t": "tonnes", "ton": "tonnes", "tons": "tonnes", "tonne": "tonnes", "tonnes": "tonnes",
}
_UNIT_HELP = ("Set weight_unit to the unit the person was actually weighed in: 'kg' (kilograms), 'lb' (pounds) or "
              "'g' (grams). Give the number exactly as read on the scale - do not convert it yourself; the tool "
              "converts it to kg (1 lb = 0.45359237 kg, NIST; 1 g = 1/1000 kg).")


def parse_weight_unit(unit):
    """('kg'|'lb'|'g', None) or (None, reason). Case and spaces do not matter; one trailing '.' is allowed."""
    if unit is None:
        return None, "missing"
    if not isinstance(unit, str):
        return None, "bad"
    # vetter A O4: NFKC folds fullwidth and compatibility forms (e.g. fullwidth 'kg', the single-character kg
    # sign U+338F) into plain text before matching
    s = " ".join(unicodedata.normalize("NFKC", unit).lower().split())
    if s.endswith("."):
        s = s[:-1].strip()
    if s == "":
        return None, "missing"
    if s in _UNIT_ALIASES:
        return _UNIT_ALIASES[s], None
    if s in _UNIT_REFUSED or re.search(r"\b(?:oz|ounces?)\b", s):
        return None, "refused:" + _UNIT_REFUSED.get(s, "ounces")
    return None, "bad"


def _unit_error(reason, unit, value, medicine, age_years):
    if reason == "missing":
        msg = ("WEIGHT UNIT MISSING - NO DOSE GIVEN. The weight %s was given without its unit, and the tool does not "
               "assume kg (a weight in pounds can look like a real kg weight). Ask how the person was weighed, then "
               "call again with the same number and weight_unit. %s" % (value, _UNIT_HELP))
    elif reason.startswith("refused:"):
        what = reason.split(":", 1)[1]
        msg = ("WEIGHT UNIT NOT ACCEPTED - NO DOSE GIVEN. weight_unit %r reads as %s, which this tool does not take. "
               "%s%s" % (unit, what, _UNIT_HELP,
                         " Pounds-and-ounces readings: weigh again in kg or g if you can, or get help from a trained "
                         "person; do not type the ounces as a decimal of the pounds." if what == "ounces" else ""))
    else:
        msg = "WEIGHT UNIT NOT RECOGNISED - NO DOSE GIVEN. weight_unit %r is not a unit this tool knows. %s" % (
            unit, _UNIT_HELP)
    return {"error": msg, "weight_unit_required": True, "weight_unit_options": list(WEIGHT_UNITS),
            "weight_unit_entered": unit, "weight_entered": value, "medicine": medicine, "age_years": age_years}


def _medicine_unknown(medicine):
    """The pre-round-19 'No vetted entry' reply if the medicine is not in the table, else None."""
    table = load_table()
    key = _n(medicine)
    for e in table.get("entries", []):
        if _n(e.get("name")) == key or key in {_n(a) for a in e.get("alternative_names") or []}:
            return None
    return {"error": "No vetted entry for medicine '%s'. It is not in the dose table; "
                     "do not guess a dose." % medicine, "excluded": table.get("excluded")}


def to_kg(value, unit):
    """(kg, arithmetic text). value must already be a finite float; unit one of WEIGHT_UNITS."""
    if unit == "kg":
        return value, "%s kg (entered in kg, no conversion)" % _fmt_w(value)
    if unit == "lb":
        f = float(load_growth()["units"]["pound_kg"])
        kg = value * f
        return kg, "%s lb x %s = %s kg (1 lb = %s kg, NIST)" % (_fmt_w(value), f, _fmt_w(kg), f)
    kg = value / 1000.0
    return kg, "%s g / 1000 = %s kg" % (_fmt_w(value), _fmt_w(kg))


def _unit_hints(value, unit, kg, chk):
    """Round 19: when the unit was given as lb or g, the hints read the ENTERED number in the other units
    (what it would be if the unit was wrong), not the converted kg number."""
    lbkg = float(load_growth()["units"]["pound_kg"])
    lo, hi = chk["sourced_range_kg"]
    hints, parts = {}, []
    if unit == "lb":
        hints["if_unit_was_kg_kg"] = round(value, 3)
        hints["if_unit_was_g_kg"] = round(value / 1000.0, 3)
        parts += ["%s kg (if the number was kg)" % _fmt_w(value),
                  "%s / 1000 = %s kg (if grams)" % (_fmt_w(value), _fmt_w(value / 1000.0))]
    else:  # g
        hints["if_unit_was_kg_kg"] = round(value, 3)
        hints["if_unit_was_lb_kg"] = round(value * lbkg, 2)
        parts += ["%s kg (if the number was kg)" % _fmt_w(value),
                  "%s x %s = %s kg (if pounds; 1 lb = %s kg, NIST)" % (_fmt_w(value), lbkg, _fmt_w(value * lbkg), lbkg)]
    if chk["problem"] == "low":
        hints["if_decimal_point_slipped_kg"] = round(kg * 10.0, 2)
        parts.append("%s x 10 = %s kg (if the decimal point slipped)" % (_fmt_w(kg), _fmt_w(kg * 10.0)))
    chk = dict(chk)
    chk["hints_kg"] = hints
    chk["hint_inside_sourced_range"] = {k: (lo - 1e-9 <= v <= hi + 1e-9) for k, v in hints.items()}
    chk["hint_arithmetic"] = "; ".join(parts)
    return chk


# ---------------------------------------------------------------- main API
def drug_dose(medicine, age_years, weight=None, indication=None, route=None,
              strength_mg=None, strength_per_ml=None, pregnant=None, weight_confirmed=None,
              weight_unit=None, *, weight_kg=None):
    """drug_dose(medicine, age_years, weight, indication=None, route=None, strength_mg=None,
    strength_per_ml=None, pregnant=None, weight_confirmed=None, weight_unit=None, *, weight_kg=None)

    Round 19: weight_unit ('kg', 'lb' or 'g') is required. weight (the third positional argument) is the number
    exactly as weighed; it is read in weight_unit and converted to kg before every check. Never convert it
    yourself. weight_kg is a keyword-only legacy name: it is accepted only with weight_unit 'kg' (a number
    named kg sent with 'lb' or 'g' is refused - lead ruling A R1). weight_confirmed=True is the same as adding a
    ', weight confirmed' clause to the indication (same rules)."""
    # round 21 (drafter 2026-12-24; vetter A round 19 O2): True/False is not a weight. Python reads True as 1 and
    # False as 0, so weight=True was a 1 kg dose (the weight guard only gated it). Refused before anything else.
    if isinstance(weight, bool) or isinstance(weight_kg, bool):
        return {"error": "WEIGHT IS NOT A NUMBER - NO DOSE GIVEN. The weight was given as true/false (%r), not as "
                         "the number on the scale. Call again with weight set to the number exactly as weighed "
                         "and weight_unit. %s" % (weight if isinstance(weight, bool) else weight_kg, _UNIT_HELP),
                "weight_unit_options": list(WEIGHT_UNITS)}
    # vetter B round 21 (R1; lead ruling 4): the same for age and the strength numbers. age_years=True was read as
    # 1 year (a dose for a 1-year-old), False as a newborn; strength_mg=True as a 1 mg tablet (tablet count off).
    for _nm, _v in (("age_years", age_years), ("strength_mg", strength_mg), ("strength_per_ml", strength_per_ml)):
        if isinstance(_v, bool):
            return {"error": "%s IS NOT A NUMBER - NO DOSE GIVEN. %s was given as true/false (%r), not as a "
                             "number. Call again with %s set to the number." % (_nm.upper(), _nm, _v, _nm)}
    # post-check 21 (P2): a strength must be a finite number above 0. Before, strength_mg=-5 gave '-54 tablets',
    # strength_mg='250' or NaN crashed the tool, and 0 was ignored without a word. Numeric text is read as a
    # number, as age and weight are.
    _strength = {}
    for _nm, _v in (("strength_mg", strength_mg), ("strength_per_ml", strength_per_ml)):
        if _v is None:
            continue
        try:
            _f = float(_v)
        except (TypeError, ValueError):
            _f = None
        if _f is None or not math.isfinite(_f) or _f <= 0:
            return {"error": "%s IS NOT A USABLE NUMBER - NO DOSE GIVEN. %s was given as %r; it must be the "
                             "strength printed on the pack, a number above 0. Call again with %s set to that "
                             "number, or leave it out to get the dose in mg only." % (_nm.upper(), _nm, _v, _nm)}
        _strength[_nm] = _f
    strength_mg, strength_per_ml = _strength.get("strength_mg"), _strength.get("strength_per_ml")
    if weight is not None and weight_kg is not None and weight is not weight_kg:
        same = False
        try:
            same = float(weight) == float(weight_kg)
        except (TypeError, ValueError):
            pass
        if not same:
            return {"error": "Give the weight once: 'weight' and its legacy name 'weight_kg' were both given with "
                             "different numbers (%s and %s). No dose given." % (weight, weight_kg)}
    value = weight if weight is not None else weight_kg
    if value is None:
        return {"error": "weight missing - no dose given. Call again with weight (the number on the scale) and "
                         "weight_unit. " + _UNIT_HELP, "weight_unit_options": list(WEIGHT_UNITS)}
    unit, why = parse_weight_unit(weight_unit)
    if weight_kg is not None and unit in ("lb", "g"):
        # lead ruling A R1: the legacy name says kg, so pairing it with another unit is a contradiction (often a
        # number the caller already converted) - reading it in that unit would convert a second time
        return {"error": "WEIGHT NAME AND UNIT DISAGREE - NO DOSE GIVEN. weight_kg (legacy name) means the number "
                         "is in kg, but weight_unit is %r. Call again with weight set to the number exactly as "
                         "weighed and weight_unit set to the unit it was weighed in. %s" % (weight_unit, _UNIT_HELP),
                "weight_unit_required": True, "weight_unit_options": list(WEIGHT_UNITS),
                "weight_unit_entered": weight_unit, "weight_entered": value, "medicine": medicine,
                "age_years": age_years}
    if unit is None and why == "missing" and ASSUME_KG_WHEN_UNIT_MISSING:
        res = _drug_dose_kg(medicine, age_years, value, indication, route, strength_mg, strength_per_ml,
                            pregnant, weight_confirmed, entered=None)
        if isinstance(res, dict):
            res["weight_unit_note"] = ("No weight_unit was given; the number was read as kg (compatibility toggle "
                                       "ASSUME_KG_WHEN_UNIT_MISSING is on). If it was pounds or grams, call again "
                                       "with weight_unit.")
        return res
    if unit is None:
        unknown = _medicine_unknown(medicine)
        if unknown is not None:
            return unknown
        return _unit_error(why, weight_unit, value, medicine, age_years)
    try:
        v = float(value)
    except (TypeError, ValueError):
        v = None
    if v is None or not math.isfinite(v):
        # not a number: the round 18 reply ("age_years and weight_kg must be numbers.")
        res = _drug_dose_kg(medicine, age_years, value, indication, route, strength_mg, strength_per_ml,
                            pregnant, weight_confirmed, entered=None)
        return res
    kg, conv = to_kg(v, unit)
    entered = {"value": v, "unit": unit, "weight_kg": kg, "conversion": conv}
    res = _drug_dose_kg(medicine, age_years, kg, indication, route, strength_mg, strength_per_ml,
                        pregnant, weight_confirmed, entered=entered)
    err = str(res.get("error") or "") if isinstance(res, dict) else ""
    if (unit != "kg" and isinstance(res, dict)
            and not (err.startswith("age_years") or err.startswith("No vetted entry for medicine"))):
        # lb / g only: the reply shows the number as entered and the conversion. kg replies (and input errors:
        # bad age / weight, unknown medicine) stay the round 18 reply, apart from the CHECK wording for kg.
        res["weight_entered"] = entered
    return res


def _drug_dose_kg(medicine, age_years, weight_kg, indication=None, route=None,
                  strength_mg=None, strength_per_ml=None, pregnant=None, weight_confirmed=None, entered=None):
    """The round 18 public drug_dose, now fed a kg weight. entered=None gives the round 18 wording exactly
    (compatibility toggle); entered = the round 19 unit record gives unit-aware wording."""
    if weight_confirmed is True:
        indication = (str(indication) + ", " if indication not in (None, "") else "") + WEIGHT_CONFIRM_PHRASE
    indication, wconf = _split_weight_confirm(indication)
    res = _drug_dose_preg(medicine, age_years, weight_kg, indication, route,
                          strength_mg, strength_per_ml, pregnant)
    if not isinstance(res, dict):
        return res
    err = str(res.get("error") or "")
    if err.startswith("age_years") or err.startswith("No vetted entry for medicine"):
        return res
    age, weight = float(age_years), float(weight_kg)
    chk = weight_check(age, weight)
    if chk is None:
        return res
    unit = entered["unit"] if entered else None
    if unit in ("lb", "g"):
        chk = _unit_hints(entered["value"], unit, weight, chk)
        ent_txt = " (entered as %s %s; %s)" % (_fmt_w(entered["value"]), unit, entered["conversion"])
    else:
        ent_txt = ""
    if (not chk["gate"] and unit == "lb" and LB_KG_READING_GATE
            and chk["hint_inside_sourced_range"].get("if_unit_was_kg_kg")):
        # lead ruling A R4 (round 19 merge; the owner may overturn): overrides round 18 ruling 5 (warning only)
        # for lb entries. The same number read as kg is a normal weight for this age, so a kg number sent as 'lb'
        # (a dose for about 2.2 x too little) is likely: no dose until the weight is confirmed. No new number.
        chk = dict(chk)
        chk["gate"] = True
        chk["rule"] = chk["rule"].replace(", so the dose is given - check the units", "") + (
            "; read as kg, the same number (%s kg) is inside the sourced range for this age: inference - a kg "
            "weight sent as 'lb' is likely, so it must be confirmed (round 19 lead ruling, vetter A R4)" % (
                _fmt_w(chk["hints_kg"]["if_unit_was_kg_kg"])))
    if not chk["gate"]:
        no_dose = "dose" not in res and "doses" not in res
        if no_dose and ", so the dose is given - check the units" in chk["rule"]:
            # vetter A O5: this reply holds no dose (an error or a list to choose from), so do not say one is given
            chk = dict(chk)
            chk["rule"] = chk["rule"].replace(", so the dose is given - check the units", " - check the units")
        if unit in ("lb", "g"):
            res["weight_units_warning"] = (
                "CHECK UNITS: %s kg%s is %s. Make sure the unit is right (if the number was really kg it is %s kg; "
                "if the decimal point slipped it is %s kg - arithmetic: %s). The result above is for %s kg." % (
                    _fmt_w(weight), ent_txt, chk["rule"], _fmt_w(chk["hints_kg"]["if_unit_was_kg_kg"]),
                    _fmt_w(chk["hints_kg"].get("if_decimal_point_slipped_kg", weight * 10.0)),
                    chk["hint_arithmetic"], _fmt_w(weight)))
        elif chk["problem"] == "low":
            res["weight_units_warning"] = (
                "CHECK UNITS: %s kg is %s. Make sure the weight is in kg and the decimal point is right (if the decimal "
                "point slipped it is %s kg - arithmetic: %s). The result above is for %s kg." % (
                    _fmt_w(weight), chk["rule"], _fmt_w(chk["hints_kg"]["if_decimal_point_slipped_kg"]),
                    (chk["hint_arithmetic"] if unit is None else
                     "%s x 10 = %s kg" % (_fmt_w(weight), _fmt_w(chk["hints_kg"]["if_decimal_point_slipped_kg"]))),
                    _fmt_w(weight)))
        elif unit == "kg":
            # vetter B O2: no converted pounds / grams number for a kg entry (the caller would re-send it as kg);
            # _KG_RECALL below asks for the same number with its unit instead
            res["weight_units_warning"] = (
                "CHECK UNITS: %s kg is %s. Make sure the weight is in kg. The result above is for %s kg." % (
                    _fmt_w(weight), chk["rule"], _fmt_w(weight)))
        else:
            res["weight_units_warning"] = (
                "CHECK UNITS: %s kg is %s. Make sure the weight is in kg (if it was pounds it is %s kg; if grams, %s kg - "
                "arithmetic: %s). The result above is for %s kg." % (
                    _fmt_w(weight), chk["rule"], _fmt_w(chk["hints_kg"]["if_entered_in_pounds_kg"]),
                    _fmt_w(chk["hints_kg"]["if_entered_in_grams_kg"]), chk["hint_arithmetic"], _fmt_w(weight)))
        if unit == "kg":
            res["weight_units_warning"] += _KG_RECALL
        if no_dose:
            res["weight_units_warning"] = res["weight_units_warning"].replace(
                " The result above is for %s kg." % _fmt_w(weight), " No dose is in this reply.")
        res["weight_check"] = chk
        return res
    if wconf is True and chk["confirmable"]:
        res["weight_confirmed_note"] = (
            "The weight %s kg%s is %s for age %s years (%s). The caller confirmed it is a real weight%s, so the "
            "result is for %s kg." % (_fmt_w(weight), ent_txt, chk["rule"], _fmt_w(age), chk["range_source"],
                                      " in kg" if unit in (None, "kg") else
                                      # vetter A O3: lb / g - the number as weighed, in its unit
                                      " as weighed (%s %s)" % (_fmt_w(entered["value"]), unit), _fmt_w(weight)))
        if age < 1.0:
            # lead ruling 7 / vetter A: wording only, no number
            res["weight_confirmed_caution"] = _BABY_CONFIRMED_CAUTION
        res["weight_check"] = chk
        return res
    if unit in ("lb", "g"):
        h = chk["hints_kg"]
        other = ("if grams, %s kg" % _fmt_w(h["if_unit_was_g_kg"]) if unit == "lb"
                 else "if pounds, %s kg" % _fmt_w(h["if_unit_was_lb_kg"]))
        head = ("CHECK THE WEIGHT - NO DOSE GIVEN. %s kg%s is %s for age %s years (%s, sourced range %s-%s kg). "
                "Is the unit right? If the number was really kg it is %s kg; %s%s (arithmetic: %s). Weigh again or "
                "re-check the unit and call again with the number as weighed and its weight_unit. " % (
                    _fmt_w(weight), ent_txt, chk["rule"], _fmt_w(age), chk["range_source"],
                    _fmt_w(chk["sourced_range_kg"][0]), _fmt_w(chk["sourced_range_kg"][1]),
                    _fmt_w(h["if_unit_was_kg_kg"]), other,
                    ("; if the decimal point slipped it is %s kg" % _fmt_w(h["if_decimal_point_slipped_kg"])
                     if "if_decimal_point_slipped_kg" in h else ""),
                    chk["hint_arithmetic"]))
    elif unit == "kg":
        # vetter B O2 (lead): no converted number - the caller is asked for the same number with its unit
        head = ("CHECK THE WEIGHT - NO DOSE GIVEN. %s kg is %s for age %s years (%s, sourced range %s-%s kg). "
                "Is the weight in kg? If the person was weighed in pounds or grams, call again with the same "
                "number and weight_unit 'lb' or 'g' - do not convert it yourself%s. Weigh again or re-check the "
                "units and call again with the number as weighed and its weight_unit (kg, lb or g). " % (
                    _fmt_w(weight), chk["rule"], _fmt_w(age), chk["range_source"], _fmt_w(chk["sourced_range_kg"][0]),
                    _fmt_w(chk["sourced_range_kg"][1]),
                    ("; if the decimal point slipped it is %s kg (%s x 10)" % (
                        _fmt_w(chk["hints_kg"]["if_decimal_point_slipped_kg"]), _fmt_w(weight))
                     if "if_decimal_point_slipped_kg" in chk["hints_kg"] else "")))
    else:
        head = ("CHECK THE WEIGHT - NO DOSE GIVEN. %s kg is %s for age %s years (%s, sourced range %s-%s kg). "
                "Is the weight in kg? If it was entered in grams it is %s kg; if in pounds it is %s kg%s "
                "(arithmetic: %s). %s " % (
                    _fmt_w(weight), chk["rule"], _fmt_w(age), chk["range_source"], _fmt_w(chk["sourced_range_kg"][0]),
                    _fmt_w(chk["sourced_range_kg"][1]), _fmt_w(chk["hints_kg"]["if_entered_in_grams_kg"]),
                    _fmt_w(chk["hints_kg"]["if_entered_in_pounds_kg"]),
                    ("; if the decimal point slipped it is %s kg" % _fmt_w(chk["hints_kg"]["if_decimal_point_slipped_kg"])
                     if "if_decimal_point_slipped_kg" in chk["hints_kg"] else ""),
                    chk["hint_arithmetic"],
                    ("Weigh again or re-check the units and call again with the weight in kg." if unit is None else
                     "Weigh again or re-check the units and call again with the number as weighed and its "
                     "weight_unit (kg, lb or g) - do not convert it yourself.")))
    msg = head + (
        ("If %s really is the person's weight%s, call again with a separate clause that is exactly '%s' "
         "added to the indication (e.g. '..., %s')." % (
             ("%s kg" % _fmt_w(weight)) if unit in (None, "kg") else ("%s %s" % (_fmt_w(entered["value"]), unit)),
             "" if unit in (None, "kg") else " as weighed",  # vetter A O3
             WEIGHT_CONFIRM_PHRASE, WEIGHT_CONFIRM_PHRASE)) if chk["confirmable"] else
        ("This weight cannot be confirmed as kg (see the rule above); re-enter it in kg. If the weight "
         "really cannot be entered any other way, get help from a trained person." if unit is None else
         "This weight cannot be confirmed (see the rule above); re-check the number and its unit. If the weight "
         "really cannot be entered any other way, get help from a trained person."))
    if wconf is True and not chk["confirmable"]:
        msg += " (The weight confirm phrase does not apply to this weight.)"
    if wconf is False:
        msg += (" (The weight confirm phrase was found but not as a clause on its own, or was negated or doubted, "
                "so it does not count.)")
    out = {"weight_check": chk, "error": msg, "medicine": medicine, "age_years": age, "weight_kg_entered": weight}
    if chk["confirmable"]:
        out["confirm_phrase"] = WEIGHT_CONFIRM_PHRASE
    return out


_KG_RECALL = (" If the person was weighed in pounds or grams, call again with that number and weight_unit 'lb' or "
              "'g' - do not convert it yourself.")


def _drug_dose_preg(medicine, age_years, weight_kg, indication=None, route=None,
                    strength_mg=None, strength_per_ml=None, pregnant=None):
    res = _drug_dose(medicine, age_years, weight_kg, indication, route,
                     strength_mg, strength_per_ml, pregnant)
    if pregnant is True and isinstance(res, dict) and res.get("id"):
        e = next((x for x in load_table().get("entries", []) if x.get("id") == res["id"]), None)
        if e and e.get("avoid_in_pregnancy"):
            res["pregnancy_warning"] = _AVOID_PREG_MSG
            res["pregnancy_cautions"] = [c for c in (e.get("contraindications") or [])
                                         if "pregnan" in str(c).lower() or "trimester" in str(c).lower()]
    return res


def _drug_dose(medicine, age_years, weight_kg, indication=None, route=None,
               strength_mg=None, strength_per_ml=None, pregnant=None):
    try:
        age = float(age_years)
        weight = float(weight_kg)
    except (TypeError, ValueError):
        return {"error": "age_years and weight_kg must be numbers."}
    if not (math.isfinite(age) and math.isfinite(weight)):
        # round 18 (lead ruling 4; vetter A F3, vetter B B2): NaN / infinity are not numbers for this purpose
        return {"error": "age_years and weight_kg must be numbers."}
    if age < 0 or weight <= 0:
        return {"error": "age_years must be 0 or more and weight_kg more than 0."}

    table = load_table()
    entries = table.get("entries", [])
    key = _n(medicine)
    cands = [e for e in entries
             if _n(e.get("name")) == key or key in {_n(a) for a in e.get("alternative_names") or []}]
    if not cands:
        return {"error": "No vetted entry for medicine '%s'. It is not in the dose table; "
                         "do not guess a dose." % medicine,
                "excluded": table.get("excluded")}
    name = cands[0].get("name")
    if route:
        rc = [e for e in cands if _n(e.get("route")) == _n(route)]
        if not rc:
            return {"error": "No vetted %s entry for route '%s'. Listed routes: %s" % (
                name, route, ", ".join(sorted({str(e.get('route')) for e in cands})))}
        cands = rc

    if indication:
        matched = _match_indication(cands, indication)
        qi = " ".join(str(indication).lower().split())
        matched = [e for e in matched if not _excluded_by_words(e, qi)]
        if not matched:
            return {"error": "No vetted %s entry for '%s'. Listed uses: %s" % (
                name, indication, "; ".join(
                    "%s (%s)" % (it["use"], ", ".join(it["ids"])) for it in _uses_list(cands)))}
    else:
        matched = cands
    uses = _uses_list(matched)
    if len({u["use"].lower() for u in uses}) > 1 or len({u["route"] for u in uses}) > 1:
        return {"choose": uses,
                "message": "%s has several vetted uses/routes. Call again with indication set to "
                           "one of the uses or ids (and route if needed)." % name}

    # entries that apply only under a condition (e.g. severe allergy) must be confirmed:
    # the caller names the entry id or puts a confirm keyword in the indication (added 2026-12-23)
    q = " ".join(str(indication or "").lower().split())
    gated = [e for e in matched if e.get("confirm_condition")]
    if gated:
        def _confirmed(e):
            cc = e["confirm_condition"]
            if q == str(e.get("id", "")).lower():
                return True
            # the entry's own use text (e.g. copied from a "choose" reply) never confirms: remove it
            # before looking for confirm keywords (added 2026-12-24, confirm use-text fix)
            if _negated(q) or not any(k.lower() in _strip_own_use(e, q) for k in cc.get("keywords", [])):
                return False
            need = {w.lower() for w in cc.get("requires_any_word") or []}
            # round 21 merge (lead ruling 6, vetter B O3): a required word right after no/without/non ('no wound')
            # vetoes the confirmation, even if the entry's own use text names it elsewhere in the call
            return not need or (bool(need & set(_words(q))) and not (need & _negated_words(q)))
        if not all(_confirmed(e) for e in gated):
            return {"confirm": [{"id": e.get("id"), "question": e["confirm_condition"].get("question")}
                                for e in gated if not _confirmed(e)],
                    "message": "%s for this use applies only under a condition. Answer the question; if yes, "
                               "call again with indication set to the entry id. If no, use the first-line "
                               "medicine named in the entry's seek_help." % name,
                    "seek_help": [s for e in gated for s in (e.get("seek_help") or [])][:6]}

    # same main use and route: prefer the first entry that covers the person
    chosen = None
    for e in matched:
        if _entry_refusal(e, age, weight, pregnant) is None:
            chosen = e
            break
    if chosen is None:
        # no main dose covers: take the first entry whose covers_outside_main alternative does,
        # so that dose comes on the first call (lead decision round 13, vetter B C1: adults
        # 25-<30 kg on the age-gated WHO TB entries got only use_instead)
        for e in matched:
            if (_entry_refusal(e, age, weight, pregnant) != _PREG_ONLY_MSG
                    and _alt_covers(e, age, weight, pregnant)):
                chosen = e
                break
    e = chosen or matched[0]
    reason = _entry_refusal(e, age, weight, pregnant)
    # several entries for this use and none covers the person: the refusal names every entry's
    # limits, nearest first, not only the first entry's (fixed 2026-12-23: newborn lactulose
    # said "not covered under age 15", from the adult entry)
    nearest, checked, multi_reason = None, None, None
    if chosen is None and len(matched) > 1 and reason != _PREG_ONLY_MSG:
        ranked = sorted(matched, key=lambda x: _distance(x, age, weight))  # stable: table order on ties
        nearest = ranked[0]
        checked = [{"id": x.get("id"), "indication": x.get("indication"), "covers": _range_text(x),
                    "reason": _entry_refusal(x, age, weight, pregnant)} for x in ranked]
        multi_reason = ("None of the %d vetted %s entries for this use covers this person. Nearest: %s (%s): %s "
                        "Others: %s." % (len(matched), name, nearest.get("id"), _range_text(nearest),
                                        checked[0]["reason"],
                                        "; ".join("%s (%s)" % (c["id"], c["covers"]) for c in checked[1:])))
    res = _common(e)
    res.update({"medicine": medicine, "age_years": age, "weight_kg": weight})
    if e.get("status") != "Verified":
        res["status_note"] = (table.get("status_meanings") or {}).get(e.get("status"), "")

    alts = e.get("alternative_doses") or []
    newborn_ok = bool(e.get("newborn_ok"))
    if reason == _PREG_ONLY_MSG:
        return {"error": reason, "id": e.get("id"), "seek_help": res.get("seek_help")}
    if reason:
        covering = []
        for a in alts:
            if a.get("covers_outside_main"):
                b = _alt_block(a, age, weight, newborn_ok, strength_mg, strength_per_ml)
                if b["applies"]:
                    covering.append(b)
        if covering:
            res["main_dose_withheld"] = reason
            res["sources_disagree_on_limit"] = SOURCES_DISAGREE_TEXT
            res["doses"] = covering
            return res
        # sibling pointer
        sibs = []
        for s in entries:
            if s is e or s.get("id") == e.get("id"):
                continue
            if (_n(s.get("name")) == _n(e.get("name"))
                    and _base_use(s.get("indication")).lower() == _base_use(e.get("indication")).lower()
                    and _n(s.get("route")) == _n(e.get("route"))
                    and (_entry_refusal(s, age, weight, pregnant) is None
                         or _alt_covers(s, age, weight, pregnant))):
                sibs.append({"id": s.get("id"), "indication": s.get("indication")})
        if sibs:
            out = {"error": (multi_reason or reason) + " Another vetted entry covers this age and weight; "
                                                       "call again with indication set to its id.",
                   "use_instead": sibs, "id": e.get("id")}
            if checked:
                out["checked_entries"] = checked
            return out
        if nearest is not None:
            n = _common(nearest)
            return {"error": multi_reason + " No vetted dose covers this person; get help.",
                    "id": nearest.get("id"), "checked_entries": checked, "seek_help": n["seek_help"],
                    "warnings": n["warnings"], "sources": n["sources"]}
        return {"error": reason + " No vetted dose covers this person; get help.",
                "id": e.get("id"), "seek_help": res["seek_help"],
                "warnings": res["warnings"], "sources": res["sources"]}

    res["dose"] = _compute(e, age, weight, strength_mg, strength_per_ml)
    res["arithmetic"] = res["dose"].get("arithmetic")
    if e.get("adult_dose_mg") is not None or e.get("adult_dose"):
        res["adult_dose_mg"] = e.get("adult_dose_mg")
        res["adult_dose"] = e.get("adult_dose")
    if e.get("fixed_dose"):
        res["fixed_dose"] = e.get("fixed_dose")
    res["duration"] = e.get("duration")
    res["other_doses"] = [_alt_block(a, age, weight, newborn_ok, strength_mg, strength_per_ml)
                          for a in alts]
    if res["other_doses"]:
        res["other_doses_note"] = ("Other sources give these doses. They are shown alongside the main "
                                   "dose; see disagreements for how they differ.")
    # round 21 merge (lead ruling 5; vetter A R4): an alternative with lead_if_any_word leads the reply when the
    # call names one of its words. The entry's own use text is removed first, so a copied use never triggers it.
    # With a negation or doubt word in the call, only a first warning points to it. Nothing is removed.
    rest = _strip_own_use(e, q)
    for a, b in zip(alts, res["other_doses"]):
        hit = sorted({str(w).lower() for w in a.get("lead_if_any_word") or []} & set(_words(rest)))
        if not hit or not b.get("applies"):
            continue
        # post-check 21 (P1): a lead word right after no/without/non ('no rifampin', 'no enzyme inducers') is a
        # negation too; before, it gave LEAD DOSE (3 mg) for a woman who is not on an enzyme inducer.
        # review of post-check 21: the whole clause before the lead word counts ('no drugs such as rifampin').
        if _negated(rest) or (set(hit) & _clause_negated_words(rest)):
            res["warnings"].insert(0, "CHECK: the call names %s but also a negation or doubt word. If that "
                                       "applies to this person, the dose is the other dose '%s' (in other_doses), "
                                       "not the main dose." % (", ".join(hit), b.get("label")))
        else:
            res["warnings"].insert(0, "LEAD DOSE: the call names %s, so the dose for this person is '%s' "
                                       "(lead_dose, also in other_doses), not the main dose. The main dose and "
                                       "every other dose are still shown." % (", ".join(hit), b.get("label")))
            res = dict([("lead_dose", b), ("lead_reason", "The call names %s." % ", ".join(hit))]
                       + list(res.items()))
        break
    return res


if __name__ == "__main__":
    import sys
    raw = sys.argv[1:]
    pregnant, unit = None, None
    if "--pregnant" in raw:
        pregnant = True
        raw = [a for a in raw if a != "--pregnant"]
    if "--unit" in raw:
        i = raw.index("--unit")
        unit = raw[i + 1] if i + 1 < len(raw) else ""
        raw = raw[:i] + raw[i + 2:]
    if len(raw) < 3:
        print("usage: calc_safety.py MEDICINE AGE_YEARS WEIGHT --unit kg|lb|g [INDICATION] [ROUTE] [--pregnant]")
        sys.exit(2)
    print(json.dumps(drug_dose(raw[0], raw[1], raw[2],
                               raw[3] if len(raw) > 3 else None,
                               raw[4] if len(raw) > 4 else None,
                               pregnant=pregnant, weight_unit=unit), indent=1))
