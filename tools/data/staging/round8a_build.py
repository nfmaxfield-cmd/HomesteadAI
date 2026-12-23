"""Round 8a drafter build script (2026-12-23). Writes tools/data/staging/round8a.json (20 entries)."""
import json, os
D = "2026-12-23"
EX = " [fetch-tool excerpt; fetch tool returns a model summary, not raw page text]"
PA = " [fetch-tool PARAPHRASE of the page, not verbatim; vetters re-open]"
def src(name, url, quote, tier=1): return {"source": name, "url": url, "quote": quote, "tier": tier, "date": D}
U = {
 "trials": "https://pmc.ncbi.nlm.nih.gov/articles/PMC5909210/table/Tab2",
 "cid": "https://pmc.ncbi.nlm.nih.gov/articles/PMC9155615",
 "onc": "https://medicalguidelines.msf.org/en/viewport/ONC/english/4-2-bacterial-infections-51416683.html",
 "cgvd": "https://medicalguidelines.msf.org/en/viewport/CG/english/abnormal-vaginal-discharge-18482347.html",
 "aafp": "https://www.aafp.org/afp/2022/0500/p553.html",
 "unmc": "https://www.unmc.edu/intmed/_documents/id/asp/surgical-antibiotic-prophylaxis-in-open-fractures-guideline.pdf",
 "cmn": "https://www.childrensmn.org/references/cds/recommendations-for-open-fracture-antibiotic-prophylaxis.pdf",
 "uth": "https://med.uth.edu/surgery/consensus-regarding-the-use-of-antibiotics-in-pediatric-orthopedic-trauma-patients",
}
S = {
"trials": src("SHINE trial protocol, Trials 2018 Apr 19;19:237 (doi 10.1186/s13063-018-2608-5), Table 2 'Number of tablets to be taken once daily based on WHO guidelines' (PMC5909210)", U["trials"],
  "Columns: Intensive phase '50H, 75R, 150Z' and '100E'; Continuation phase '50H, 75R'. 3.0-3.9 kg: 0.75 tablets ('in each phase'); 4.0-7.9 kg: 1; 8.0-11.9 kg: 2; 12.0-15.9 kg: 3; 16.0-24.9 kg: 4; 25.0 kg and above: 'Adult formulation and doses'. Footnote a: 'H: 10 mg/kg (range 7-15 mg/kg) to a maximum dose 300 mg/day'; 'R: 15 mg/kg (range 10-20 mg/kg) to a maximum dose 600 mg/day'; 'Z: 35 mg/kg (30-40 mg/kg)'; 'E: 20 mg/kg (15-25 mg/kg)'. Footnote b: 'additional, separate, single-dose E 100-mg tablets', intensive phase only when 'this is given as part of local practice'." + EX),
"cid": src("Clinical Infectious Diseases 2022;74(10) (published online 22 Aug 2021), Pharmacokinetics of first-line drugs in children with TB using WHO-recommended weight band doses and formulations (SHINE trial), Table 1 (PMC9155615)", U["cid"],
  "Daily doses, intensive phase, based on WHO 2015 dosing recommendations: 4.0-7.9 kg 1 RHZ tablet + 1 ethambutol 100 mg tablet; 8.0-11.9 kg 2 + 2; 12.0-15.9 kg 3 + 3; 16.0-24.9 kg 4 + 4; 25 kg or more got adult-strength tablets. Ethambutol only under local guidelines (South Africa: HIV-positive or over 8 years; Zambia: all children). Table labels the tablet 50/75/150 mg, text 75/50/150 mg (R/H/Z)." + PA),
"onc": src("MSF Essential obstetric and newborn care, 4.2 Bacterial infections (4.2.1 Syphilis, 4.2.2 Gonorrhoea, 4.2.3 Urinary tract infections) - doses for the pregnant woman", U["onc"],
  "Syphilis: benzathine benzylpenicillin IM 2.4 MIU per injection, half in each buttock; early syphilis 'single dose'; late latent 'one injection weekly for 3 weeks'; 'Only the IM route may be used.' Penicillin allergy: erythromycin PO 500 mg 4 times daily 14 days (early) or 30 days (late latent), effectiveness 'highly questionable'. Jarisch-Herxheimer: 'paracetamol PO, 1 g every 6 hours'. Gonorrhoea: ceftriaxone IM 250 mg single dose; if unavailable cefixime PO 400 mg single dose; plus azithromycin PO 1 g single dose; 'Treat simultaneously for gonorrhoea and chlamydia.' Pyelonephritis severe/complicated: ceftriaxone 1 g once daily plus gentamicin IM or slow IV (over 3 minutes) '5 mg/kg once daily for the first 3 days of treatment'; then amoxicillin/clavulanic acid PO 2000 mg daily (8:1) or 1750 mg daily (7:1), or cefixime PO 200 mg 2 times daily, to complete 10 to 14 days; 1.5 litres of water daily. Cystitis: fosfomycin 3 g once or cefixime 200 mg 2 times daily 5 days." + EX),
"cgvd": src("MSF Clinical guidelines, Abnormal vaginal discharge", U["cgvd"],
  "Trichomoniasis and bacterial vaginosis: 'tinidazole PO: 2 g single dose' 'or metronidazole PO: 2 g single dose'; treatment failure 'metronidazole PO: 400 to 500 mg 2 times daily for 7 days' or 'tinidazole PO: 500 mg 2 times daily for 5 days'. Cervicitis gonorrhoea: 'ceftriaxone IM: 500 mg single dose' or, if unavailable, 'cefixime PO: 400 mg single dose'; same in pregnancy. Chlamydia: 'azithromycin PO: 1 g single dose' or 'doxycycline PO: 100 mg 2 times daily for 7 days'; pregnant: doxycycline replaced - 'azithromycin PO: 1 g single dose' or 'erythromycin PO: 1 g 2 times daily' or '500 mg 4 times daily for 7 days'. Partner: 'the partner receives the same treatment as the patient, whether or not symptoms are present.' Pregnancy not addressed for trichomoniasis/BV." + EX),
"aafp": src("American Family Physician 2022 (AAFP), Sexually Transmitted Infections: Updated Guideline From the CDC (summary of CDC 2021 STI treatment guidelines)", U["aafp"],
  "Chlamydia: 'Doxycycline, 100 mg orally twice a day for 7 days'; pregnancy and children <8 years and >=45 kg: azithromycin 1 g orally single dose; children >=8 years: azithromycin 1 g single dose or doxycycline 100 mg twice a day 7 days; repeat testing 4 weeks after treatment in pregnancy. Gonorrhea: 'Ceftriaxone, 500 mg intramuscularly in a single dose'; 150 kg or more: 1 g; 'single-dose cefixime (Suprax), 800 mg orally, can be used to treat sex partners.' Syphilis primary/secondary/early latent (incl. pregnancy): benzathine penicillin G 2.4 million units IM single dose; late latent: 2.4 million units IM once a week for 3 weeks. Trichomoniasis: women metronidazole 500 mg orally twice a day 7 days; men 2 g single dose. Bacterial vaginosis: metronidazole 500 mg orally twice a day 7 days; metronidazole gel 0.75% one 5-g applicator intravaginally once a day 5 days; clindamycin cream 2% one 5-g applicator at bedtime 7 days. Abstain 7 days after single-dose treatment." + EX, 2),
"unmc": src("UNMC / Nebraska Medicine, Antibiotic Prophylaxis in Open Fractures (no date on page)", U["unmc"],
  "Type I and II: 'Cefazolin 2 g (3 g if > 120 kg) IV q8h'; severe cephalosporin allergy 'Clindamycin 900 mg IV q8h'; MRSA: add 'vancomycin 15 mg/kg IV q12h'; 'Duration of prophylaxis: 24 hours'. Type III, no gross contamination: 'Ceftriaxone 2g IV q24h'; allergy 'levofloxacin 500 mg IV q24h'; '48 hours or 24 hours after wound closure, whichever is shorter'. Type III soil or fecal contamination: 'Ceftriaxone 2 g IV q24h + metronidazole 500 mg IV q8h'; 'Duration: 48 hours after wound closure'. Standing water: 'Piperacillin/tazobactam 4.5 g IV q8h over 4 hours'. (Text vs Table 1 duration wording differs for standing water.)" + EX, 2),
"cmn": src("Children's Minnesota, Antibiotic Prophylaxis in Patients with Open Fractures (rev 09/03/24, exp 3/27)", U["cmn"],
  "Non-contaminated Types I and II: cefazolin '30 mg/kg IV q8h (max: 2000 mg per dose)'; cephalexin '30 mg/kg PO q8h (max: 1250 mg per dose)'; severe beta-lactam allergy or MRSA: vancomycin '20 mg/kg IV q8h (max: 1250 mg/dose initially)'; 24 hours. Contaminated: piperacillin-tazobactam '80 mg piperacillin/kg IV q8h (max: 4000 mg piperacillin per dose)'; oral TMP-SMX '5 mg TMP/kg PO q12h (max: 160 mg TMP per dose)' + ciprofloxacin '20 mg/kg PO q12h (max: 750 mg per dose)' + metronidazole '10 mg/kg PO q8h (max: 750 mg per dose)'. Type III contaminated: stop '24 hours after definitive closure'. Pre-incision redose: clindamycin '10 mg/kg/dose (max 900 mg) IV'. Tetanus prophylaxis should be assessed. Types by skin opening: I '< 1 cm', II '> 1 cm', III '> 10 cm' or high-energy." + EX, 2),
"uth": src("McGovern Medical School (UTHealth Houston) Dept of Surgery, Consensus Regarding the Use of Antibiotics in Pediatric Orthopedic Trauma Patients (orig. 12/2010, last review 10/2026)", U["uth"],
  "Open Types I or II: cefazolin IV '30 mg/kg/dose every 8 hours; Maximum: 2,000 mg/dose'; significant contamination add penicillin IV '100,000 units/kg/dose every 6 hours; Maximum: 4 million units/dose'. Types III A, B or C: ceftriaxone IV '50mg/kg/dose every 12 hours; maximum: 2000mg/dose' plus vancomycin. Severe penicillin or cephalosporin allergy: clindamycin IV '10 mg/kg/dose q 8 hours, Maximum 900 mg/dose'. Gentamicin IV (Type II or III with significant contamination): '2.5 mg/kg/dose q 8 hours'. Duration '24 hours'; Type III may extend 'up to 72 hours' if repair delayed. Closed fractures: cefazolin 30 mg/kg, 'maximum 2 grams for patients less than 100 kg', 3 g over 100 kg." + EX, 2),
}
BASE = dict(alternative_names=[], dose_mg_per_kg=None, frequency=None, max_single_dose_mg=None, max_daily_mg=None, max_daily_mg_per_kg=None,
 min_age_years=None, max_age_years=None, min_weight_kg=None, max_weight_kg=None, newborn_ok=False, adult_dose_mg=None, adult_dose=None, fixed_dose=None,
 duration=None, strengths=[], contraindications=[], warnings=[], seek_help=[], sources=[], disagreements=[], status="Provisional", alternative_doses=[], field_notes=[])
