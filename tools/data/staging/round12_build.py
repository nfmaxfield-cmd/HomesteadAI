"""Round 12 medicine DRAFTER build script (2026-12-24). STAGING ONLY - NOT merged, NOT vetted.

Round 12 patches EXISTING live entries only (no new entries). It writes
tools/data/staging/round12_live_patch.json (round 10 patch format: per entry id, 'append' adds list items,
'set' replaces a field), then applies the patch to a TEMPORARY deep copy of the live table and validates it
(homestead_tools/test_structure.validate) and runs calculator smoke checks on that temporary copy.
It NEVER writes tools/data/drug_doses.json (checked: the live file's hash is compared before and after).

  python3 round12_build.py                  # write round12_live_patch.json, then validate + smoke checks
  python3 round12_build.py --validate-only  # validate the existing round12_live_patch.json only (writes nothing)

Two independent vetters must check round 12 before any merge (CLAUDE.md, Vetting). Merge = a later
round12_merge.py written by the lead after both vets (same apply_patch() semantics as round10_merge.py).
"""
import json, os, sys, copy, tempfile, subprocess, hashlib

D = "2026-12-24"
EX = " [fetch-tool excerpt; the fetch tool returns a model summary, not raw page text]"
PA = " [fetch-tool PARAPHRASE of the page, not verbatim; vetters re-open]"
W12 = " (writer round 12, 2026-12-24)"
HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.abspath(os.path.join(HERE, "..", ".."))
LIVE_PATH = os.path.join(HERE, "..", "drug_doses.json")
OUT_PATH = os.path.join(HERE, "round12_live_patch.json")


def src(name, url, quote, tier=1, stored=None):
    return {"source": name + ("; fetch tool served a stored copy dated %s" % stored if stored else ""),
            "url": url, "quote": quote, "tier": tier, "date": D}


def ALT(label, when, url, quote, **kw):
    a = dict(label=label, when=when, dose_mg_per_kg=None, frequency=None, max_single_dose_mg=None, max_daily_mg=None,
             max_daily_mg_per_kg=None, duration=None, fixed_dose=None, source_url=url, quote=quote, min_age_years=None,
             max_age_years=None, min_weight_kg=None, max_weight_kg=None, covers_outside_main=False)
    a.update(kw)
    return a


U = {
 "whotb": "https://tbksp.who.int/sites/default/files/inline-files/WHO%20OperationalHandbook_M5_Mx%20of%20TB%20in%20children%20%26%20adolescents_Jun22.pdf",
 # search returned the PDF as https://medicalguidelines.msf.org:443/...; the fetch tool served it from the URL below
 # (same host, default port) - recorded in the form the live table already uses so one document is one URL.
 "msfpdf": "https://medicalguidelines.msf.org/sites/default/files/pdf/guideline-1063-en.pdf",
 "msffr": "https://medicalguidelines.msf.org/fr/viewport/TUB/francais/annexe-8-posologies-journalieres-des-anti-tb-avec-les-adf-20323784.html",
 "dm19": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=05d179f5-b200-8597-e063-6394a90a10cc",
 "dm14": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=ecc5ff4e-9ce4-4778-9b92-c84f6b82b5b4",
 "fda18": "https://www.accessdata.fda.gov/drugsatfda_docs/label/2018/020634s070lbl.pdf",
}

WHO_ROWS = ("Table 5.7 'Recommended dosage by weight for children and adolescents weighing over 25 kg using adult fixed-dose combinations' "
            "(excluding the short intensive TB meningitis regimen), p.102. Headers as extracted: 'Weight band (kg)', 'Intensive phase', "
            "'HRZE 75/150/400/275 mg', 'HR 75/150 mg'. Rows (HRZE / HR tablets): 25-<30 (footnote a) 2 / 2; 30-<35 3 / 3; 35-<50 4 / 4; "
            "50-<65 4 / 4; >=65 5 / 5. Footnote a 'Dosages based on expert opinion.' Fetch tool: the extracted text 'does not clearly show the "
            "table structure'; 'Intensive phase' appears above both drug columns and no 'continuation phase' label was extracted for the HR "
            "column; numbers were assigned to columns and bands by their order in each row ('consistent across all five rows'). "
            "Same rows as vetter A round 10's read at offset 265000.")
