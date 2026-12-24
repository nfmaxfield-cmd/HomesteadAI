"""Round 12 merge (2026-12-24): live patches only (12 entries, nothing removed, no new entries).

Reads round12_live_patch.json (writer), applies every FIX item from MED_VET_12_A.md and MED_VET_12_B.md
plus the lead rulings, writes round12_final_patch.json, validates it (round12_build.check: schema, no id
clash, every live list item kept as a prefix, no live scalar changed), then applies it to
tools/data/drug_doses.json. Backup: tools/data/drug_doses.before_12merge.json.

Only wording and numbers the vetters quote from pages they opened are added. Lead-written lines are
labelled "Lead ruling round 12". Append-only: no live list item or field is rewritten (the live MSF
'13.2' quote label is corrected by an appended field note, not in place).

  python3 round12_merge.py             # build final patch, validate, merge into the live table
  python3 round12_merge.py --no-merge  # build + validate only
"""
import json, os, sys, copy, hashlib

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import round12_build as rb  # noqa: E402  (module import builds rb.PATCH in memory only; writes nothing)

LIVEP = os.path.join(HERE, "..", "drug_doses.json")
BACKUP = os.path.join(HERE, "..", "drug_doses.before_12merge.json")
STAGED = os.path.join(HERE, "round12_live_patch.json")
FINAL = os.path.join(HERE, "round12_final_patch.json")
D = "2026-12-24"

WHO_IDS = ["hrze_fdc_tb_intensive_35to39kg", "hrze_fdc_tb_intensive_40to54kg", "hrze_fdc_tb_intensive_55kg",
           "hr_fdc_tb_continuation_35to54kg", "hr_fdc_tb_continuation_55kg"]
HRZE_WHO = WHO_IDS[:3]
HR_WHO = WHO_IDS[3:]
MSF22 = ["hrze_fdc_tb_intensive_25to29kg", "hr_fdc_tb_continuation_25to29kg", "hrz_fdc_tb_child_16to24_9kg"]
MSF_LIVE7 = ["hrze_fdc_tb_intensive_30to34kg", "hrze_fdc_tb_intensive_35to39kg", "hrze_fdc_tb_intensive_40to54kg",
             "hrze_fdc_tb_intensive_55kg", "hr_fdc_tb_continuation_30to34kg", "hr_fdc_tb_continuation_35to54kg",
             "hr_fdc_tb_continuation_55kg"]
UNGATED = ["hrze_fdc_tb_intensive_30to34kg", "hr_fdc_tb_continuation_30to34kg",
           "hrze_fdc_tb_intensive_25to29kg", "hr_fdc_tb_continuation_25to29kg"]
WHO_URL = rb.U["whotb"]
MSF_URL = rb.U["msfpdf"]


def rep(s, old, new):
    assert s.count(old) == 1, "expected exactly one %r in %r" % (old[:60], s[:120])
    return s.replace(old, new)


# ------------------------------------------------------------------ vetter texts (quoted from the reports)
A_W1 = (" 'Table 5.7 gives the recommended dosages by weight band using adult FDCs.' 'For children and adolescents "
        "weighing 25 kg or over, adult guidance and dose recommendations should be followed.' The 4-month regimen "
        "applies 'under 16 years'; the 6-month part prints no age cap (vetter A round 12, offset 260000).")
A_W3 = " Table 5.7 HRZE/HR counts re-read by vetter A round 12 (offset 260000): identical."
A_W4 = (" inference: the HR 75/150 column is printed under the 'Intensive phase' header, but HR alone is given only in "
        "the continuation phase of the regimens (MSF/PIH Table 9.1, live source: 2(HRZE)/4(HR), 2(HRZE)/2(HR)), so the "
        "HR count is read as the continuation dose (vetter A round 12).")
A_W2_WARN = ("GAP: WHO says adults follow adult dose recommendations (5.2.7.4); the WHO adult weight-band table (Module 4 "
             "Annex 4, Table A4.1, tbksp node/3053) is an image and was not read (vetter A round 12; vetter B round 12 "
             "agrees). Age gate: this WHO alternative is gated at max_age_years 19.99 (WHO M5 definitions 'Adolescent: "
             "aged 10–19 years (inclusive)'; 'Adult: aged 20 years or over', vetter B round 12), so at age 20 and over it "
             "is shown with applies False (lead ruling round 12; replaces vetter A's 'owner policy on an age gate is pending').")