NAMES = {"HRZ child fixed-dose combination": ["HRZE fixed-dose combination", "HR fixed-dose combination", "RHZ", "HRZ", "RH", "HR",
          "isoniazid-rifampicin-pyrazinamide dispersible", "isoniazid-rifampicin dispersible", "child TB fixed-dose combination"],
 "Gentamicin": ["Garamycin"], "Benzathine benzylpenicillin": ["benzathine penicillin G", "benzathine penicillin", "Bicillin L-A", "Extencilline"],
 "Azithromycin": ["Zithromax"], "Doxycycline": ["Vibramycin", "Doxine"], "Cefixime": ["Suprax"], "Metronidazole": ["Flagyl"],
 "Cefazolin": ["cefazoline", "Ancef"], "Cefalexin": ["cephalexin", "Keflex"], "Ceftriaxone": ["Rocephin"], "Clindamycin": ["Cleocin", "Dalacin"]}
OUT = []
def E(id, name, route, ind, srcs, **kw):
    e = dict(BASE); e.update(id=id, name=name, route=route, indication=ind, sources=[S[s] for s in srcs])
    e["alternative_names"] = list(NAMES.get(name, []))
    for k in ("strengths", "contraindications", "warnings", "seek_help", "disagreements", "alternative_doses", "field_notes"): e[k] = list(kw.pop(k, []))
    e.update(kw)
    e["field_notes"].append("Drafter round 8a 2026-12-23: alternative_names are writer knowledge (names already used in the live table where they exist), not read on a page.")
    OUT.append(e); return e