S = {
 "whotb": src("WHO consolidated guidelines on tuberculosis, Module 5: management of tuberculosis in children and adolescents - Operational handbook (June 2022), via tbksp.who.int; Table 5.7 p.102 (section 5.2.7.4), read at character offset 262000 of 730646",
              U["whotb"], WHO_ROWS + " HTML page for 5.2.7.4 (tbksp.who.int/en/node/2147, opened 2026-12-24) embeds Table 5.7 only as an image; its text footnote says the dosages are 'based on expert opinion'." + EX,
              tier=1, stored="2026-11-02"),
 "msfpdf": src("MSF/Partners In Health, Tuberculosis: Practical guide (Feb 2025), Appendix 13 Daily dose of TB drugs using fixed-dose combinations ('Update: October 2022'), pp.246-247, read at character offset 395000 of 503428 (two reads)",
               U["msfpdf"],
               "Intensive-phase headers as extracted (order): 'Weight (kg)', 'Paediatric formulations' / 'Adult formulations', 'HZR 50/150/75 mg', 'E 100 mg', 'E 400 mg', 'H 100 mg', 'EHZR 275/75/400/150 mg'. "
               "Raw rows: '14-15 3 tab 3 tab - - -'; '16-17 4 tab 3 tab - - -'; '18-22 4 tab - 1 tab - -'; '23-29 - - - 1 tab 2 tab'; '30-34 - - - - 2 tab'; '35-39 - - - - 2½ tab' (cells mapped by order; 'The dashes fit that mapping'; mapping inferred). "
               "HR table headers 'Paediatric formulation HR 50/75 mg', 'Adult formulation HR 75/150 mg'. Raw rows: '4-7 1 tab -'; '8-11 2 tab -'; '12-14 3 tab -'; '15-21 - 2 tab'; '22-29 - 3 tab'; '30-34 - 2 tab'; '35-39 - 3 tab'; '40-54 - 3 tab'. "
               "15-21 and 22-29: count under the adult HR 75/150 column; 'The paediatric cell is a dash.' Fetch tool (second read) said this HR table is 'Appendix 13.2' covering 'the 2HPZ-Mfx/2HP-Mfx regimen' - this contradicts vetter A round 7's online-page read (HR table under '13.1 Conventional regimens' - 'Continuation phase'); its 30-54 kg rows equal the live continuation entries; vetters re-check the heading." + EX,
               tier=1),
 "msffr": src("MSF/PIH Tuberculose: Guide pratique, Annexe 13 'Posologies journalieres des antituberculeux avec les associations a doses fixes' ('Mise a jour : Octobre 2022'), French online viewport page",
              U["msffr"],
              "Intensive headers: Poids (kg) | HZR 50/150/75 mg | E 100 mg | E 400 mg | H 100 mg | EHZR 275/75/400/150 mg. Rows: 16-17: 4 cp | 3 cp | - | - | -; 18-22: 4 cp | - | 1 cp | - | -; 23-29: - | - | - | 1 cp | 2 cp; 30-34: - | - | - | - | 2 cp. "
              "Continuation headers: Poids (kg) | Formulation pediatrique HR 50/75 mg | (blank) | Formulation adulte HR 75/150 mg. Rows: 15-21: - | | 2 cp; 22-29: - | | 3 cp; 30-34: - | | 2 cp. "
              "Fetch tool: page came as Markdown converted from HTML; 'consistent cell counts' (6 intensive, 4 continuation); column mapping is a positional reading it 'consider[s] reliable, but it is still an inference'." + EX,
              tier=1),
 "dm19": src("Levofloxacin tablet, film coated - US prescribing information (DailyMed; packager NuCare Pharmaceuticals, source NDC 31722-722, adverse-event contact Hetero Labs Limited; 'Revised: 1/2019', DailyMed updated March 4, 2025), section 2.3 Table 3 and 8.6",
             U["dm19"],
             "'No adjustment is necessary for patients with a creatinine clearance greater than or equal to 50 mL/minute.' Table 3 (layout clear, no inference): 750 mg every 24 hours - CrCl 20 to 49 '750 mg every 48 hours'; 10 to 19 '750 mg initial dose, then 500 mg every 48 hours'; hemodialysis or CAPD '750 mg initial dose, then 500 mg every 48 hours'. "
             "500 mg every 24 hours - 20 to 49 '500 mg initial dose, then 250 mg every 24 hours'; 10 to 19 '500 mg initial dose, then 250 mg every 48 hours'; hemodialysis or CAPD '500 mg initial dose, then 250 mg every 48 hours'. "
             "250 mg every 24 hours - 20 to 49 'No dosage adjustment required'; 10 to 19 '250 mg every 48 hours. If treating uncomplicated UTI, then no dosage adjustment is required'; hemodialysis or CAPD 'No information on dosing adjustment is available'. "
             "8.6: 'supplemental doses of levofloxacin are not required following hemodialysis or CAPD'." + EX,
             tier=1, stored="2026-10-28"),
 "dm14": src("Levofloxacin tablet, film coated - US prescribing information (DailyMed; packager Blenheim Pharmacal, source NDCs 55111-280/-281, Dr. Reddy's Laboratories; 'Revised: 2/2014'), section 2.3 Table 3",
             U["dm14"],
             "No adjustment at CrCl 50 mL/min or higher; table covers CrCl below 50. 750 mg regimen: 20-49 750 mg every 48 hours; 10-19 750 mg initial dose, then 500 mg every 48 hours; hemodialysis or CAPD 750 mg initial, then 500 mg every 48 hours. 500 mg regimen: 20-49 500 mg initial, then 250 mg every 24 hours; 10-19 500 mg initial, then 250 mg every 48 hours; hemodialysis or CAPD 500 mg initial, then 250 mg every 48 hours. 250 mg regimen: 20-49 no adjustment; 10-19 250 mg every 48 hours (no adjustment for uncomplicated UTI); hemodialysis/CAPD no information. Tularemia not on the page." + PA,
             tier=1, stored="2026-10-30"),
 "fda18": src("LEVAQUIN (levofloxacin) tablets, US prescribing information ('Revised: 10/2018'), via accessdata.fda.gov, sections 2.3 and 8.6",
              U["fda18"],
              "2.3: 'Administer LEVAQUIN with caution in patients with renal impairment.' 'No adjustment is necessary for patients with a creatinine clearance greater than or equal to 50 mL/minute.' Table 3 columns came out scrambled - cell values NOT read (only: 250 mg regimen no change at 20-49; 10-19 every 48 hours except uncomplicated UTI; no hemodialysis/CAPD information). 8.6: 'supplemental doses of LEVAQUIN are not required following hemodialysis or CAPD'. Tularemia not in the indications." + EX,
              tier=1, stored="2026-12-23"),
}