B_WHEN = (" WHO handbook definitions: adolescent 'aged 10–19 years (inclusive)', adult 'aged 20 years or over' "
          "(gate 19.99, vetter B round 12).")
B_FN1 = ("Vetter B round 12 2026-12-24: re-read Table 5.7 at offset 258000, same five rows (B4). Gated at max_age 19.99 "
         "from WHO M5 p.xiii definitions: 'Adolescent: aged 10–19 years (inclusive)'; 'Adult: aged 20 years or over'. "
         "Text before Table 5.7: 'For children and adolescents weighing 25 kg or over, adult guidance and dose "
         "recommendations should be followed.' WHO adult DS-TB weight bands (Module 4 handbook Annex 4 Table A4.1, "
         "tbksp node/3053) are image-only - not read (GAP).")
B_WARN89 = ("Who the main dose is for: WHO Table 5.7 is for children and adolescents (WHO M5 definitions: adolescent 10–19 "
            "years inclusive; adult 20 or over). For an adult of 25 to under 30 kg, the MSF/PIH Appendix 13 row (no age "
            "limit printed) is the only row read that is not limited to children/adolescents; WHO's adult table was not "
            "readable (image) - GAP. (vetter B round 12)")
OLD_MSF = ("Fetch tool (second read) said this HR table is 'Appendix 13.2' covering 'the 2HPZ-Mfx/2HP-Mfx regimen' - this "
           "contradicts vetter A round 7's online-page read (HR table under '13.1 Conventional regimens' - 'Continuation "
           "phase'); its 30-54 kg rows equal the live continuation entries; vetters re-check the heading.")
NEW_MSF = ("HR table is under 13.1 Conventional regimens – Continuation phase (vetter A round 12: English online page, two "
           "reads, and French online page). The PDF extraction put it under 13.2, an off-by-one heading artefact (it also "
           "put the EHZR table under 'Continuation phase'). Heading resolved (vetter B round 12): online page node/1205 "
           "puts the HR table under '13.1 Conventional regimens' - 'Continuation phase'. The 13.2 '2HPZ-Mfx/2HP-Mfx' table "
           "has columns HP 300/300, P 300, Z 400, Mfx 400. In the PDF text the 13.2 heading precedes the HR table "
           "(inference: extraction order). Vetter B PDF read at offset 394000: '23-29 − − − 1 tab 2 tab', '1 tab' in cell "
           "4 = H 100 mg.")
OLD_S1 = "Status: WHO and MSF/PIH agree on 2 adult HRZE tablets but MSF/PIH adds isoniazid 100 mg, so the regimen differs - left Provisional (writer); vetters decide."
NEW_S1 = ("Status Provisional (vetter A round 12): WHO and MSF/PIH share the 2-tablet count, but MSF/PIH adds isoniazid "
          "100 mg, so the regimens differ and are not two agreeing sources.")
A_R1_FN = ("Vetter A round 12 2026-12-24: corrected section label 13.2 → 13.1 Continuation phase. English and French online "
           "pages: HR table under 13.1 Continuation phase; 13.2 (2HPZ-Mfx/2HP-Mfx) holds HP/P/Z/Mfx at 40–49, 50–64, ≥65 kg "
           "only. The PDF text extraction places tables under the following heading. Tablet counts unchanged.")
B_M3_FN = ("Vetter B round 12: the live MSF PDF quote's label '13.2 continuation phase' is wrong - the HR 75/150 table is "
           "under 13.1 'Continuation phase' (online page node/1205); 13.2 is the 2HPZ-Mfx/2HP-Mfx table (HP/P/Z/Mfx "
           "columns). Tablet counts unaffected.")
LR_MSF = ("Lead ruling round 12 (MSF heading): both vetters agree the MSF/PIH HR 75/150 table is Appendix 13.1 Conventional "
          "regimens – Continuation phase, not 13.2. The live MSF/PIH PDF source quote on this entry ('13.2 continuation "
          "phase, adult HR 75/150') is NOT rewritten (append-only); read it as '13.1 continuation phase'. Tablet counts unchanged.")
OLD_L1 = ("Use note: the US label's kidney table is set by regimen (750 mg every 24 hours), not by infection; the label does "
          "not list tularemia (CDC: off-label use). These kidney alternatives apply the label's 750 mg row to CDC's 750 mg "
          "every 24 hours tularemia regimen - same pattern as round 10's SmPC rows on levofloxacin_epididymitis_adult. "
          "Vetters confirm this is allowed (owner rule: no doses by inference).")