def ALT(label, when, url, quote, **kw):
    a = dict(label=label, when=when, dose_mg_per_kg=None, frequency=None, max_single_dose_mg=None, max_daily_mg=None, max_daily_mg_per_kg=None, duration=None,
             fixed_dose=None, source_url=url, quote=quote, min_age_years=None, max_age_years=None, min_weight_kg=None, max_weight_kg=None, covers_outside_main=False)
    a.update(kw); return a

# ---------------- 1. TB child dispersible fixed-dose tablets (both phases, one entry per weight band)
TBW = [
 "Two tablets, two phases (Trials 2018 Table 2, WHO-based): INTENSIVE phase (first 2 months) = dispersible H50/R75/Z150 tablets (isoniazid 50 mg, rifampicin 75 mg, pyrazinamide 150 mg) PLUS, where used, separate ethambutol 100 mg tablets in the same count. CONTINUATION phase = dispersible H50/R75 tablets (isoniazid 50 mg, rifampicin 75 mg) in the same count. The child tablet has NO ethambutol inside (writer note from the column headings).",
 "Ethambutol in children (Trials 2018 footnote b): 'additional, separate, single-dose E 100-mg tablets', intensive phase only when 'this is given as part of local practice'. CID 2021: given under local guidelines (South Africa: HIV-positive or over 8 years; Zambia: all children). MSF/PIH (live ethambutol_tb sources): 'ethambutol is not routinely given to all children' and can be removed in non-HIV-infected children where HIV and/or isoniazid resistance is low.",
 "Dose basis per kg (Trials 2018 footnote a): H 10 mg/kg (7-15) max 300 mg/day; R 15 mg/kg (10-20) max 600 mg/day; Z 35 mg/kg (30-40); E 20 mg/kg (15-25). Same as the live single-drug child entries (isoniazid/rifampicin/pyrazinamide _tb_child_under30kg, ethambutol_tb).",
 "TB treatment needs FOUR medicines together for the first 2 months (isoniazid, rifampicin, pyrazinamide, ethambutol where used = intensive phase) then TWO (isoniazid + rifampicin = continuation phase). Never give one TB medicine alone (MSF/PIH regimen tables, as in the live TB entries).",
 "Regimen length (MSF/PIH Table 9.1, as in the live TB entries): 4 months 2(HRZE)/2(HR) for children over 3 months and adolescents under 16 with non-severe TB; 6 months 2(HRZE)/4(HR) for children not eligible for 4 months; 12 months 2(HRZE)/10(HR) for miliary TB and TB meningitis; 9-12 months 2(HRZE)/7-10(HR) for bone and joint TB.",
 "25 to under 30 kg: Trials 2018 prints '25.0 kg and above: Adult formulation and doses', and CID 2021 says children 25 kg or more got adult-strength tablets, but no adult tablet COUNT for 25-29.9 kg was read (the live adult tablet entries start at 30 kg; MSF Appendix 13 rows under 30 kg unreadable). Use the single-drug child entries: isoniazid_tb_child_under30kg, rifampicin_tb_child_under30kg, pyrazinamide_tb_child_under30kg, ethambutol_tb.",
 "Dispersible tablets: writer adaptation - disperse in a little clean water just before giving (how to disperse was not read on the opened pages).",
 "Isoniazid nerve damage: pyridoxine (live entries pyridoxine_isoniazid_prevention, pyridoxine_isoniazid_neuropathy).",
 "Writer adaptation: TB diagnosis and drug-resistance testing normally need a laboratory; treating presumed TB without them risks wrong treatment and resistance. Missed doses breed resistance - the full course matters.",
]
TBH = ["Yellow skin or eyes, dark urine, vomiting or abdominal pain on treatment (possible liver damage from isoniazid, rifampicin or pyrazinamide - MSF lists hepatotoxicity for all three, live TB entries): stop and get help.",
       "Child under 25 kg not gaining weight or getting worse on treatment, or any child under 4 kg: get skilled help (writer adaptation)."]
TBN = ["Provisional: the 4.0-24.9 kg intensive-phase counts agree in two journals (Trials 2018 and Clin Infect Dis 2021), but both are papers from the same SHINE trial group restating WHO guidance, and the continuation-phase counts (and the 3.0-3.9 kg band) come from Trials 2018 alone. No WHO page with a readable table was found (tbksp.who.int node/2145 and node/3053 tables are images).",
       "Band edges as printed with decimals: '4.0-7.9' = 4 to under 8 kg, etc. (calculator: min inclusive, max exclusive). No rounding choice needed.",
       "One entry covers both phases because the printed counts are the same in both phases (writer choice to save entries). Names: main name 'HRZ child fixed-dose combination'; alternative names include 'HRZE fixed-dose combination' and 'HR fixed-dose combination' so a child request under those names reaches this entry (writer choice; vetters check the calculator 'choose' result).",
       "newborn_ok false (writer choice): the table prints weight only, no age; the live single-drug child entries also refuse newborns."]
TB_BANDS = [("3to3_9kg", 3, 4, "0.75", "3.0-3.9 kg: 0.75 tablets", ["trials"]),
            ("4to7_9kg", 4, 8, "1", "4.0-7.9 kg: 1", ["trials", "cid"]),
            ("8to11_9kg", 8, 12, "2", "8.0-11.9 kg: 2", ["trials", "cid"]),
            ("12to15_9kg", 12, 16, "3", "12.0-15.9 kg: 3", ["trials", "cid"]),
            ("16to24_9kg", 16, 25, "4", "16.0-24.9 kg: 4", ["trials", "cid"])]