# ----------------------------------------------------------------- item 1: WHO Table 5.7 rows at 35 kg and up
WQ = "Table 5.7 rows (HRZE / HR adult tablets): 35-<50 kg 4 / 4; 50-<65 kg 4 / 4; >=65 kg 5 / 5 [fetch-tool excerpt, columns assigned by order - see source]"
WHEN_W = "child or adolescent treated by the WHO child/adolescent table (WHO 5.2.7.4: under 16 on the 4-month 2HRZ(E)/2HR regimen, or over 25 kg on the 6-month 2HRZE/4HR regimen; not the short TB meningitis regimen)"


def walt(lo, hi, n, tab, rows):
    return ALT("WHO 2022 Table 5.7 (children and adolescents): %s tablets" % n, WHEN_W, U["whotb"], WQ,
               fixed_dose="%s: %s adult %s tablets once daily (WHO handbook 2022 Table 5.7, child and adolescent table, row%s %s)." % (
                   ("%d to under %d kg" % (lo, hi)) if hi else ("%d kg and over" % lo), n, tab, "s" if " and " in rows else "", rows),
               frequency="once daily", min_weight_kg=lo, max_weight_kg=hi)


def wdis(span, msf, who):
    return ("%s (include-all): MSF/PIH Appendix 13 (all ages; live main dose) prints %s; WHO operational handbook 2022 Table 5.7 "
            "(children and adolescents over 25 kg, adult FDCs, first-line drug-susceptible TB, not TBM) prints %s. Different band layouts "
            "and populations; both kept, neither ranked; the WHO count is an alternative dose for children and adolescents. WHO prints no "
            "upper age for its table; whether an adult may use it is not stated (GAP)." % (span, msf, who)) + W12


WNOTE = ("Writer round 12 2026-12-24: WHO 2022 Table 5.7 re-read (offset 262000, fetch-tool excerpt; same five rows as vetter A round 10 at 265000). "
         "Added the WHO 35 kg+ rows as a disagreement and unranked alternative (round 10 had left them out: 'not patched this round'). "
         "The HR column's phase label was not in the extracted text and the column/band mapping is by row order - vetters re-open. "
         "Status unchanged (Provisional: the main MSF/PIH dose is one publisher; WHO differs, so it is not a second agreeing source).")