NEW_L1 = ("inference (vetter A round 12): the US label's kidney table is keyed to the normal-function regimen (750 mg every "
          "24 hours), not to an infection, and adjusts 'to avoid the accumulation of levofloxacin'; its only "
          "infection-specific exception is uncomplicated UTI in the 250 mg row. CDC's tularemia regimen is 750 mg every 24 "
          "hours, so the label's printed 750 mg rows are used unchanged. Tularemia is not a labelled indication (off-label). "
          "No number is calculated. Settled: both round-12 vetters allow these rows (lead ruling round 12).")
A_L2 = " (by mouth; from the tablet label. The IV/injection label kidney table was not opened: GAP for the IV route)."
A_L2_WARN = ("GAP (vetter A round 12): the three kidney alternatives are by mouth, from the tablet label. The IV/injection "
             "label kidney table was not opened, so there is no sourced kidney adjustment for the IV route.")
B_TUL_WARN = ("Vetter B round 12 ruling: allowed - the US label's kidney table is keyed to the regimen '750 mg every 24 hours' "
              "(same drug and route as CDC's tularemia dose); every number was read on the label; only the use for "
              "tularemia (not a labelled indication) is an inference, labelled here. Third label copy (Redpharm/Macleods, "
              "DailyMed 2025) gives the same rows.")
B9 = {"source": "Levofloxacin tablets, US prescribing information (DailyMed; Redpharm Drug, adverse-event contact Macleods Pharma USA; effective 2025-04-09, version 4), 2.3 Table 3 and 8.6",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=0a0fd993-7bea-42d8-e063-6394a90a4e0e",
      "quote": "'No adjustment is necessary for patients with a creatinine clearance greater than or equal to 50mL/minute'. Table 3 (flattened text, fetch-tool mapping): 750 mg/24 h - 20-49 750 mg every 48 hours; 10-19 750 mg initial dose, then 500 mg every 48 hours; hemodialysis/CAPD 750 mg initial dose, then 500 mg every 48 hours. 500 mg/24 h - 20-49 500 mg initial, then 250 mg every 24 hours; 10-19 and HD/CAPD 500 mg initial, then 250 mg every 48 hours. No row for CrCl under 10 off dialysis. 8.6 'supplemental doses of levofloxacin are not required following hemodialysis or CAPD'. Tularemia not mentioned. Same reference-label text as the other DailyMed copies = same source. [fetch-tool excerpt]",
      "tier": 1, "date": D}
B8 = {"source": "Levofloxacin 5 mg/ml solution for infusion, SmPC (Mercury Pharmaceuticals Ltd / ADVANZ Pharma; revision 18/09/2024), via emc medicines.org.uk, 4.2 renal table; fetch tool served a stored copy dated 2026-10-15",
      "url": "https://www.medicines.org.uk/emc/product/11107/smpc",
      "quote": "CrCl <=50 ml/min: 500 mg/24 h regimen - 50-20 'First dose 500 mg, then 250 mg/24 h'; 19-10 'then 125 mg/24 h'; <10 (including haemodialysis and CAPD) 'then 125 mg/24 h'. 250 mg/24 h and 500 mg/12 h columns as on the Ipca SmPC. 'First dose' printed once, on the 50-20 row. 'No additional doses are required after haemodialysis or continuous ambulatory peritoneal dialysis (CAPD).' No 750 mg in 4.2. Infusion product; same renal table. [fetch-tool excerpt]",
      "tier": 2, "date": D}
B_EPI_WARN = ("Kidney alternatives now number five (three UK SmPC, two US label); the earlier line 'see the three kidney "
              "alternatives' predates the US rows. (vetter B round 12)")
B_EPI_FN = ("Vetter B round 12: SmPC rows confirmed by a second UK SmPC from a different company (Mercury/ADVANZ infusion, "
            "emc 11107): same numbers, same once-only 'First dose' layout - the spanning-cell question stays open. Status "
            "stays Provisional (main dose CDC only).")