for tag, lo, hi, n, printed, ss in TB_BANDS:
    w = list(TBW)
    notes = list(TBN)
    if tag == "3to3_9kg":
        w.insert(0, "3.0-3.9 kg: 0.75 tablet = three quarters of a dispersible tablet (Trials 2018). Writer adaptation: disperse one tablet in a measured amount of water and give three quarters of it, or ask a skilled person; Clin Infect Dis 2021 table starts at 4.0 kg.")
        notes.append("3.0-3.9 kg band from Trials 2018 only. The fetch summary said '0.75 tablets in each phase'; whether the 100E column also prints 0.75 for this band is not clear in the read - vetters re-open.")
    # writer arithmetic for the H and R mg/kg at the band edges
    H, R = 50 * float(n), 75 * float(n)
    notes.append("Writer arithmetic (not printed): %s tablet(s) = isoniazid %g mg, rifampicin %g mg, pyrazinamide %g mg; at %g kg H %.1f mg/kg, R %.1f mg/kg; at %.1f kg H %.1f mg/kg, R %.1f mg/kg. Below the footnote ranges near some band tops - as printed." % (n, H, R, 150 * float(n), lo, H / lo, R / lo, hi - 0.1, H / (hi - 0.1), R / (hi - 0.1)))
    E("hrz_fdc_tb_child_%s" % tag, "HRZ child fixed-dose combination", "oral",
      "tuberculosis child dispersible fixed-dose combination (intensive and continuation phase): child %g to under %g kg" % (lo, hi), ss,
      fixed_dose="Child %g to under %g kg: %s tablet(s) once daily. Intensive phase (first 2 months): %s dispersible H50/R75/Z150 tablet(s) + %s ethambutol 100 mg tablet(s) where ethambutol is used. Continuation phase: %s dispersible H50/R75 tablet(s) (Trials 2018 Table 2, based on WHO guidelines%s)." % (lo, hi, n, n, n, n, "; same intensive counts in Clin Infect Dis 2021" if "cid" in ss else ""),
      frequency="once daily", min_weight_kg=lo, max_weight_kg=hi, newborn_ok=False,
      duration="Intensive phase 2 months, then continuation phase; total 4, 6, 9-12 or 12 months by regimen (MSF/PIH Table 9.1, live TB entries).",
      strengths=["Dispersible H50/R75/Z150 mg (intensive phase)", "Dispersible H50/R75 mg (continuation phase)", "Ethambutol 100 mg (separate tablet)"],
      contraindications=["See the single-drug TB entries for each component's contra-indications (MSF/PIH, live entries): severe hepatic impairment (H, Z), severe gout (Z), severe renal impairment or optic neuritis (E), past severe blood disorder on a rifamycin (R)."],
      warnings=w, seek_help=TBH,
      disagreements=["Clin Infect Dis 2021 notes its table labels the tablet 50/75/150 mg while its text says 75/50/150 mg (R/H/Z order). Trials 2018 heading reads '50H, 75R, 150Z'. Same tablet, different letter order (writer reading) - vetters check."] if "cid" in ss else [],
      field_notes=notes)

# ---------------- 2. Pregnancy infections
E("gentamicin_pyelonephritis_pregnancy", "Gentamicin", "IM", "kidney infection in pregnancy (acute pyelonephritis), severe or complicated or not better after 24 hours: pregnant woman, with ceftriaxone",
  ["onc"], dose_mg_per_kg=[5, 5], frequency="once daily", duration="first 3 days of treatment only (MSF ONC 4.2.3)", min_age_years=12, pregnancy_only=True,
  warnings=["MSF regimen (ONC 4.2.3): ceftriaxone 1 g slow IV (over 3 minutes) or infusion (over 30 minutes) once daily PLUS gentamicin IM or slow IV (over 3 minutes) 5 mg/kg once daily for the first 3 days; then by mouth amoxicillin/clavulanic acid 2000 mg a day (8:1, e.g. 2 tablets of 500/62.5 mg 2 times daily) or 1750 mg a day (7:1, 1 tablet of 875/125 mg 2 times daily), or cefixime 200 mg 2 times daily, to complete 10 to 14 days in total. Drink 1.5 litres of water a day.",
   "Uncomplicated pyelonephritis in pregnancy (MSF ONC): ceftriaxone 1 g IM or slow IV once daily without gentamicin, oral switch after 24 to 48 hours without fever. Live entry ceftriaxone_pyelonephritis_adult covers ceftriaxone (MSF CG).",
   "Ceftriaxone IM diluent contains lidocaine: 'Do not administer ceftriaxone reconstituted with this diluent intravenously' (MSF ONC).",
   "Threatened preterm delivery with pyelonephritis: MSF ONC refers to its Section 4.10 (not opened).",
   "Gentamicin can cause permanent deafness/dizziness and kidney damage; caution and lower dose in kidney problems (cross-reference to the vetted live entry gentamicin_severe_adult, not re-opened in round 8a).",
   "No maximum single dose was printed on the opened page (a 100 kg woman would get 500 mg by the mg/kg rule - calculator arithmetic).",
   "An injection needs someone trained and sterile equipment; hospital-level care if at all possible (writer adaptation)."],
  contraindications=["Pregnancy: MSF EssDr gentamicin 'administer only if clearly needed (risk of fetal ototoxicity)' (cross-reference to the vetted live entry gentamicin_severe_adult; not re-opened in round 8a). MSF ONC prints gentamicin for this use in pregnancy, so no avoid flag."],
  seek_help=["Kidney infection in pregnancy (fever, flank pain, vomiting) can cause early labour and sepsis: give the first doses and get skilled help (writer adaptation)."],
  field_notes=["Single source (MSF ONC) -> Provisional.", "min_age_years 12 = the convention of the live pregnancy-only entries (owner question on 12 years still open).", "Route set to IM; MSF also prints slow IV over 3 minutes."])