ITEM1 = [
 {"id": "hrze_fdc_tb_intensive_35to39kg", "append": {
   "disagreements": [wdis("35 to under 40 kg", "2 1/2 EHZR tablets (35-39 kg)", "4 HRZE tablets (35-<50 kg)")],
   "alternative_doses": [walt(35, 40, 4, "HRZE 75/150/400/275", "35-<50 kg")],
   "sources": [S["whotb"]], "field_notes": [WNOTE]}},
 {"id": "hrze_fdc_tb_intensive_40to54kg", "append": {
   "disagreements": [wdis("40 to under 55 kg", "3 EHZR tablets (40-54 kg)", "4 HRZE tablets (35-<50 kg and 50-<65 kg both print 4)")],
   "alternative_doses": [walt(40, 55, 4, "HRZE 75/150/400/275", "35-<50 kg and 50-<65 kg")],
   "sources": [S["whotb"]], "field_notes": [WNOTE]}},
 {"id": "hrze_fdc_tb_intensive_55kg", "append": {
   "disagreements": [wdis("55 kg and over", "4 EHZR tablets (55-70 kg and over 70 kg)", "4 HRZE tablets at 50-<65 kg (agrees from 55 to under 65 kg) and 5 at >=65 kg (differs from 65 kg up)")],
   "alternative_doses": [walt(65, None, 5, "HRZE 75/150/400/275", ">=65 kg")],
   "warnings": ["55 to under 65 kg: WHO Table 5.7 (50-<65 kg row, 4 tablets) agrees with MSF/PIH (4 tablets). 65 kg and over: WHO 5 tablets (children and adolescents), MSF/PIH 4 - see the alternative." + W12],
   "sources": [S["whotb"]], "field_notes": [WNOTE]}},
 {"id": "hr_fdc_tb_continuation_35to54kg", "append": {
   "disagreements": [wdis("35 to under 55 kg", "3 HR 75/150 tablets (35-39 and 40-54 kg)", "4 HR 75/150 tablets (35-<50 kg and 50-<65 kg both print 4)")],
   "alternative_doses": [walt(35, 55, 4, "HR 75/150", "35-<50 kg and 50-<65 kg")],
   "sources": [S["whotb"]], "field_notes": [WNOTE]}},
 {"id": "hr_fdc_tb_continuation_55kg", "append": {
   "disagreements": [wdis("55 kg and over", "4 HR 75/150 tablets (55-70 kg and over 70 kg)", "4 HR tablets at 50-<65 kg (agrees from 55 to under 65 kg) and 5 at >=65 kg (differs from 65 kg up)")],
   "alternative_doses": [walt(65, None, 5, "HR 75/150", ">=65 kg")],
   "warnings": ["55 to under 65 kg: WHO Table 5.7 (50-<65 kg row, 4 tablets) agrees with MSF/PIH (4 tablets). 65 kg and over: WHO 5 tablets (children and adolescents), MSF/PIH 4 - see the alternative." + W12],
   "sources": [S["whotb"]], "field_notes": [WNOTE]}},
]
for eid in ("hrze_fdc_tb_intensive_30to34kg", "hr_fdc_tb_continuation_30to34kg"):
    ITEM1.append({"id": eid, "append": {"field_notes": [
        "Writer round 12 2026-12-24: the WHO Table 5.7 rows for 35-<50, 50-<65 and >=65 kg noted above as 'not patched this round' are now proposed as disagreements and alternatives on the 35 kg+ entries (round12_live_patch.json). The 30-<35 kg 3-vs-2 disagreement here is kept unchanged."]}})

# ----------------------------------------------------------------- item 2: MSF/PIH Appendix 13 rows at 22-29 kg
MQ_I = ("Appendix 13 intensive phase row '23-29 - - - 1 tab 2 tab' (PDF p.246; columns HZR 50/150/75 | E 100 | E 400 | H 100 | EHZR 275/75/400/150) "
        "= H 100 mg 1 tablet + EHZR 2 tablets; French online page row 23-29 '- | - | - | 1 cp | 2 cp' agrees [fetch-tool excerpts; column mapping by cell order]")
MQ_C = ("Appendix 13 HR table row '22-29 - 3 tab' (PDF p.246-247; columns paediatric HR 50/75 | adult HR 75/150) = 3 adult HR 75/150 tablets, 'The paediatric cell is a dash'; "
        "French online page row 22-29 '- | | 3 cp' (adult column) agrees [fetch-tool excerpts]")
WHEN_M = "any age, MSF/PIH Appendix 13 weight band (no age limit printed)"
MSF_I = lambda lo, hi: ALT("MSF/PIH Appendix 13 (23-29 kg row): 2 EHZR tablets + 1 isoniazid 100 mg tablet", WHEN_M, U["msfpdf"], MQ_I,
                           fixed_dose="%d to under %d kg: 2 adult EHZR 275/75/400/150 tablets + 1 isoniazid (H) 100 mg tablet once daily, intensive phase (MSF/PIH Appendix 13, 23-29 kg row)." % (lo, hi),
                           frequency="once daily", duration="Intensive phase: first 2 months (MSF/PIH Table 9.1).", min_weight_kg=lo, max_weight_kg=hi)
MSF_C = lambda lo, hi: ALT("MSF/PIH Appendix 13 (22-29 kg row): 3 adult HR 75/150 tablets", WHEN_M, U["msfpdf"], MQ_C,
                           fixed_dose="%d to under %d kg: 3 adult HR 75/150 tablets once daily, continuation phase (MSF/PIH Appendix 13, 22-29 kg row)." % (lo, hi),
                           frequency="once daily", min_weight_kg=lo, max_weight_kg=hi)