B_PH = {"MSF/PIH Appendix 13 (23-29 kg row): 2 EHZR tablets + 1 isoniazid 100 mg tablet":
        "Intensive phase - MSF/PIH Appendix 13 (23-29 kg row): 2 EHZR tablets + 1 isoniazid 100 mg tablet",
        "MSF/PIH Appendix 13 (22-29 kg row): 3 adult HR 75/150 tablets":
        "Continuation phase - MSF/PIH Appendix 13 (22-29 kg row): 3 adult HR 75/150 tablets"}

LR_AGE = ("Lead ruling round 12 (age gate): every WHO Table 5.7 alternative added in round 12 carries max_age_years 19.99, "
          "from vetter B's read of the WHO Module 5 operational handbook (June 2022, tbksp.who.int PDF, p.xiii): "
          "'Adolescent: aged 10–19 years (inclusive)'; 'Adult: aged 20 years or over'. Vetter A's 5.2.7.4 line and the "
          "'Child/adolescent table only —' label prefix are also applied. The live WHO alternatives on the 30-34 kg "
          "entries and the live WHO main doses on the 25-29 kg entries are not gated this round (pending).")
LR_PENDING_W = ("GAP (lead ruling round 12): the age gate on the WHO Table 5.7 %s on this entry is pending - it carries no "
                "max age yet, so the calculator treats it as applying to adults too. The round-12 WHO alternatives on the "
                "35 kg+ entries are gated at max_age_years 19.99 (WHO M5 definitions: 'Adolescent: aged 10–19 years "
                "(inclusive)'; 'Adult: aged 20 years or over', vetter B round 12). WHO 5.2.7.4: 'For children and "
                "adolescents weighing 25 kg or over, adult guidance and dose recommendations should be followed.'")
LR_PENDING_FN = ("Lead ruling round 12: age gate on this entry's WHO Table 5.7 %s deliberately NOT applied this round "
                 "(gate pending; see the GAP warning).")
LR_TUL = ("Lead ruling round 12 (tularemia kidney rows): allowed by both vetters (A ruling 3, B R2). The writer's 'Vetters "
          "confirm this is allowed' warning is replaced by vetter A's inference line; vetter A's GAP that the IV kidney "
          "table was not opened is added.")
LR_PROV = "Lead ruling round 12: status stays Provisional (both vetters)."


def build(staged):
    p = copy.deepcopy(staged)
    P = {x["id"]: x for x in p["patches"]}
    assert len(P) == 12 == len(p["patches"])
    for i in WHO_IDS:  # A W1-W4, B change 1
        a = P[i]["append"]
        s = [x for x in a["sources"] if x["url"] == WHO_URL]; assert len(s) == 1
        s[0]["quote"] += A_W1 + (A_W3 if i in HRZE_WHO else "")
        assert len(a["disagreements"]) == 1
        a["disagreements"][0] += A_W1
        alts = [x for x in a["alternative_doses"] if x["source_url"] == WHO_URL]; assert len(alts) == 1
        alt = alts[0]
        assert alt["label"].startswith("WHO 2022 Table 5.7") and alt["max_age_years"] is None
        alt["label"] = "Child/adolescent table only — " + alt["label"]
        alt["max_age_years"] = 19.99
        alt["when"] += B_WHEN
        if i in HR_WHO:
            alt["quote"] += A_W4
        a.setdefault("warnings", []).append(A_W2_WARN)
        a["field_notes"] += [B_FN1, LR_AGE]
    for i in MSF22:  # A M1 + B change 4 (13.1 Continuation phase in the new quotes)
        a = P[i]["append"]
        s = [x for x in a["sources"] if x["url"] == MSF_URL]; assert len(s) == 1
        s[0]["quote"] = rep(s[0]["quote"], OLD_MSF, NEW_MSF)
    fn = P["hrze_fdc_tb_intensive_25to29kg"]["append"]["field_notes"]  # A S1
    assert fn.count(OLD_S1) == 1
    fn[fn.index(OLD_S1)] = NEW_S1
    for i in ("hrze_fdc_tb_intensive_25to29kg", "hr_fdc_tb_continuation_25to29kg"):  # B change 2
        P[i]["append"]["warnings"].append(B_WARN89)
    for alt in P["hrz_fdc_tb_child_16to24_9kg"]["append"]["alternative_doses"]:  # B change 3
        assert alt["label"] in B_PH
        alt["label"] = B_PH[alt["label"]]
    for i in MSF_LIVE7:  # A R1 + B M3, lead: append-only, live quote not rewritten
        P[i]["append"]["field_notes"] += [A_R1_FN, B_M3_FN, LR_MSF]
    for i in UNGATED:  # lead: gate pending on live WHO alternatives / main doses
        what = "alternative" if "30to34" in i else "main dose"
        P[i]["append"].setdefault("warnings", []).append(LR_PENDING_W % what)
        P[i]["append"]["field_notes"].append(LR_PENDING_FN % what)
    a = P["levofloxacin_tularemia_adult"]["append"]  # A L1, L2; B change 5
    hits = [n for n, w in enumerate(a["warnings"]) if OLD_L1 in w]; assert len(hits) == 1
    a["warnings"][hits[0]] = rep(a["warnings"][hits[0]], OLD_L1, NEW_L1)
    kid = [x for x in a["alternative_doses"] if x["label"].startswith("Kidney function reduced")]; assert len(kid) == 3
    for x in kid:
        assert x["fixed_dose"].endswith(").")
        x["fixed_dose"] = x["fixed_dose"][:-1] + A_L2
    a["warnings"] += [A_L2_WARN, B_TUL_WARN]
    a["sources"].append(copy.deepcopy(B9))
    a["field_notes"].append(LR_TUL)
    a = P["levofloxacin_epididymitis_adult"]["append"]  # B change 6
    a["sources"] += [copy.deepcopy(B9), copy.deepcopy(B8)]
    a["warnings"].append(B_EPI_WARN)
    a["field_notes"].append(B_EPI_FN)
    for x in p["patches"]:
        assert "set" not in x, x["id"]
        x["append"]["field_notes"].append(LR_PROV)
    p["title"] = ("Round 12 FINAL patch to live tools/data/drug_doses.json (lead merger 2026-12-24): writer patch + all FIX "
                  "items of MED_VET_12_A.md and MED_VET_12_B.md + lead rulings round 12. Append-only.")
    return p