BW = ["Only by deep IM injection: 'Only the IM route may be used' (MSF ONC). 2.4 MIU is split, half in each buttock (MSF ONC). MSF suggests reconstituting with lidocaine without epinephrine to reduce injection pain (MSF ONC).",
 "Jarisch-Herxheimer reaction (fever, chills, aches) may follow the first dose, 'especially in patients with early syphilis' (MSF ONC); symptomatic treatment: paracetamol 1 g every 6 hours (MSF ONC; live paracetamol_oral_adult).",
 "Treat the sexual partner(s) with the same treatment (MSF ONC). Universal syphilis screening in pregnancy (AAFP/CDC).",
 "Penicillin allergy (MSF ONC, pregnant woman): erythromycin 500 mg by mouth 4 times daily for 14 days (early) or 30 days (late latent) - MSF calls its effectiveness 'highly questionable' (not drafted as an entry; no live erythromycin syphilis entry).",
 "The newborn of a mother with syphilis needs its own assessment and treatment: MSF ONC defers newborn treatment to its chapter 10 (not opened) - GAP.",
 "Units, not mg: 2.4 million international units (MIU). The calculator gives text only for this entry."]
E("benzathine_benzylpenicillin_syphilis_early", "Benzathine benzylpenicillin", "IM", "syphilis, early (primary, secondary or early latent), including in pregnancy: adult",
  ["onc", "aafp"], fixed_dose="2.4 million IU (MIU) deep IM, single dose (MSF ONC for the pregnant woman; AAFP/CDC 2021 for primary, secondary and early latent syphilis, including pregnancy).",
  frequency="once (single dose)", duration="single dose", min_age_years=18,
  warnings=BW, contraindications=["Penicillin allergy: see the erythromycin line in warnings (MSF ONC)."],
  seek_help=["Syphilis in pregnancy can kill or harm the baby: get the mother and partner treated and the newborn examined (writer adaptation)."],
  field_notes=["Two publishers (MSF Tier 1, AAFP summary of CDC Tier 2) print the same dose -> Verified (writer judgement; vetters re-check).", "min_age_years 18 is a writer choice: MSF ONC is for pregnant women of any age, AAFP read says 'including pregnancy and HIV' without an age line. Adolescents: GAP (re-open CDC page).", "Late latent (or unknown duration): separate entry benzathine_benzylpenicillin_syphilis_late_latent."],
  status="Verified")
E("benzathine_benzylpenicillin_syphilis_late_latent", "Benzathine benzylpenicillin", "IM", "syphilis, late latent (or of unknown duration), including in pregnancy: adult",
  ["onc", "aafp"], fixed_dose="2.4 million IU (MIU) deep IM once a week for 3 weeks (3 injections) (MSF ONC: 'one injection weekly for 3 weeks'; AAFP/CDC 2021: 'once a week for 3 weeks', including pregnancy).",
  frequency="once a week", duration="3 weeks (3 injections)", min_age_years=18,
  warnings=BW, contraindications=["Penicillin allergy: see the erythromycin line in warnings (MSF ONC)."],
  seek_help=["Syphilis in pregnancy can kill or harm the baby: get the mother and partner treated and the newborn examined (writer adaptation)."],
  field_notes=["Two publishers print the same schedule -> Verified (writer judgement; vetters re-check).", "Frequency 'once a week': the calculator frequency parser reads 'once' as 1 a day; harmless here (fixed text dose, no arithmetic) but the dose text says weekly - vetters check the display.", "'Unknown duration' in the indication is writer knowledge (not printed in the reads) - vetters check or remove.", "min_age_years 18: writer choice, as in the early entry."],
  status="Verified")

CHW = ["Treat the partner with the same treatment, whether or not they have symptoms (MSF CG). No sex for 7 days after single-dose treatment and until partners are treated (AAFP/CDC).",
 "Cervicitis (discharge from the cervix): MSF treats gonorrhoea and chlamydia together (MSF CG, MSF ONC). Gonorrhoea part: live ceftriaxone_gonorrhoea_adult, or cefixime_gonorrhoea_adult (round 8a).",
 "Pregnancy: repeat the chlamydia test 4 weeks after treatment (AAFP/CDC) - needs a laboratory."]
E("azithromycin_chlamydia_adult", "Azithromycin", "oral", "chlamydia (cervicitis; urethritis), including in pregnancy: adult",
  ["cgvd", "aafp", "onc"], fixed_dose="1 g by mouth, single dose (MSF CG, pregnant and not pregnant; AAFP/CDC 2021 for pregnancy; MSF ONC gives azithromycin 1 g single dose with the gonorrhoea treatment in pregnancy).",
  frequency="once (single dose)", duration="single dose", min_age_years=18, adult_dose_mg=1000,
  warnings=CHW + ["Not pregnant, AAFP/CDC first choice is doxycycline 100 mg twice a day for 7 days (doxycycline_chlamydia_adult); MSF CG gives azithromycin 1 g or doxycycline as equals."],
  alternative_doses=[ALT("AAFP/CDC child 45 kg and over", "child under 8 years weighing 45 kg or more, and child 8 years and over", U["aafp"], "pregnancy and children <8 years and >=45 kg: azithromycin 1 g orally single dose; children >=8 years: azithromycin 1 g single dose (AAFP)" + EX,
     fixed_dose="Child 45 kg and over (any age), or 8 years and over: 1 g by mouth, single dose (AAFP/CDC).", frequency="once (single dose)", min_weight_kg=45, max_age_years=17.99, covers_outside_main=True)],
  disagreements=["Children 8 years and over: AAFP read prints azithromycin 1 g with no weight limit; children under 8 need 45 kg or more. The alternative uses min 45 kg for all ages (writer choice, stricter); an 8-17 year old under 45 kg is not covered - vetters check the CDC page."],
  field_notes=["Two publishers (MSF Tier 1, AAFP Tier 2) print 1 g single dose for adults and in pregnancy -> Verified for adults 18+ (writer judgement).", "No avoid flag: both sources give it in pregnancy."],
  status="Verified")