MNOTE = ("Writer round 12 2026-12-24: MSF/PIH Appendix 13 22/23-29 kg rows re-read three times: PDF p.246-247 (two reads, raw rows with dashes), French online page "
         "(Markdown cells) and the Arabic-UI online page (node/1205). PDF and French page agree: intensive 23-29 = H 100 mg 1 + EHZR 2; continuation 22-29 = adult HR 75/150 3 "
         "(paediatric cell a dash). The node/1205 read had no cell structure: intensive '1 tab' '2 tab' unassigned; continuation '3 tab' guessed under the PAEDIATRIC column "
         "('the page doesn't confirm this') - the two reads that show the dash put it under the adult column. Band edges '23-29' = 23 to under 30 kg and '22-29' = 22 to under 30 kg "
         "are writer choices, as for the live 30 kg+ bands. MSF/PIH is one publisher (PDF and online pages = one source).")
ITEM2 = [
 {"id": "hrze_fdc_tb_intensive_25to29kg", "append": {
   "disagreements": ["25 to under 30 kg (include-all): WHO 2022 Table 5.7 (live main dose; children and adolescents) prints 2 adult HRZE 75/150/400/275 tablets ('Dosages based on expert opinion'); "
                     "MSF/PIH Appendix 13 (Oct 2022; any age) prints, in its 23-29 kg row, 2 adult EHZR 275/75/400/150 tablets PLUS 1 isoniazid 100 mg tablet. Same 4-drug tablet and count; MSF/PIH adds isoniazid 100 mg. "
                     "Both kept, neither ranked; MSF/PIH is an alternative dose." + W12],
   "alternative_doses": [MSF_I(25, 30)],
   "warnings": ["The earlier line 'MSF/PIH Appendix 13 ... tablet counts in those rows could not be read reliably ... GAP, re-read next round' is superseded: re-read in round 12 (see the MSF/PIH alternative and disagreement); kept for history." + W12,
                "MSF/PIH 23-29 kg row starts at 23 kg: 23 to under 25 kg is covered on hrz_fdc_tb_child_16to24_9kg as an MSF/PIH alternative (WHO uses child dispersible tablets below 25 kg)." + W12],
   "sources": [S["msfpdf"], S["msffr"]], "field_notes": [MNOTE, "Status: WHO and MSF/PIH agree on 2 adult HRZE tablets but MSF/PIH adds isoniazid 100 mg, so the regimen differs - left Provisional (writer); vetters decide."]}},
 {"id": "hr_fdc_tb_continuation_25to29kg", "append": {
   "disagreements": ["25 to under 30 kg (include-all): WHO 2022 Table 5.7 (live main dose; children and adolescents) prints 2 adult HR 75/150 tablets ('Dosages based on expert opinion'); "
                     "MSF/PIH Appendix 13 (Oct 2022; any age), 22-29 kg row, prints 3 adult HR 75/150 tablets. Same tablet, same use, different count; both kept, neither ranked "
                     "(no rule makes either the stricter one: it is a tablet count, not a limit)." + W12],
   "alternative_doses": [MSF_C(25, 30)],
   "warnings": ["The earlier line 'MSF/PIH Appendix 13 ... tablet counts in those rows could not be read reliably ... GAP, re-read next round' is superseded: re-read in round 12 (see the MSF/PIH alternative and disagreement); kept for history." + W12,
                "MSF/PIH next band up (30-34 kg) prints 2 adult HR tablets - fewer than its own 22-29 kg row (3). Printed so; not a reading error as far as the two agreeing reads show. MSF/PIH 22-29 kg row starts at 22 kg: 22 to under 25 kg is covered on hrz_fdc_tb_child_16to24_9kg as an MSF/PIH alternative." + W12],
   "sources": [S["msfpdf"], S["msffr"]], "field_notes": [MNOTE]}},
 {"id": "hrz_fdc_tb_child_16to24_9kg", "append": {
   "disagreements": ["22/23 to under 25 kg (include-all): WHO Table 5.5 (live main dose) uses 4 child dispersible HRZ 50/75/150 (+ E 100) tablets in both phases up to under 25 kg; "
                     "MSF/PIH Appendix 13 (Oct 2022) switches to adult tablets earlier: intensive 23-29 kg row = 2 adult EHZR 275/75/400/150 + 1 isoniazid 100 mg; continuation 22-29 kg row = 3 adult HR 75/150. "
                     "Different band layouts and tablets; both kept, neither ranked; MSF/PIH rows are alternatives." + W12],
   "alternative_doses": [MSF_I(23, 25), MSF_C(22, 25)],
   "sources": [S["msfpdf"], S["msffr"]],
   "field_notes": [MNOTE, "Read but NOT patched this round (outside the 22-29 kg task): MSF/PIH Appendix 13 rows inside this entry's 16-24.9 kg span - intensive '16-17 4 tab 3 tab - - -' (HZR 4 + E 100 3), '18-22 4 tab - 1 tab - -' (HZR 4 + E 400 1); HR table '15-21 - 2 tab' (2 adult HR 75/150). They differ from WHO Table 5.5's single 16-<25 kg row; next round should add them as include-all alternatives (writer round 12)."]}},
]