if __name__ == "__main__":
    staged = json.load(open(STAGED, encoding="utf-8"))
    final = build(staged)
    json.dump(final, open(FINAL, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print("wrote", FINAL)
    live = json.load(open(LIVEP, encoding="utf-8"))
    assert open(LIVEP, "rb").read() == open(BACKUP, "rb").read(), "live table differs from backup: merge already run?"
    for x in final["patches"]:
        e = next(e for e in live["entries"] if e["id"] == x["id"])
        assert e["status"] == "Provisional", x["id"]
    errs, tmp = rb.check(live, final)
    all_ids = [e["id"] for e in tmp["entries"]]
    errs += ["id clash %s" % i for i in set(all_ids) if all_ids.count(i) > 1]
    print("validate (schema, ids, live items kept, no live field changed): %s" % ("no errors" if not errs else errs))
    if errs:
        sys.exit(1)
    if "--no-merge" in sys.argv:
        sys.exit(0)
    tmp["merge_log"].append({"date": D, "by": "lead", "change":
        "merged round 12 live patches (12 entries, append-only, nothing removed, no new entries) via staging/round12_merge.py -> "
        "round12_final_patch.json, after med vet A (3 PASS/9 FIX) and B (2 PASS/10 FIX); all FIX items applied. WHO Table 5.7 "
        "35 kg+ rows added as unranked alternatives on hrze 35to39/40to54/55kg and hr 35to54/55kg; MSF/PIH Appendix 13 22/23-29 kg "
        "rows on hrze/hr 25to29kg and hrz_fdc_tb_child_16to24_9kg; US label kidney rows on levofloxacin epididymitis/tularemia. "
        "Lead rulings round 12: new WHO alternatives gated max_age_years 19.99 (WHO M5 definitions, vetter B) with 'Child/adolescent "
        "table only —' labels; live 30to34 WHO alternatives and 25to29 WHO main doses gate pending (GAP); MSF '13.2' label on 7 "
        "live entries corrected by appended field note (13.1 Continuation phase), quote not rewritten; tularemia kidney rows allowed "
        "(inference line, IV GAP). All 12 stay Provisional. %d -> %d entries." % (len(live["entries"]), len(tmp["entries"]))})
    open(LIVEP, "w", encoding="utf-8").write(json.dumps(tmp, indent=2, ensure_ascii=False) + "\n")
    print("merged:", len(live["entries"]), "->", len(tmp["entries"]), "sha256", hashlib.sha256(open(LIVEP, "rb").read()).hexdigest())