E("doxycycline_chlamydia_adult", "Doxycycline", "oral", "chlamydia (cervicitis; urethritis), not pregnant: adult",
  ["cgvd", "aafp"], fixed_dose="100 mg by mouth 2 times a day for 7 days (MSF CG; AAFP/CDC 2021).", frequency="twice a day", duration="7 days",
  min_age_years=18, adult_dose_mg=100, avoid_in_pregnancy=True,
  contraindications=["Pregnancy: MSF CG replaces doxycycline in pregnant women with azithromycin 1 g single dose or erythromycin (1 g 2 times daily or 500 mg 4 times daily for 7 days); AAFP/CDC gives azithromycin in pregnancy. Use azithromycin_chlamydia_adult."],
  warnings=CHW,
  alternative_doses=[ALT("AAFP/CDC child 8 years and over", "child 8 years and over", U["aafp"], "children >=8 years: azithromycin 1 g single dose or doxycycline 100 mg twice a day for 7 days (AAFP)" + EX,
     fixed_dose="Child 8 years and over: 100 mg by mouth twice a day for 7 days (AAFP/CDC).", frequency="twice a day", duration="7 days", min_age_years=8, max_age_years=17.99, covers_outside_main=True)],
  disagreements=["AAFP/CDC prints doxycycline as the first choice when not pregnant; MSF CG lists azithromycin 1 g and doxycycline as equal choices. Same dose; shown, not ranked."],
  field_notes=["Two publishers print the same dose -> Verified for adults (writer judgement).", "Child 8+ alternative: no weight limit in the AAFP read (vetters check the CDC page)."],
  status="Verified")
E("cefixime_gonorrhoea_adult", "Cefixime", "oral", "gonorrhoea (cervicitis; urethritis), including in pregnancy, when ceftriaxone injection is not available: adult",
  ["cgvd", "onc", "aafp"], fixed_dose="400 mg by mouth, single dose, if ceftriaxone is not available (MSF CG; MSF ONC for the pregnant woman).",
  frequency="once (single dose)", duration="single dose", min_age_years=18, adult_dose_mg=400,
  warnings=["Treat for chlamydia at the same time: azithromycin 1 g single dose (MSF ONC; azithromycin_chlamydia_adult).", "Treat the sexual partner(s) with the same treatment (MSF CG, MSF ONC).", "First choice is ceftriaxone IM (live ceftriaxone_gonorrhoea_adult)."],
  alternative_doses=[ALT("AAFP/CDC, partner treatment only", "sex partner of a person with gonorrhoea, expedited partner therapy (different use)", U["aafp"], "'single-dose cefixime (Suprax), 800 mg orally, can be used to treat sex partners.' (AAFP)" + EX,
     fixed_dose="Sex partner (expedited partner therapy): 800 mg by mouth, single dose (AAFP/CDC).", frequency="once (single dose)", min_age_years=18)],
  disagreements=["MSF: 400 mg single dose for the patient when ceftriaxone is unavailable. AAFP/CDC: 800 mg single dose, printed only for treating sex partners. Different uses as printed - both shown, not ranked.",
   "Ceftriaxone (for the live entry, not this one): MSF ONC prints 250 mg IM single dose for the pregnant woman; MSF CG and AAFP/CDC print 500 mg (AAFP: 1 g at 150 kg or more). Flag for the live ceftriaxone_gonorrhoea_adult entry (amendment, not drafted here)."],
  field_notes=["400 mg from one publisher (MSF, two pages) -> Provisional.", "min_age_years 18 is a writer choice (no age printed). No avoid flag: MSF ONC prints it for pregnant women."])

MW = ["No alcohol during treatment and for 48 hours after (live metronidazole entries, HSE/MSF; not re-opened in round 8a).",
 "Pregnancy: neither opened page gives a pregnancy-specific schedule for this use (MSF CG 'not addressed'; AAFP read none). Live metronidazole entries: MSF 'no contra-indication' in pregnancy (cross-reference).",
 "Treat the partner with the same treatment, whether or not they have symptoms (MSF CG)."]
E("metronidazole_trichomoniasis_adult", "Metronidazole", "oral", "trichomoniasis (vaginal discharge; urethritis): adult",
  ["cgvd", "aafp"], fixed_dose="MSF: 2 g by mouth, single dose (treatment failure: 400 to 500 mg 2 times daily for 7 days). AAFP/CDC 2021: women 500 mg 2 times a day for 7 days; men 2 g single dose. Both shown - see disagreements.",
  frequency="once (single dose)", duration="single dose (MSF); 7 days for women (AAFP/CDC)", min_age_years=18,
  warnings=MW + ["Tinidazole is an alternative (MSF CG): 2 g single dose; failure 500 mg 2 times daily for 5 days (not drafted as an entry)."],
  alternative_doses=[ALT("AAFP/CDC women", "women (same use; CDC 2021 first choice for women)", U["aafp"], "Trichomoniasis: women metronidazole 500 mg orally twice a day 7 days; men 2 g single dose (AAFP)" + EX,
     fixed_dose="Women: 500 mg by mouth twice a day for 7 days (AAFP/CDC).", frequency="twice a day", duration="7 days", min_age_years=18),
   ALT("MSF treatment failure", "after a failed single dose", U["cgvd"], "'metronidazole PO: 400 to 500 mg 2 times daily for 7 days' (MSF CG)" + EX,
     fixed_dose="Treatment failure: 400 to 500 mg by mouth 2 times a day for 7 days (MSF).", frequency="twice a day", duration="7 days", min_age_years=18)],
  disagreements=["Women: MSF prints 2 g once; AAFP/CDC prints 500 mg twice a day for 7 days. Same use, different schedules - both kept, neither ranked (a 7-day course totals 7 g vs 2 g; which is stricter is not a single number - writer note).", "Men: both print 2 g once (AAFP; MSF does not split by sex)."],
  field_notes=["Two publishers, schedules differ for women -> Provisional.", "min_age_years 18 is a writer choice (no age printed)."])