# ----------------------------------------------------------------- item 3: levofloxacin kidney dose, second source
LQ5 = ("US label Table 3, 500 mg every 24 hours regimen: CrCl 20 to 49 '500 mg initial dose, then 250 mg every 24 hours'; 10 to 19 '500 mg initial dose, then 250 mg every 48 hours'; "
       "hemodialysis or CAPD '500 mg initial dose, then 250 mg every 48 hours' (DailyMed rev 1/2019, layout clear; DailyMed rev 2/2014 agrees) [fetch-tool excerpt]")
LQ7 = ("US label Table 3, 750 mg every 24 hours regimen: CrCl 20 to 49 '750 mg every 48 hours'; 10 to 19 '750 mg initial dose, then 500 mg every 48 hours'; "
       "hemodialysis or CAPD '750 mg initial dose, then 500 mg every 48 hours' (DailyMed rev 1/2019, layout clear; DailyMed rev 2/2014 agrees) [fetch-tool excerpt]")
L5 = lambda lab, when, fd: ALT(lab, when, U["dm19"], LQ5, fixed_dose=fd, frequency="every 48 hours", min_age_years=18, duration="10 days (CDC)")
L7 = lambda lab, when, fd, fr: ALT(lab, when, U["dm19"], LQ7, fixed_dose=fd, frequency=fr, min_age_years=18, duration="10 days (CDC)")
ITEM3 = [
 {"id": "levofloxacin_epididymitis_adult", "append": {
   "alternative_doses": [
     L5("Kidney function reduced: creatinine clearance 10-19 ml/min (US label)", "adult with creatinine clearance 10 to 19 ml/min (needs a blood test)",
        "Creatinine clearance 10-19 ml/min: 500 mg first dose, then 250 mg every 48 hours (US levofloxacin label, 500 mg every 24 hours regimen)."),
     L5("Kidney function reduced: haemodialysis or CAPD (US label)", "adult on haemodialysis or CAPD (peritoneal dialysis)",
        "Haemodialysis or CAPD: 500 mg first dose, then 250 mg every 48 hours; no extra doses after dialysis (US levofloxacin label, 500 mg every 24 hours regimen)."),
   ],
   "disagreements": [
     "Kidney dose, creatinine clearance 50-20 / 20-49 ml/min: UK SmPC (500 mg/24 h regimen, 50-20 ml/min) 'First dose: 500 mg, then 250 mg / 24 h'; US label (20 to 49 ml/min) '500 mg initial dose, then 250 mg every 24 hours'. AGREE on the dose. Band edge differs: SmPC 50-20 includes 50 ml/min; US label 'No adjustment is necessary' at 'greater than or equal to 50 mL/minute'. At exactly 50 ml/min: SmPC reduce, US no change (include-all)." + W12,
     "Kidney dose, creatinine clearance 19-10 / 10-19 ml/min: UK SmPC 'then 125 mg / 24 h' (first dose as printed only in the 50-20 row - see field notes); US label '500 mg initial dose, then 250 mg every 48 hours'. Same use, same band, different schedule; both kept, neither ranked (the mg amounts differ per dose; neither is a limit)." + W12,
     "Kidney dose, under 10 ml/min and dialysis: UK SmPC '<10 ml/min (including haemodialysis and CAPD)' 'then 125 mg / 24 h'; US label prints a 'hemodialysis or CAPD' row only ('500 mg initial dose, then 250 mg every 48 hours') and NO row for creatinine clearance under 10 ml/min without dialysis (GAP in the US label). Both kept, neither ranked. Both say no extra dose after dialysis (SmPC: no additional doses; US 8.6: 'supplemental doses ... are not required following hemodialysis or CAPD')." + W12],
   "warnings": ["Second source for the kidney table (round 12): US levofloxacin prescribing information (DailyMed labels rev 1/2019 and 2/2014; FDA LEVAQUIN 10/2018 read only for the 50 ml/min and dialysis sentences). The US 500 mg table prints the 500 mg first dose in EVERY reduced row - this does not settle how the UK SmPC table is laid out (round 9/10 question), but no source opened prints a reduced row without a 500 mg first dose." + W12],
   "sources": [S["dm19"], S["dm14"], S["fda18"]],
   "field_notes": ["Writer round 12 2026-12-24: second kidney source = US label (two DailyMed generic labels give the same Table 3; LEVAQUIN FDA label 10/2018 Table 3 came out scrambled, only its text read). US generic labels copy the reference label: counted as ONE source (writer call; vetters decide). Agreement with the UK SmPC at 20-49/50-20 ml/min; disagreement at 10-19, under 10 and dialysis - all kept. Status stays Provisional: the main 500 mg x 10 days for epididymitis is CDC only. Tier: DailyMed recorded as Tier 1, matching 50 of 54 live DailyMed sources."]}},
 {"id": "levofloxacin_tularemia_adult", "append": {
   "alternative_doses": [
     L7("Kidney function reduced: creatinine clearance 20-49 ml/min (US label, 750 mg regimen)", "adult with creatinine clearance 20 to 49 ml/min (needs a blood test)",
        "Creatinine clearance 20-49 ml/min: 750 mg every 48 hours (US levofloxacin label, 750 mg every 24 hours regimen).", "every 48 hours"),
     L7("Kidney function reduced: creatinine clearance 10-19 ml/min (US label, 750 mg regimen)", "adult with creatinine clearance 10 to 19 ml/min (needs a blood test)",
        "Creatinine clearance 10-19 ml/min: 750 mg first dose, then 500 mg every 48 hours (US levofloxacin label, 750 mg every 24 hours regimen).", "every 48 hours"),
     L7("Kidney function reduced: haemodialysis or CAPD (US label, 750 mg regimen)", "adult on haemodialysis or CAPD (peritoneal dialysis)",
        "Haemodialysis or CAPD: 750 mg first dose, then 500 mg every 48 hours; no extra doses after dialysis (US levofloxacin label, 750 mg every 24 hours regimen).", "every 48 hours"),
   ],
   "warnings": ["Kidney disease (US levofloxacin label 2.3): 'No adjustment is necessary' at creatinine clearance 50 ml/min or more; below 50 the 750 mg every 24 hours regimen is reduced - see the three kidney alternatives. The US label has no row for creatinine clearance under 10 ml/min without dialysis (GAP). The UK SmPC on levofloxacin_epididymitis_adult has no 750 mg column." + W12,
                "Use note: the US label's kidney table is set by regimen (750 mg every 24 hours), not by infection; the label does not list tularemia (CDC: off-label use). These kidney alternatives apply the label's 750 mg row to CDC's 750 mg every 24 hours tularemia regimen - same pattern as round 10's SmPC rows on levofloxacin_epididymitis_adult. Vetters confirm this is allowed (owner rule: no doses by inference)." + W12,
                "inference from the US label (bands are set by creatinine clearance, a blood-test value): without a lab the band cannot be chosen from symptoms; with known kidney failure, use the band matching the last known result or get help (writer)."],
   "sources": [S["dm19"], S["dm14"], S["fda18"]],
   "field_notes": ["Writer round 12 2026-12-24: kidney alternatives added from the US label (one source: two DailyMed copies of the same label text; FDA 2018 Table 3 not readable). Single source for the kidney rows -> entry stays Provisional (main CDC dose single source as before). Paediatric tularemia entries not changed: the US label prints no paediatric kidney dose."]}},
]