E("metronidazole_bacterial_vaginosis_adult", "Metronidazole", "oral", "bacterial vaginosis (thin grey fishy-smelling vaginal discharge): adult woman",
  ["cgvd", "aafp"], fixed_dose="MSF: 2 g by mouth, single dose (treatment failure: 400 to 500 mg 2 times daily for 7 days). AAFP/CDC 2021: 500 mg by mouth 2 times a day for 7 days. Both shown - see disagreements.",
  frequency="once (single dose)", duration="single dose (MSF); 7 days (AAFP/CDC)", min_age_years=18,
  warnings=MW + ["Vaginal options (AAFP/CDC, not drafted): metronidazole gel 0.75% one 5-g applicator in the vagina once a day for 5 days; clindamycin cream 2% one 5-g applicator at bedtime for 7 days.", "Tinidazole alternative (MSF CG): 2 g single dose (not drafted).", "'Thin grey fishy-smelling' in the indication is writer knowledge (not on the opened pages)."],
  alternative_doses=[ALT("AAFP/CDC 7-day course", "same use (CDC 2021 recommended regimen)", U["aafp"], "Bacterial vaginosis: metronidazole 500 mg orally twice a day 7 days (AAFP)" + EX,
     fixed_dose="500 mg by mouth twice a day for 7 days (AAFP/CDC).", frequency="twice a day", duration="7 days", min_age_years=18),
   ALT("MSF treatment failure", "after a failed single dose", U["cgvd"], "'metronidazole PO: 400 to 500 mg 2 times daily for 7 days' (MSF CG)" + EX,
     fixed_dose="Treatment failure: 400 to 500 mg by mouth 2 times a day for 7 days (MSF).", frequency="twice a day", duration="7 days", min_age_years=18)],
  disagreements=["MSF prints 2 g once; AAFP/CDC prints 500 mg twice a day for 7 days. Same use, different schedules - both kept, neither ranked."],
  field_notes=["Two publishers, schedules differ -> Provisional.", "Partner treatment for BV: MSF's general vaginitis rule says treat the partner; AAFP read says nothing - vetters check."])

# ---------------- 3. Open-fracture antibiotic prophylaxis
FW = ["Open fracture = broken bone with a wound over it. These are PROPHYLAXIS courses given alongside surgical washing-out (debridement) and wound care; antibiotics do not replace cleaning the wound (writer adaptation). Without surgery the infection risk is much higher - get skilled help.",
 "Type by wound (Children's Minnesota): Type I skin opening under 1 cm, Type II over 1 cm, Type III over 10 cm or high-energy/comminuted. Soil, faecal, farm or standing-water contamination changes the drug (UNMC, UTH, Children's MN).",
 "Check tetanus: 'Tetanus prophylaxis should be assessed' (Children's MN) - live entries tetanus_vaccine_wound_*, tetanus_immune_globulin_wound.",
 "Bite-caused open fracture: Children's MN uses ampicillin-sulbactam / amoxicillin-clavulanate and assesses rabies (live amoxicillin_clavulanate_bites, rabies entries)."]
FH = ["Open fracture: splint, cover the wound, give the first antibiotic dose as soon as possible and get surgical help (writer adaptation).",
      "Spreading redness, pus, fever or foul smell from the wound: infection, not prophylaxis - get help (writer adaptation)."]
E("cefazolin_open_fracture_child", "Cefazolin", "IV", "open fracture antibiotic prophylaxis, type I or II, not heavily contaminated: child",
  ["cmn", "uth"], dose_mg_per_kg=[30, 30], frequency="every 8 hours", max_single_dose_mg=2000, min_age_years=0.083, max_age_years=17.99,
  duration="24 hours (Children's MN; UTH)",
  warnings=FW + ["Contamination: UTH adds penicillin IV 100,000 units/kg/dose every 6 hours (max 4 million units/dose) for soil, faecal or farm contamination, or gentamicin 2.5 mg/kg every 8 hours (gentamicin_open_fracture_contaminated_child); Children's MN switches contaminated wounds to piperacillin-tazobactam 80 mg piperacillin/kg every 8 hours (max 4000 mg) (not drafted).",
   "Oral option for non-contaminated Types I and II: cefalexin 30 mg/kg every 8 hours (cefalexin_open_fracture_child, Children's MN).",
   "Severe penicillin/cephalosporin allergy: clindamycin (clindamycin_open_fracture_child, UTH) or vancomycin 20 mg/kg every 8 hours (Children's MN; not drafted)."],
  contraindications=["Severe beta-lactam (penicillin or cephalosporin) allergy: use the allergy alternative (UTH clindamycin; Children's MN vancomycin)."],
  seek_help=FH,
  field_notes=["Two different publishers (Children's Minnesota, UTHealth Houston; both Tier 2 hospital/medical-school guidelines) print the same dose, max and duration -> Verified (writer judgement; vetters re-check).", "Age edges 0.083 / 17.99 are writer choices ('pediatric'); neither page prints a newborn line.", "UTH closed-fracture line (different use): 30 mg/kg, max 2 g under 100 kg, 3 g over 100 kg."],
  status="Verified")
E("cefazolin_open_fracture_adult", "Cefazolin", "IV", "open fracture antibiotic prophylaxis, type I or II: adult",
  ["unmc"], fixed_dose="Adult: 2 g IV every 8 hours; 3 g if over 120 kg (UNMC).", frequency="every 8 hours", min_age_years=18, adult_dose_mg=2000,
  duration="24 hours (UNMC)",
  warnings=FW + ["Severe cephalosporin allergy: clindamycin 900 mg IV every 8 hours (UNMC; not drafted as an adult entry). Known MRSA: add vancomycin 15 mg/kg IV every 12 hours (UNMC; not drafted).",
   "Type III wounds: ceftriaxone (ceftriaxone_open_fracture_type3_adult)."],
  contraindications=["Severe cephalosporin allergy: clindamycin 900 mg IV every 8 hours instead (UNMC)."], seek_help=FH,
  disagreements=["Weight step for 3 g: UNMC 'over 120 kg' (adult open fracture); UTH 'over 100 kg' (paediatric closed fracture, different use). Labelled as different uses."],
  field_notes=["Single source (UNMC) -> Provisional.", "No adult oral option was printed on the opened pages - GAP."])
E("cefalexin_open_fracture_child", "Cefalexin", "oral", "open fracture antibiotic prophylaxis by mouth, type I or II, not contaminated: child",
  ["cmn"], dose_mg_per_kg=[30, 30], frequency="every 8 hours", max_single_dose_mg=1250, min_age_years=0.083, max_age_years=17.99,
  duration="24 hours (Children's MN)",
  warnings=FW + ["IV first choice: cefazolin 30 mg/kg every 8 hours (cefazolin_open_fracture_child).", "Contaminated wound, by mouth (Children's MN): TMP-SMX 5 mg TMP/kg every 12 hours (max 160 mg TMP) + ciprofloxacin 20 mg/kg every 12 hours (max 750 mg) + metronidazole 10 mg/kg every 8 hours (max 750 mg) (not drafted as entries)."],
  contraindications=["Severe beta-lactam allergy: Children's MN uses vancomycin (IV) instead."], seek_help=FH,
  field_notes=["Single source -> Provisional.", "Age edges 0.083 / 17.99 writer choices."])
E("ceftriaxone_open_fracture_type3_child", "Ceftriaxone", "IV", "open fracture antibiotic prophylaxis, type III (large wound or high-energy): child",
  ["uth"], dose_mg_per_kg=[50, 50], frequency="every 12 hours", max_single_dose_mg=2000, min_age_years=0.083, max_age_years=17.99,
  duration="24 hours; up to 72 hours if repair is delayed or debridement incomplete (UTH)",
  warnings=FW + ["UTH gives it with vancomycin (MRSA cover; not drafted). Contamination: add penicillin IV 100,000 units/kg every 6 hours (max 4 million units) (UTH).",
   "Children's MN uses piperacillin-tazobactam for contaminated Type III wounds instead (not drafted); stop 24 hours after definitive closure.",
   "Ceftriaxone IM diluent contains lidocaine - never give that solution IV (MSF ONC wording, general ceftriaxone rule)."],
  seek_help=FH,
  disagreements=["Once-daily vs twice-daily ceftriaxone: UTH child 50 mg/kg every 12 hours (max 2000 mg/dose); UNMC adult 2 g every 24 hours. Different age groups (labelled)."],
  field_notes=["Single source -> Provisional.", "The MSF ONC lidocaine line is from a different use (a general handling rule) - vetters may move it."])
E("ceftriaxone_open_fracture_type3_adult", "Ceftriaxone", "IV", "open fracture antibiotic prophylaxis, type III (large wound or high-energy): adult",
  ["unmc"], fixed_dose="Adult: 2 g IV every 24 hours (UNMC). Soil or faecal contamination: ceftriaxone 2 g IV every 24 hours + metronidazole 500 mg IV every 8 hours (UNMC).",
  frequency="every 24 hours", min_age_years=18, adult_dose_mg=2000,
  duration="No gross contamination: '48 hours or 24 hours after wound closure, whichever is shorter'; soil or faecal contamination: '48 hours after wound closure' (UNMC)",
  warnings=FW + ["Standing-water exposure: piperacillin-tazobactam 4.5 g IV every 8 hours over 4 hours (UNMC; not drafted). Severe cephalosporin allergy: levofloxacin 500 mg IV every 24 hours (+ metronidazole 500 mg every 8 hours if contaminated) (UNMC; not drafted).",
   "UNMC: 'Consider orthopedic infectious diseases consult' for contaminated wounds.", "Ceftriaxone IM diluent contains lidocaine - never give that solution IV (MSF ONC, general rule)."],
  seek_help=FH,
  disagreements=["UNMC prints two durations for standing-water Type III (text '48 hours after wound closure' vs Table 1 '48 hours or 24 hours after wound closure (whichever is shorter)') - both shown."],
  field_notes=["Single source -> Provisional.", "Metronidazole 500 mg IV every 8 hours is printed with this regimen; no separate entry drafted."])
E("gentamicin_open_fracture_contaminated_child", "Gentamicin", "IV", "open fracture antibiotic prophylaxis, type II or III with significant contamination (added to cefazolin): child",
  ["uth"], dose_mg_per_kg=[2.5, 2.5], frequency="every 8 hours", min_age_years=0.083, max_age_years=17.99, duration="24 hours; Type III up to 72 hours if repair delayed (UTH)",
  warnings=FW + ["UTH lists ceftriaxone 50 mg/kg every 12 hours (max 2000 mg/dose) as the alternative to gentamicin.",
   "Gentamicin can cause permanent deafness/dizziness and kidney damage (cross-reference to the vetted live entry gentamicin_severe_child; not re-opened).",
   "No maximum dose printed on the opened page."],
  seek_help=FH,
  disagreements=["Different use from the live gentamicin_severe_child (once-daily dosing for severe infection, MSF). UTH prints 2.5 mg/kg every 8 hours for this prophylaxis. Labelled as different uses."],
  field_notes=["Single source -> Provisional.", "Age edges writer choices."])
E("clindamycin_open_fracture_child", "Clindamycin", "IV", "open fracture antibiotic prophylaxis with severe penicillin or cephalosporin allergy: child",
  ["uth", "cmn"], dose_mg_per_kg=[10, 10], frequency="every 8 hours", max_single_dose_mg=900, min_age_years=0.083, max_age_years=17.99,
  duration="24 hours (UTH)", warnings=FW + ["Children's MN prints the same 10 mg/kg (max 900 mg) dose for a different use: re-dosing before incision (and for bite-related fractures with allergy); its first choice for severe allergy is vancomycin 20 mg/kg every 8 hours."],
  seek_help=FH,
  disagreements=["Children's MN uses vancomycin, not clindamycin, as the severe-allergy option for open fractures; UTH uses clindamycin. Both shown."],
  field_notes=["Dose from UTH for this use; Children's MN prints the same dose for a different use -> Provisional.", "Age edges writer choices."])

json.dump(OUT, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "round8a.json"), "w"), indent=1, ensure_ascii=False)
print(len(OUT), "entries")