PATCH = {
 "title": "Proposed patch to live tools/data/drug_doses.json from round 12 writer (2026-12-24). NOT applied. Apply only after both round 12 vets.",
 "how_to_apply": "Find each live entry by id. 'append': add each list item to the named list field (create the list if missing). 'set': replace the field value. Nothing is removed. Same semantics as round10_merge.py.",
 "patches": ITEM1 + ITEM2 + ITEM3,
}


# ================================================================== apply + validate (never writes the live table)
def apply_patch(live, patch):
    tmp = copy.deepcopy(live)
    ids = {e["id"]: e for e in tmp["entries"]}
    errs = []
    for p in patch["patches"]:
        if p["id"] not in ids:
            errs.append("patch id not live: %s" % p["id"]); continue
        if p.get("archive_and_remove"):
            errs.append("round 12 removes nothing: %s" % p["id"]); continue
        e = ids[p["id"]]
        for k, v in p.get("set", {}).items():
            e[k] = v
        for k, v in p.get("append", {}).items():
            e.setdefault(k, [])
            e[k] += copy.deepcopy(v)
    return tmp, errs


def check(live, patch):
    sys.path.insert(0, TOOLS)
    from homestead_tools.test_structure import validate
    tmp, errs = apply_patch(live, patch)
    errs += validate(tmp, allow_test=False)
    ids = [p["id"] for p in patch["patches"]]
    errs += ["duplicate patch id %s" % i for i in set(ids) if ids.count(i) > 1]
    for p in patch["patches"]:
        for s in p.get("append", {}).get("sources", []):
            if s["date"] != D:
                errs.append("%s: new source date not %s" % (p["id"], D))
        for a in p.get("append", {}).get("alternative_doses", []):
            if a["source_url"] not in {s["url"] for s in p["append"].get("sources", [])} | {s["url"] for s in next(e for e in live["entries"] if e["id"] == p["id"])["sources"]}:
                errs.append("%s: alternative source_url not among the entry's sources: %s" % (p["id"], a["source_url"]))
        # nothing live is lost: every old list item still present
        old = next(e for e in live["entries"] if e["id"] == p["id"])
        new = next(e for e in tmp["entries"] if e["id"] == p["id"])
        for k, v in old.items():
            if isinstance(v, list) and new.get(k)[:len(v)] != v:
                errs.append("%s: live list %s changed" % (p["id"], k))
            elif not isinstance(v, list) and k not in p.get("set", {}) and new.get(k) != v:
                errs.append("%s: live field %s changed" % (p["id"], k))
    if len(tmp["entries"]) != len(live["entries"]):
        errs.append("entry count changed")
    return errs, tmp


SMOKE = [
 ("HRZE fixed-dose combination", 14, 37, "tuberculosis intensive phase fixed-dose combination: 35 to under 40 kg"),
 ("HRZE fixed-dose combination", 15, 45, "tuberculosis intensive phase fixed-dose combination: 40 to under 55 kg"),
 ("HRZE fixed-dose combination", 15, 70, "tuberculosis intensive phase fixed-dose combination: 55 kg and over"),
 ("HRZE fixed-dose combination", 40, 60, "tuberculosis intensive phase fixed-dose combination: 55 kg and over"),
 ("HR fixed-dose combination", 15, 45, "tuberculosis continuation phase fixed-dose combination: 35 to under 55 kg"),
 ("HR fixed-dose combination", 15, 70, "tuberculosis continuation phase fixed-dose combination: 55 kg and over"),
 ("HRZE fixed-dose combination", 9, 27, "tuberculosis intensive phase fixed-dose combination: 25 to under 30 kg"),
 ("HR fixed-dose combination", 9, 27, "tuberculosis continuation phase fixed-dose combination: 25 to under 30 kg"),
 ("HRZ child fixed-dose combination", 8, 24, "hrz_fdc_tb_child_16to24_9kg"),
 ("HRZ child fixed-dose combination", 8, 20, "hrz_fdc_tb_child_16to24_9kg"),
 ("Levofloxacin", 40, 70, "levofloxacin_epididymitis_adult"),
 ("Levofloxacin", 40, 70, "tularemia"),
]


def smoke(tmp):
    with tempfile.TemporaryDirectory() as d:
        json.dump(tmp, open(os.path.join(d, "drug_doses.json"), "w"), ensure_ascii=False)
        code = ("import json,sys; sys.path.insert(0, %r)\nfrom homestead_tools.calc_safety import drug_dose\n"
                "for m,a,w,i in json.loads(sys.argv[1]):\n"
                "    r = drug_dose(m, a, w, indication=i)\n"
                "    keep = {k: r.get(k) for k in ('id','status','error','refused','choose','fixed_dose') if r.get(k) is not None}\n"
                "    alts = [(x.get('label'), x.get('applies')) for x in (r.get('other_doses') or []) if isinstance(x, dict)]\n"
                "    print(m, a, w, repr(i)[:60], '->', json.dumps(keep, ensure_ascii=False)[:260], '| alts:', alts)\n") % TOOLS
        env = dict(os.environ, HOMESTEAD_TOOLDATA=d)
        p = subprocess.run([sys.executable, "-c", code, json.dumps(SMOKE)], env=env, capture_output=True, text=True)
        print(p.stdout + p.stderr)


if __name__ == "__main__":
    h0 = hashlib.sha256(open(LIVE_PATH, "rb").read()).hexdigest()
    if "--validate-only" in sys.argv:
        patch = json.load(open(OUT_PATH, encoding="utf-8"))
    else:
        patch = PATCH
        json.dump(PATCH, open(OUT_PATH, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
        print("wrote", OUT_PATH)
    live = json.load(open(LIVE_PATH, encoding="utf-8"))
    errs, tmp = check(live, patch)
    print("%d patches; validate() on live+round12 temp copy: %s" % (len(patch["patches"]), "no errors" if not errs else "%d errors" % len(errs)))
    for m in errs:
        print("  ", m)
    smoke(tmp)
    assert hashlib.sha256(open(LIVE_PATH, "rb").read()).hexdigest() == h0, "live table changed!"
    print("live drug_doses.json NOT written (hash unchanged).")
    sys.exit(1 if errs else 0)
