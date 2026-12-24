"""Round 11 merge (2026-12-24).

Step A (default): read round11.json, apply every FIX item from MED_VET_11_A.md and MED_VET_11_B.md
plus the lead rulings, and write round11_final.json.
Step B (--merge): add round11_final.json to tools/data/drug_doses.json (backup: drug_doses.before_11merge.json).

Only wording and numbers quoted by the vetters from pages they opened are added. Vetter A recorded no URLs
for NHS SPS, JTS and the CALINA paper, and vetter B shortened four URLs; the merger took each URL exactly as
a WebSearch returned it for the page the vetter named (no page re-read by the merger). The MSD URL is the one
recorded on card H643 (opened 2026-12-23).
"""
import json, os, sys, copy

HERE = os.path.dirname(os.path.abspath(__file__))
LIVEP = os.path.join(HERE, "..", "drug_doses.json")
STAGED = os.path.join(HERE, "round11.json")
FINAL = os.path.join(HERE, "round11_final.json")
D = "2026-12-24"

CDC_ALT = "https://www.cdc.gov/yellow-book/hcp/environmental-hazards-risks/high-altitude-travel-and-altitude-illness.html"
AAFP = "https://www.aafp.org/afp/2020/0415/p505.html"
CDC_MAL = "https://www.cdc.gov/malaria/media/pdfs/2026/06/Malaria-Treatment-Tables-8-11-26.pdf"
MA091 = "https://extranet.who.int/prequal/sites/default/files/whopar_files/MA091part4v3.pdf"
MSF_AL = "https://medicalguidelines.msf.org/en/viewport/EssDr/english/artemether-lumefantrine-al-oral-16685143.html"
ACZ_SMPC = "https://www.medicines.org.uk/emc/product/2785/smpc"

WMS_NOTE = ("Lead ruling round 11 (independence): CDC Yellow Book, AAFP and MSD are one source line (WMS); "
            "NHS SPS (NaTHNaC/Cochrane) is independent; JTS's basis is unknown, so it does NOT count as an "
            "independent second source. ")
VB_NOTE = ("Vetter B round 11: CDC Yellow Book and AAFP both derive from the WMS guideline (AAFP = WMS 2019 "
           "summary; CDC dose cells moved with WMS 2019->2024), so they count as one evidence line; "
           "Provisional until a non-WMS source agrees.")


def src(source, url, quote, tier):
    return {"source": source, "url": url, "quote": quote, "tier": tier, "date": D}


S_SPS = src("NHS Specialist Pharmacy Service (SPS), 'Using medicines for preventing acute mountain sickness' "
            "(bases its advice on NaTHNaC/Fit for Travel and Cochrane reviews); opened by vetter A round 11; "
            "URL taken by the merger exactly as WebSearch returned it",
            "https://sps.nhs.uk/?p=78295",
            "'Use acetazolamide 125mg twice daily (off-label)'. Start 1-2 days before ascent and continue at least "
            "2 days after reaching the highest point; give the second dose at dinnertime; do a 2-day trial before "
            "the trip. 'Avoid acetazolamide in people with a history of anaphylaxis or other severe allergy to "
            "sulphonamide.' [vetter A, fetch-tool summary with short quotes]", 1)
S_JTS = src("US DoD Joint Trauma System (JTS), Altitude CPG infographic (date not shown per vetter A; names no "
            "basis). Lead ruling round 11: basis unknown, so NOT counted as an independent second source; opened "
            "by vetter A; URL taken by the merger exactly as WebSearch returned it",
            "https://jts.health.mil/assets/docs/Altitude_CPG_infographic-07_Mar_2024.pdf",
            "Rapid ascent to 2500-3500 m: 'acetazolamide 125mg PO BID', started before ascent (vetter A "
            "paraphrase; start wording garbled). Rapid ascent to 3500 m or higher: 'dexamethasone 4mg q6h and "
            "acetazolamide 125mg PO BID'. AMS score 10-12: 'Administer acetazolamide - 250mg every 12 hours'. "
            "AMS: 'dexamethasone - 4mg every 6 hours', 'max of 2 doses', 'No ascent until ≥24 hours after last "
            "dose'. HACE: 'dexamethasone - 8mg followed by 4mg every 6 hours'. HAPE nifedipine: 'Extended "
            "release: 30mg orally every 12 hours'; 'Immediate release: 20mg orally every 8 hours'. "
            "[vetter A, fetch-tool summary]", 1)
S_MSD = src("MSD Manual Professional Edition, Acute Altitude Illness (author Andrew M. Luks; updated Jul 2026; "
            "cites WMS 2024 - WMS source line per lead ruling); opened by vetter A round 11; URL as recorded on "
            "card H643",
            "https://www.msdmanuals.com/professional/injuries-poisoning/altitude-illness/acute-altitude-illness",
            "Acetazolamide 'should not be given to patients with a history of anaphylaxis to sulfa medications'. "
            "Dexamethasone AMS '2 to 4 mg orally every 6 hours'; HACE dexamethasone 'may be given IM or IV'. "
            "HAPE prevention 'sustained-release nifedipine 30 mg orally twice a day'. Nifedipine: 'systemic "
            "hypotension is a possible complication'. HAPE: 'Diuretics (eg, furosemide) are contraindicated'. "
            "[vetter A, fetch-tool summary]", 2)
S_CALINA = src("CALINA study: Pharmacokinetics, safety and efficacy of an optimized dose of artemether-lumefantrine "
               "in the treatment of acute uncomplicated Plasmodium falciparum malaria in neonates and infants of "
               "less than 5 kg body weight (multicentre, open-label, single-arm phase 2/3). Trop Med Health "
               "2025;53:151, PMC12590907, peer-reviewed; opened by vetter A round 11; URL taken by the merger "
               "exactly as WebSearch returned it",
               "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12590907/",
               "Dose: two 2.5/30 mg dispersible tablets, twice daily for 3 days, for infants '< 5 kg body weight "
               "but ≥ 2 kg'. Cohort 2 was aged 1-28 days; the youngest infant was 1 day old. The tablet 'has been "
               "approved by Swissmedic as the first malaria medicine for newborns and young infants (2– < 5 kg "
               "body weight)'. WHO currently recommends ACT 'at the same mg/kg body weight target dose as for "
               "children weighing ≥ 5 kg', which the paper calls 'not evidence-based'. [vetter A, fetch-tool "
               "summary with short quotes]", 1)
S_FDA_AL = src("US FDA Coartem (artemether/lumefantrine) label (Novartis; 'Revised: 1/2018'; the PDF says it 'may "
               "not be the latest approved by FDA'); opened by vetter B round 11; URL taken by the merger exactly "
               "as WebSearch returned it",
               "https://www.accessdata.fda.gov/drugsatfda_docs/label/2018/022268s019lbl.pdf",
               "Dose: 5 to <15 kg 1 tablet, 15 to <25 kg 2, 25 to <35 kg 3, 35 kg and over 4; 6 doses over 3 days; "
               "second dose 8 hours after the first, then morning and evening for 2 days. Adults: 'Four tablets as "
               "a single initial dose, 4 tablets again after 8 hours'. Food: 'should be taken with food'. 'In the "
               "event of vomiting within 1 to 2 hours of administration, a repeat dose should be taken'; if the "
               "repeat dose is also vomited, use a different antimalarial. Children: tablets 'may be crushed and "
               "mixed with a small amount of water (1 to 2 teaspoons)'. Contraindications: only hypersensitivity "
               "and strong CYP3A4 inducers (rifampin, carbamazepine, phenytoin, St John's wort). QT: avoid in "
               "hypokalaemia, hypomagnesaemia and congenital QT prolongation. 'should not be used to treat severe "
               "malaria or to prevent malaria'; delayed haemolytic anaemia reported, mostly after IV artesunate. "
               "Pregnancy: data from about 500 pregnant women, 'including a third of patients who were exposed in "
               "the first trimester', show no increase in adverse outcomes; animal data 'cannot rule out an "
               "increased risk'; use only if the benefit justifies the risk. 'It is not known whether artemether "
               "or lumefantrine is excreted in human milk'; caution. 'The safety and efficacy have not been "
               "established in pediatric patients who weigh less than 5 kg.' Hormonal contraceptives may fail: "
               "add a non-hormonal method. [vetter B, fetch-tool summary]", 2)
WHO15_URL = "https://www.afro.who.int/sites/default/files/2017-06/9789241549127_eng.pdf"
WHO15_Q = ("AL twice daily for 3 days, 6 doses: 5 to <15 kg 20 + 120 mg; 15 to <25 kg 40 + 240; 25 to <35 kg 60 + "
           "360; ≥35 kg 80 + 480. First two doses ideally 8 hours apart. Take right after food or a fat-containing "
           "drink such as milk, especially on days 2 and 3. Infants: if the drug is regurgitated within 1 hour, give "
           "the dose again. Infants under 5 kg: an ACT at the same mg/kg target dose as for children weighing 5 kg "
           "(strong recommendation, very low-quality evidence). First trimester: 7 days of quinine plus "
           "clindamycin; an ACT is the alternative if that is unavailable or fails. Lactating women: amounts in "
           "milk are relatively small. [vetter B, first 100k characters, fetch-tool paraphrase]")
WHO21_URL = "https://extranet.who.int/prequal/sites/default/files/document_files/WHO_Guidelines_Malaria_February2021.pdf"
WHO21_Q = ("ACT courses give 3 days of an artemisinin (strong recommendation, high-certainty evidence). Infants under "
           "5 kg: same mg/kg target dose as for children of 5 kg. First-trimester recommendation still quinine + "
           "clindamycin for 7 days. The dosing table was not in the part read. [vetter B, characters 0-200k only, "
           "fetch-tool paraphrase]")
CDC24_URL = ("https://wwwnc.cdc.gov/travel/yellowbook/2024/environmental%E2%80%90hazards%E2%80%90risks/"
             "high%E2%80%90elevation%E2%80%90travel%E2%80%90and%E2%80%90altitude%E2%80%90illness")
S_CDC24 = src("CDC Yellow Book 2024 edition, High Elevation Travel & Altitude Illness (Hackett and Shlim; older "
              "edition, reference list includes WMS 2019); opened by vetter B round 11; URL taken by the merger "
              "exactly as WebSearch returned it", CDC24_URL,
              "Acetazolamide prevention: adult 125 mg twice a day, or 250 mg twice a day if over 100 kg; 'Pediatric: "
              "2.5 mg/kg every 12 hours, up to 125 mg'. Text: '5 mg/kg/day in divided doses, up to 125 mg, twice a "
              "day'. Treatment: 250 mg twice a day, no pediatric row. Dexamethasone: same figures as the current "
              "page. Nifedipine: '30 mg extended-release every 12 hours, or 20 mg sustained-release every 8 hours' "
              "for prevention and treatment. [vetter B, fetch-tool summary]", 1)
S_CDC_KIDS = src("CDC Yellow Book, Traveling Safely with Infants and Children; opened by vetter B round 11; URL taken "
                 "by the merger exactly as WebSearch returned it",
                 "https://www.cdc.gov/yellow-book/hcp/family-travel/traveling-safely-with-infants-and-children.html",
                 "Acetazolamide is 'not approved for use in children aged <12 years for altitude illness'. Some "
                 "providers prescribe it anyway when slow ascent is not feasible: 1.25 mg/kg every 12 hours, maximum "
                 "125 mg per dose. No liquid form; tablets can be crushed or compounded. Preverbal children show "
                 "'loss of appetite or irritability, unexplained fussiness' and changes in sleep and activity. 'If "
                 "children demonstrate unexplained symptoms after an ascent, descent could be necessary.' "
                 "[vetter B, fetch-tool summary]", 1)
DM_URL = "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=c525ef20-ec9a-4ffd-b5ea-e53c186fe716"
DM_Q = ("Indication: 'prevention or amelioration of symptoms associated with acute mountain sickness in climbers "
        "attempting rapid ascent'. 'Dosage is 500 mg to 1000 mg daily, in divided doses'; 1000 mg recommended for "
        "rapid ascent (rescue or military). Start '24 to 48 hours before ascent' and continue 'for 48 hours while at "
        "high altitude, or longer as necessary'. 'Fatalities have occurred, although rarely, due to severe reactions "
        "to sulfonamides including Stevens-Johnson syndrome.' Pregnancy: 'teratogenic (defects of the limbs)' in "
        "animals; use only if the benefit justifies the risk. Nursing: decide whether to stop nursing or the drug. "
        "'The safety and effectiveness of acetazolamide in pediatric patients have not been established.' "
        "[vetter B, fetch-tool summary]")
S_DM = src("Acetazolamide Tablets USP, US label on DailyMed (PD-Rx repackager copy; 'Rev: 10/2025'); opened by "
           "vetter B round 11; URL taken by the merger exactly as WebSearch returned it", DM_URL, DM_Q, 2)
S_DEX = src("Dexamethasone 1 mg Tablets SmPC (Zentiva; revised 16/06/2026), via emc medicines.org.uk; opened by "
            "vetter B round 11", "https://www.medicines.org.uk/emc/product/15864/smpc",
            "4.3: hypersensitivity only. 4.4: infection risk, masked symptoms, TB and hepatitis B reactivation; "
            "avoid live vaccines; adrenal suppression after stopping; psychiatric effects including suicidality; "
            "diabetes control may worsen. 4.6: 'readily crosses the placenta'; prescribe only when the benefit "
            "outweighs the risk. Breastfeeding: no data for dexamethasone; weigh the benefit. Children in the "
            "growth phase: the risk-benefit is 'carefully weighed'. [vetter B, fetch-tool summary]", 2)
S_ADALAT = src("Adalat LA 30 mg prolonged-release tablets SmPC (Bayer; revised 12 May 2026), via emc "
               "medicines.org.uk; opened by vetter B round 11", "https://www.medicines.org.uk/emc/product/6180/smpc",
               "Taken once daily, about 24 hours apart; swallow whole and never bite, chew or break; maximum 90 mg "
               "once daily; not established under 18; avoid grapefruit juice. 4.3: hypersensitivity to "
               "dihydropyridines; cardiogenic shock; clinically significant aortic stenosis; unstable angina; MI "
               "within one month; hepatic impairment; GI obstruction or narrowing, Kock pouch, IBD or Crohn's; "
               "rifampicin. 4.4: caution with hypotension (care below systolic 90 mm Hg) and with heart failure. "
               "4.6: avoid in pregnancy unless clinically required; acute pulmonary oedema has been reported with "
               "tocolytic use. Breastfeeding: small amounts pass into milk; watch the infant for low blood "
               "pressure. [vetter B, fetch-tool summary]", 2)

CDC_ALT_ADD = (" || Round 11 vetters re-read (fetch-tool summaries): vetter A - cell 'Pediatric: 1.25 mg/kg every 12 "
               "hours, up to 125 mg' (two reads); body text 'The pediatric dose is 2.5 to 5 mg/kg/day in divided "
               "doses, up to 125 mg, twice a day'; 'people allergic to sulfa antibiotics can take acetazolamide'; "
               "'the only dose studied for treatment is 250 mg'; ibuprofen 'not quite as effectively as "
               "acetazolamide'; the dexamethasone treatment row's Indication cell is 'AMS, HACE treatment' and its "
               "Dose cell holds 'AMS: 4 mg every 6 hours' / 'HACE: 8 mg once, then 4 mg every 6 hours' / "
               "'Pediatric: 0.15 mg/kg/dose every 6 hours up to 4 mg'; sources list the WMS 2024 update. Vetter B - "
               "acetazolamide prevention 'Pediatric: 1.25 mg/kg every 12 hours, up to 125 mg', treatment "
               "'Pediatric 2.5 mg/kg every 12 hours, up to 250 mg'; no acetazolamide pregnancy or breastfeeding "
               "statement and no minimum age; Table 3.5.3 lists infants under 6 weeks as 'Caution Required'.")
AAFP_ADD = (" || Round 11 vetter A re-read: 'Dosages of 4 mg every six hours can be considered in very high-risk "
            "situations' (dexamethasone prevention); ibuprofen 'Two studies found that 600 mg three times daily is "
            "more effective than placebo, but a smaller study found no benefit.'; HAPE: 'descend at least 3,300 ft "
            "while minimizing exertion'; acetazolamide 'adjunct' to dexamethasone.")


def ent(entries, i):
    return next(e for e in entries if e["id"] == i)


def replace_item(lst, starts, new):
    idx = [n for n, x in enumerate(lst) if x.startswith(starts)]
    assert len(idx) == 1, (starts, idx)
    lst[idx[0]] = new


def append_item(lst, starts, extra):
    idx = [n for n, x in enumerate(lst) if x.startswith(starts)]
    assert len(idx) == 1, (starts, idx)
    lst[idx[0]] = lst[idx[0]].rstrip() + " " + extra


def add_source(e, s):
    assert s["url"] not in {x["url"] for x in e["sources"]}, (e["id"], s["url"])
    e["sources"].append(copy.deepcopy(s))


def extend_quote(e, url, extra):
    s = [x for x in e["sources"] if x["url"] == url]
    assert len(s) == 1, (e["id"], url)
    s[0]["quote"] += extra


def alt(label, when, fixed=None, mgkg=None, freq=None, maxs=None, maxd=None, dur=None, url=None, quote=None,
        min_age=None, max_age=None, min_w=None, max_w=None):
    return {"label": label, "when": when, "dose_mg_per_kg": mgkg, "frequency": freq, "max_single_dose_mg": maxs,
            "max_daily_mg": maxd, "max_daily_mg_per_kg": None, "duration": dur, "fixed_dose": fixed,
            "source_url": url, "quote": quote, "min_age_years": min_age, "max_age_years": max_age,
            "min_weight_kg": min_w, "max_weight_kg": max_w, "covers_outside_main": False}


def fix_al(entries):
    bands = {"artemether_lumefantrine_malaria_5to14kg": "5 to <15 kg: 20 + 120 mg (1 tablet of 20/120)",
             "artemether_lumefantrine_malaria_15to24kg": "15 to <25 kg: 40 + 240 mg (2 tablets of 20/120)",
             "artemether_lumefantrine_malaria_25to34kg": "25 to <35 kg: 60 + 360 mg (3 tablets of 20/120)",
             "artemether_lumefantrine_malaria_35kg": "≥35 kg: 80 + 480 mg (4 tablets of 20/120)",
             "artemether_lumefantrine_malaria_2to4kg": "under 5 kg: no tablet count; same mg/kg target dose as for children weighing 5 kg"}
    for i, band in bands.items():
        e = ent(entries, i)
        w, c = e["warnings"], e["contraindications"]
        # A1 (MA091 4.4 as vetter A read it; the rest marked unverified, not deleted)
        replace_item(w, "Not for P. vivax, ovale, malariae or knowlesi",
                     "MA091 4.4 (vetter A read): 'Artemether/lumefantrine has not been evaluated for the treatment of "
                     "malaria due to P. vivax'. Drafter's read also listed ovale, malariae and knowlesi, and that mixed "
                     "infection with vivax needs follow-up treatment for the liver stage [unverified - vetter A did not "
                     "see them]. (MSF lists non-falciparum malaria as an indication - different reading kept.)")
        # A3 MSF QT risk factors
        append_item(c, "Personal or family history of congenital long QT",
                    "MSF QT risk factors: 'electrolyte disturbances, pre-existing cardiac or renal disorders, and older "
                    "patients' (vetter A).")
        # B3 contraindications
        append_item(c, "Taking QT-prolonging drugs",
                    "FDA label contraindicates only hypersensitivity and strong CYP3A4 inducers; for low potassium, low "
                    "magnesium or congenital QT it says avoid.")
        append_item(c, "Taking rifampicin (TB), carbamazepine", "Also contraindicated on the FDA Coartem label.")
        # B1 vomiting, crushing, prevention, haemolysis
        replace_item(w, "Vomits within 1 hour of a dose",
                     "Vomits within 1 hour of a dose: repeat the dose (MSF 'repeat the full dose'; WHO 2015 for infants: "
                     "regurgitated within 1 h, give again; WHO-prequalified label MA091). FDA Coartem label: 'In the "
                     "event of vomiting within 1 to 2 hours of administration, a repeat dose should be taken'; if the "
                     "repeat dose is also vomited, use a different antimalarial. Windows differ (1 h vs 1 to 2 h) - "
                     "both kept.")
        w.append("Children who cannot swallow tablets: the tablets 'may be crushed and mixed with a small amount of "
                 "water (1 to 2 teaspoons)', then food or drink if possible (FDA label).")
        w.append("Not for malaria prevention (FDA label: 'should not be used to treat severe malaria or to prevent "
                 "malaria'). Delayed haemolytic anaemia has been reported, mostly after IV artesunate for severe "
                 "malaria (FDA label).")
        append_item(w, "Take with food", "FDA label: 'should be taken with food'. WHO 2015: right after food or a "
                    "fat-containing drink such as milk, especially on days 2 and 3.")
        append_item(w, "Day 1: the first two doses", "WHO 2015 and FDA label: first two doses 8 hours apart (WHO 2015: ideally).")
        append_item(w, "Hormonal contraception may fail", "FDA label: hormonal contraceptives may fail - add a non-hormonal method.")
        # B2 pregnancy and breastfeeding
        append_item(w, "Pregnancy:",
                    "FDA label: data from about 500 pregnant women, including a third exposed in the first trimester, "
                    "showed no increase in adverse outcomes; animal data 'cannot rule out an increased risk'; use if "
                    "benefit justifies risk. Older WHO guidance (Guidelines 2015, 3rd ed.; Guidelines for malaria Feb "
                    "2021): first trimester - quinine plus clindamycin for 7 days, ACT only if that is unavailable or "
                    "fails. Later WHO policy (as reported by MA091 and CDC 2026) recommends AL in the first trimester. "
                    "All kept; the WHO 2015/2021 wording is the older version.")
        append_item(w, "Breastfeeding:", "FDA label: not known whether excreted in human milk - caution. WHO 2015: "
                    "antimalarial amounts in milk are relatively small.")
        # sources
        if MA091 not in {x["url"] for x in e["sources"]}:
            # 2to4kg cites MA091 in its cautions but the drafter did not list the source: copy it (not a dose source
            # for this band - MA091 starts at 5 kg)
            m = next(x for x in ent(entries, "artemether_lumefantrine_malaria_5to14kg")["sources"] if x["url"] == MA091)
            e["sources"].append(copy.deepcopy(m))
            e["field_notes"].append("Round 11 merge: MA091 source added to this entry because its cautions cite "
                                    "MA091; MA091's lowest band is 5 kg, so it is not a dose source here.")
        extend_quote(e, MA091, " || Vetter A round 11 (4.4): 'Artemether/lumefantrine has not been evaluated for the "
                     "treatment of malaria due to P. vivax'.")
        extend_quote(e, MSF_AL, " || Vetter A round 11: QT risk factors 'electrolyte disturbances, pre-existing cardiac "
                     "or renal disorders, and older patients'.")
        add_source(e, S_FDA_AL)
        add_source(e, src("WHO Guidelines for the treatment of malaria, 3rd edition (2015), via afro.who.int; opened "
                          "by vetter B round 11; URL taken by the merger exactly as WebSearch returned it",
                          WHO15_URL, "This band - " + band + ". " + WHO15_Q, 1))
        add_source(e, src("WHO Guidelines for malaria, 16 February 2021 (older than the later WHO policy reported by "
                          "MA091 and CDC); opened by vetter B round 11; URL taken by the merger exactly as WebSearch "
                          "returned it", WHO21_URL, WHO21_Q, 1))
        if i == "artemether_lumefantrine_malaria_2to4kg":
            continue
        # A2 course disagreement + inference
        e["disagreements"].append(
            "CDC uses a 3-day AL course only for P. vivax (Table 2) and P. malariae (Table 3); Table 1 "
            "(falciparum/unknown) gives 5 days only (vetter A round 11). The 3-day/6-dose course is also given by the "
            "FDA label and WHO 2015 (6 doses), and WHO 2021 gives 3 days of an artemisinin (vetter B). Not ranked.")
        e["disagreements"].append(
            "Inference (vetter A round 11): CDC's stated reasons (immune status and body size of U.S. travelers, "
            "partial artemisinin resistance) describe a non-immune North American household. Inference from CDC "
            "footnote 5; no dose number added.")
        extend_quote(e, CDC_MAL, " || Vetter A round 11: CDC uses a 3-day AL course only in Table 2 (P. vivax) and "
                     "Table 3 (P. malariae); Table 1 (falciparum/unknown) gives the 5-day course only.")
        # B4 + lead ruling: Verified
        e["status"] = "Verified"
        e["field_notes"].append("Vetter B round 11: main 3-day dose Verified on MSF + WHO 2015 + FDA label + MA091; "
                                "CDC 5-day course is a single-source alternative, kept unranked.")
        e["field_notes"].append("Lead ruling round 11: Verified (MSF, WHO 2015, FDA label and MA091 agree on tablets "
                                "per dose and the 3-day course). CDC's 5-day course stays an unranked alternative "
                                "with its reason. Vetter A had advised Provisional (course length a critical fact, "
                                "round-10 macrogol precedent); vetter B advised Verified.")

    # AL 2 to <5 kg
    e = ent(entries, "artemether_lumefantrine_malaria_2to4kg")
    e["indication"] = "uncomplicated falciparum malaria: 2 to under 5 kg"
    e["fixed_dose"] = ("2 to under 5 kg: 2 dispersible tablets of artemether 2.5 mg/lumefantrine 30 mg per dose, twice "
                       "a day for 3 days = 6 doses (MSF; CALINA study, the same dose). CDC: 'Not recommended for "
                       "infants <5 kg' - see disagreements.")
    e["duration"] = "3 days, 6 doses (MSF; CALINA study)"
    e["strengths"] = ["artemether 2.5 mg/lumefantrine 30 mg dispersible tablet (MSF; CALINA study)"]
    replace_item(e["warnings"], "Only MSF gives a dose under 5 kg.",
                 "Under 5 kg: MSF and the CALINA study (peer-reviewed; the tablet is Swissmedic-approved for newborns "
                 "and young infants 2 to <5 kg) give this dose. The WHO-prequalified 20/120 mg label (MA091) starts at "
                 "5 kg; CDC: 'Not recommended for infants <5 kg' but 'May be considered if other treatment options are "
                 "not available or not tolerated, and benefits outweigh risks.'; FDA label: not established under 5 kg.")
    replace_item(e["seek_help"], "A baby under 5 kg with malaria",
                 "A baby under 5 kg with malaria: get help if at all possible (drafter adaptation). MSF and the CALINA "
                 "study give a dose for 2 to <5 kg; CDC does not recommend AL under 5 kg and the FDA label says it is "
                 "not established under 5 kg.")
    e["disagreements"].append(
        "WHO Guidelines 2015 and Feb 2021: infants under 5 kg should be treated with an ACT 'at the same mg/kg target "
        "dose as for children weighing 5 kg' (strong recommendation, very low-quality evidence) - supports treating, "
        "gives no tablet count. FDA label: safety and efficacy 'have not been established' under 5 kg. CALINA study "
        "(peer-reviewed) used the MSF dose in infants 2 to <5 kg and calls the WHO mg/kg approach 'not evidence-based'.")
    e["disagreements"].append(
        "Newborns (lead ruling round 11; owner policy decision pending): newborn_ok kept false for now. Position for "
        "allowing newborns (vetter A): the CALINA study's cohort 2 was aged 1-28 days (youngest 1 day old) on this "
        "dose, and the tablet 'has been approved by Swissmedic as the first malaria medicine for newborns and young "
        "infants (2– < 5 kg body weight)'; MSF's band has no age floor; WHO 2015/2021 say under-5-kg infants should be "
        "treated. Position against (vetter B, resting on CDC and FDA): CDC 'Not recommended for infants <5 kg'; FDA "
        "label: safety and efficacy not established under 5 kg; vetter B found no source addressing newborns (vetter A "
        "did, in CALINA). As set, a baby under 1 month is refused and sent to get help.")
    e["field_notes"] = [
        "Round 11 merge: the dose has two sources (MSF + CALINA study, peer-reviewed); CDC 'not recommended' under "
        "5 kg and the FDA label 'not established' under 5 kg -> Provisional (disagreement on whether to dose at all).",
        "No age limits are printed by MSF (weight bands only). newborn_ok false and min_age null = the calculator "
        "refuses under 1 month. CALINA dosed newborns from 1 day old - see disagreements (owner decision pending).",
        "Lead ruling round 11: stays Provisional; newborn_ok = false for now (owner policy decision pending). Vetter A "
        "advised newborn_ok true (MSF/WHO/CALINA study/Swissmedic); vetter B advised false and an owner question "
        "(CDC/FDA). Both positions recorded in disagreements.",
        e["field_notes"][-1],
    ]
    add_source(e, S_CALINA)


ACZ = ["acetazolamide_altitude_prevention_adult", "acetazolamide_altitude_prevention_child",
       "acetazolamide_altitude_treatment_adult", "acetazolamide_altitude_treatment_child"]
DEX = ["dexamethasone_altitude_prevention_adult", "dexamethasone_ams_treatment_adult", "dexamethasone_hace_adult",
       "dexamethasone_ams_treatment_child", "dexamethasone_hace_child"]
NIF = ["nifedipine_hape_treatment_adult", "nifedipine_hape_prevention_adult"]
ALT_ALL = ACZ + DEX + NIF + ["ibuprofen_altitude_prevention_adult"]


def fix_altitude(entries):
    for i in ALT_ALL:
        e = ent(entries, i)
        extend_quote(e, CDC_ALT, CDC_ALT_ADD)
        if AAFP in {x["url"] for x in e["sources"]}:  # dexamethasone_hace_child has no AAFP source (no child HACE dose)
            extend_quote(e, AAFP, AAFP_ADD)
        if i == "acetazolamide_altitude_prevention_adult":
            e["status"] = "Verified"
            e["field_notes"].append(WMS_NOTE + "-> Verified: CDC/WMS + NHS SPS agree on 125 mg every 12 hours. "
                                    "(Vetter A: Verified with SPS + JTS; vetter B: Provisional before SPS was known "
                                    "to the merge.) The >100 kg and US-label alternatives are single-source.")
        else:
            e["status"] = "Provisional"
            e["field_notes"].append(WMS_NOTE + "-> Provisional (every altitude entry other than "
                                    "acetazolamide_altitude_prevention_adult).")
            e["field_notes"].append(VB_NOTE)

    # ---- acetazolamide, all four (vetter B 9b; A sulfa quotes)
    for i in ACZ:
        e = ent(entries, i)
        c = e["contraindications"]
        append_item(c, "History of anaphylaxis or Stevens-Johnson syndrome",
                    "CDC (vetter A): 'people allergic to sulfa antibiotics can take acetazolamide'. MSD: 'should not be "
                    "given to patients with a history of anaphylaxis to sulfa medications'. US label: 'Fatalities have "
                    "occurred, although rarely, due to severe reactions to sulfonamides including Stevens-Johnson "
                    "syndrome.'" + (" NHS SPS: 'Avoid acetazolamide in people with a history of anaphylaxis or other "
                                    "severe allergy to sulphonamide.'" if i == ACZ[0] else ""))
        append_item(c, "Pregnancy: the SmPC says",
                    "US label: 'teratogenic (defects of the limbs)' in animals; use only if benefit justifies risk (the "
                    "SmPC 'should not be used' is the stricter reading; avoid_in_pregnancy stays true).")
        append_item(e["warnings"], "Breastfeeding: low levels", "US label: decide whether to stop nursing or the drug.")
        add_source(e, S_DM)
        add_source(e, S_MSD)
    # ---- prevention adult
    e = ent(entries, "acetazolamide_altitude_prevention_adult")
    e["fixed_dose"] = ("Adult: 125 mg by mouth every 12 hours (CDC; AAFP/WMS; NHS SPS '125mg twice daily'; JTS). CDC: "
                       "250 mg twice a day if over 100 kg (alternative). US label: 500 to 1000 mg a day (alternative).")
    e["duration"] = ("Start: the day before ascent (CDC; AAFP/WMS); 1-2 days before ascent (NHS SPS); before ascent "
                     "(JTS); 24 to 48 hours before ascent (US label). Continue: CDC 'the first two days at altitude, "
                     "longer if ascent continues'; AAFP/WMS 'two to four days after arrival at the target altitude'; "
                     "NHS SPS at least 2 days after reaching the highest point; US label 'for 48 hours while at high "
                     "altitude, or longer as necessary'. All kept.")
    e["disagreements"][0] = ("Duration: CDC continue the first two days at altitude (longer if ascent continues) vs "
                             "AAFP/WMS two to four days after arrival vs NHS SPS start 1-2 days before ascent and "
                             "continue at least 2 days after reaching the highest point vs JTS started before ascent "
                             "vs US label start 24 to 48 hours before ascent, continue 48 hours at altitude or longer "
                             "as necessary. All kept.")
    e["disagreements"][1] += (" NHS SPS: avoid with a history of anaphylaxis or other severe allergy to sulphonamide; "
                              "MSD: not with a history of anaphylaxis to sulfa medications.")
    e["disagreements"].append("Daily amount (same use, same quantity): CDC/AAFP-WMS 125 mg every 12 hours vs US label "
                              "500 to 1000 mg a day. The CDC/WMS dose is lower (stricter) and stays main; both kept.")
    e["warnings"].append("NHS SPS: give the second dose at dinnertime; do a 2-day trial of acetazolamide before the trip.")
    replace_item(e["warnings"], "The UK SmPC does not list altitude sickness",
                 "The UK SmPC does not list altitude sickness as a use (glaucoma, fluid retention, epilepsy); CDC says "
                 "acetazolamide is FDA-approved for altitude illness, and the US label lists 'prevention or "
                 "amelioration of symptoms associated with acute mountain sickness'. Altitude doses: CDC and AAFP/WMS "
                 "(one WMS line), NHS SPS, JTS and the US label (round 11 merge).")
    e["alternative_doses"].append(alt(
        "US FDA acetazolamide label: 500 to 1000 mg a day",
        "adult, prevention or amelioration of AMS in climbers attempting rapid ascent (US label; pediatric not established)",
        fixed="500 mg to 1000 mg a day in divided doses; 1000 mg for rapid ascent (rescue or military) (US label)",
        freq="in divided doses", maxd=1000,
        dur="start 24 to 48 hours before ascent; continue for 48 hours at high altitude, or longer as necessary (US label)",
        url=DM_URL, quote="'Dosage is 500 mg to 1000 mg daily, in divided doses'; 1000 mg recommended for rapid ascent "
        "(rescue or military); start '24 to 48 hours before ascent', continue 'for 48 hours while at high altitude, or "
        "longer as necessary' [vetter B, fetch-tool summary]", min_age=18))
    add_source(e, S_SPS)
    add_source(e, S_JTS)
    # ---- prevention child
    e = ent(entries, "acetazolamide_altitude_prevention_child")
    e["disagreements"] = [
        "Child prevention dose (same use, same quantity): CDC current Table 3.5.2 1.25 mg/kg every 12 hours, up to "
        "125 mg (confirmed by vetter A in two reads and by vetter B on the current CDC page and the CDC children's "
        "chapter) - stricter, main dose. The CDC current page's body text (vetter A): 'The pediatric dose is 2.5 to 5 "
        "mg/kg/day in divided doses, up to 125 mg, twice a day' (= 1.25 to 2.5 mg/kg per dose, vetter arithmetic) - "
        "the CDC table and text disagree inside CDC. CDC Yellow Book 2024 edition printed 2.5 mg/kg every 12 hours up "
        "to 125 mg (its text: '5 mg/kg/day in divided doses, up to 125 mg, twice a day'), matching AAFP/WMS 2019 2.5 "
        "mg/kg. Inference (vetter B): the current CDC figure follows the WMS 2024 update (not read). All kept as "
        "alternatives."]
    e["alternative_doses"][0]["label"] = "AAFP/WMS 2019: 2.5 mg/kg"
    e["alternative_doses"].append(alt(
        "CDC current page body text: 2.5 to 5 mg/kg/day", "child, prevention (CDC Yellow Book current page, body text; "
        "differs from the same page's table)", mgkg=[1.25, 2.5], freq="every 12 hours", maxs=125,
        dur=e["duration"], url=CDC_ALT,
        quote="'The pediatric dose is 2.5 to 5 mg/kg/day in divided doses, up to 125 mg, twice a day' (vetter A, two "
        "reads); per dose 1.25 to 2.5 mg/kg = vetter arithmetic", max_age=17.99))
    e["alternative_doses"].append(alt(
        "CDC Yellow Book 2024 edition: 2.5 mg/kg", "child, prevention (older CDC edition, matched WMS 2019)",
        mgkg=[2.5, 2.5], freq="every 12 hours", maxs=125, dur=e["duration"], url=CDC24_URL,
        quote="'Pediatric: 2.5 mg/kg every 12 hours, up to 125 mg'; text '5 mg/kg/day in divided doses, up to 125 mg, "
        "twice a day' (vetter B)", max_age=17.99))
    add_source(e, S_CDC24)
    # ---- both child entries
    for i in ("acetazolamide_altitude_prevention_child", "acetazolamide_altitude_treatment_child"):
        e = ent(entries, i)
        e["warnings"].append(
            "CDC Yellow Book (infants and children chapter): 'not approved for use in children aged <12 years for "
            "altitude illness'; some providers still prescribe it when slow ascent is not feasible; no liquid form - "
            "tablets can be crushed or compounded. US label: safety and effectiveness in pediatric patients not "
            "established. CDC Table 3.5.3: infants under 6 weeks - 'Caution Required'. Preverbal children: loss of "
            "appetite, irritability, unexplained fussiness, sleep/activity changes; unexplained symptoms after ascent - "
            "descent could be necessary (CDC).")
        replace_item(e["warnings"], "The UK SmPC does not list altitude sickness",
                     "The UK SmPC does not list altitude sickness as a use (glaucoma, fluid retention, epilepsy); CDC "
                     "says acetazolamide is FDA-approved for altitude illness (CDC children's chapter: not approved "
                     "under 12 years). The child altitude doses come from CDC and AAFP/WMS only (one WMS line).")
        add_source(e, S_CDC_KIDS)
    # ---- treatment adult
    e = ent(entries, "acetazolamide_altitude_treatment_adult")
    e["fixed_dose"] = ("Adult: 250 mg by mouth every 12 hours (CDC; AAFP/WMS; JTS at AMS score 10-12: 'Administer "
                       "acetazolamide - 250mg every 12 hours'). CDC: 'the only dose studied for treatment is 250 mg'. "
                       "AAFP/WMS: an 'adjunct' to dexamethasone for AMS or HACE treatment.")
    replace_item(e["warnings"], "The UK SmPC does not list altitude sickness",
                 "The UK SmPC does not list altitude sickness as a use (glaucoma, fluid retention, epilepsy); CDC says "
                 "acetazolamide is FDA-approved for altitude illness. Altitude treatment doses: CDC and AAFP/WMS (one "
                 "WMS line) and JTS (round 11 merge).")
    e["field_notes"].append("Vetter B round 11: the US label's 500 to 1000 mg a day for 'prevention or amelioration' "
                            "is consistent with 250 mg every 12 hours (the calculator's 500 mg a day) - context only, "
                            "not a second dose source.")
    add_source(e, S_JTS)

    # ---- dexamethasone, all five (vetter B change 9)
    for i in DEX:
        e = ent(entries, i)
        e["contraindications"] = [
            "Dexamethasone tablets SmPC (Zentiva) 4.3: hypersensitivity only.",
            "Pregnancy and breastfeeding: SmPC 4.6: 'readily crosses the placenta' - only when benefit to mother and "
            "child outweighs risk; breast-feeding: no data for dexamethasone, weigh benefit. (avoid_in_pregnancy not "
            "set.) CDC and AAFP print no dexamethasone pregnancy statement for altitude use."]
        e["warnings"].append("SmPC 4.4: raises infection risk and masks signs; TB or hepatitis B can reactivate; avoid "
                             "live vaccines; adrenal suppression after stopping; psychiatric effects including suicidal "
                             "thoughts; blood sugar may rise in diabetes.")
        if i.endswith("_child"):
            e["warnings"].append("SmPC: in children in the growth phase the risk-benefit should be 'carefully weighed'; "
                                 "therapy time-limited.")
        e["strengths"] = ["1 mg tablet (Zentiva SmPC)"]
        add_source(e, S_DEX)
    e = ent(entries, "dexamethasone_altitude_prevention_adult")
    e["fixed_dose"] += (" Very high risk: 4 mg every 6 hours (AAFP/WMS; JTS with acetazolamide for rapid ascent to "
                        "3500 m or higher) - alternative.")
    e["alternative_doses"].append(alt(
        "AAFP/WMS + JTS: 4 mg every 6 hours (very high risk)",
        "adult, very high-risk situations (AAFP/WMS) / rapid ascent to 3500 m or higher, with acetazolamide 125 mg "
        "twice a day (JTS)", fixed="Adult: 4 mg every 6 hours (AAFP/WMS 'very high-risk situations'; JTS "
        "'dexamethasone 4mg q6h and acetazolamide 125mg PO BID' for rapid ascent to 3500 m or higher).",
        freq="every 6 hours", dur=e["duration"], url=AAFP,
        quote="AAFP: 'Dosages of 4 mg every six hours can be considered in very high-risk situations'; JTS: "
        "'dexamethasone 4mg q6h and acetazolamide 125mg PO BID' (rapid ascent to 3500 m or higher) [vetter A]",
        min_age=18))
    add_source(e, S_JTS)
    e = ent(entries, "dexamethasone_ams_treatment_adult")
    e["fixed_dose"] = "Adult: 4 mg every 6 hours (CDC; AAFP/WMS; JTS 'dexamethasone - 4mg every 6 hours'). MSD: 2 to 4 mg every 6 hours (alternative)."
    e["disagreements"].append("Length: JTS 'max of 2 doses' and 'No ascent until ≥24 hours after last dose' (military "
                              "field use) vs CDC 'rarely needed beyond 1-2 days' (paraphrase). Both kept, not ranked.")
    e["disagreements"].append("Amount: MSD Manual (WMS-family reading) '2 to 4 mg orally every 6 hours' vs CDC/AAFP/JTS "
                              "4 mg every 6 hours. Both kept, not ranked.")
    e["alternative_doses"].append(alt(
        "MSD Manual (WMS family): 2 to 4 mg every 6 hours", "adult AMS treatment (MSD Manual Professional)",
        fixed="Adult: 2 to 4 mg by mouth every 6 hours (MSD).", freq="every 6 hours", url=S_MSD["url"],
        quote="'2 to 4 mg orally every 6 hours' [vetter A, fetch-tool summary]", min_age=18))
    add_source(e, S_JTS)
    add_source(e, S_MSD)
    e = ent(entries, "dexamethasone_hace_adult")
    e["fixed_dose"] = ("Adult: 8 mg once, then 4 mg every 6 hours (CDC; AAFP/WMS: 'until symptoms resolve'; JTS "
                       "'dexamethasone - 8mg followed by 4mg every 6 hours'). The same doses may be given by mouth, IV "
                       "or IM (AAFP/WMS 'orally, intravenously, or intramuscularly'; CDC routes oral, IV, IM; MSD 'may "
                       "be given IM or IV').")
    add_source(e, S_JTS)
    add_source(e, S_MSD)
    e = ent(entries, "dexamethasone_hace_child")
    e["field_notes"][0] = (
        "Single source line -> Provisional. CDC cell 'Pediatric: 0.15 mg/kg/dose every 6 hours up to 4 mg' sits in "
        "the row 'AMS, HACE treatment' (vetter B, current page; same figure in the 2024 edition) - covers HACE; still "
        "one source line. Vetter A: the row's single Dose cell holds the AMS, HACE and pediatric lines, so the "
        "pediatric line covers both (reading rests on the table layout). AAFP/WMS prints no child HACE dose.")

    # ---- nifedipine, both (vetter B change 10; vetter A warnings)
    for i in NIF:
        e = ent(entries, i)
        e["contraindications"] = [
            "Adalat LA SmPC 4.3: hypersensitivity to dihydropyridines; cardiogenic shock; clinically significant "
            "aortic stenosis; unstable angina; MI within one month; hepatic impairment; GI obstruction or narrowing, "
            "Kock pouch, IBD/Crohn's; rifampicin.",
            "Pregnancy: SmPC 4.6: avoid unless clinically required (animal embryotoxic/teratogenic; acute pulmonary "
            "oedema reported with tocolytic use). Breast-feeding: small amounts in milk; watch the infant for low "
            "blood pressure. Live entry nifedipine_severe_hypertension_pregnancy is a different use and is not touched."]
        e["avoid_in_pregnancy"] = True
        e["warnings"] += [
            "SmPC 4.4: caution with low blood pressure (care below systolic 90 mm Hg) and heart failure; avoid "
            "grapefruit juice; swallow whole - never bite, chew or break.",
            "Adalat LA 30 mg (SmPC) is a once-daily 24-hour tablet (max 90 mg once daily); the altitude sources give 30 "
            "mg every 12 hours / 20 mg every 8 hours and do not name the slow-release product - check which kind is in "
            "hand (vetter B note; product named in sources: GAP).",
            "MSD: 'systemic hypotension is a possible complication'."]
        add_source(e, S_ADALAT)
        add_source(e, S_MSD)
        e["field_notes"].append("Adult-only also supported by the Adalat LA SmPC (not established under 18).")
    e = ent(entries, "nifedipine_hape_treatment_adult")
    e["warnings"] += ["MSD: in HAPE 'Diuretics (eg, furosemide) are contraindicated'.",
                      "AAFP/WMS: 'descend at least 3,300 ft while minimizing exertion'."]
    e["fixed_dose"] = ("Adult (CDC): 30 mg sustained-release every 12 hours, or 20 mg sustained-release every 8 hours. "
                       "JTS: 'Extended release: 30mg orally every 12 hours' (agrees) or 'Immediate release: 20mg orally "
                       "every 8 hours' (alternative). AAFP/WMS (if neither oxygen nor a hyperbaric chamber is "
                       "available): 10 mg immediate-release, then 20 mg extended-release every 6 hours (alternative). "
                       "Not ranked.")
    e["disagreements"].append("20 mg every 8 hours (same amount and interval, different product): JTS 'Immediate "
                              "release: 20mg orally every 8 hours' vs CDC '20 mg SR version every 8 hours'. Both kept, "
                              "not ranked.")
    e["alternative_doses"].append(alt(
        "JTS: immediate-release 20 mg every 8 hours", "adult HAPE treatment (JTS altitude CPG infographic)",
        fixed="Adult: 20 mg immediate-release nifedipine by mouth every 8 hours (JTS).", freq="every 8 hours",
        url=S_JTS["url"], quote="'Immediate release: 20mg orally every 8 hours' [vetter A, fetch-tool summary]",
        min_age=18))
    add_source(e, S_JTS)
    e = ent(entries, "nifedipine_hape_prevention_adult")
    e["fixed_dose"] = ("Adult: 30 mg extended-release (sustained-release) every 12 hours (CDC; AAFP/WMS; MSD "
                       "'sustained-release nifedipine 30 mg orally twice a day'). CDC also: 20 mg sustained-release "
                       "every 8 hours (alternative).")
    e["confirm_condition"]["question"] = (
        "Nifedipine prevention is only for people who have had HAPE before. AAFP/WMS: 'Pharmacologic prophylaxis "
        "should be considered only for people with a history of HAPE, especially recurrent episodes.' CDC: generally "
        "reserved for people especially susceptible to HAPE. Has this person had HAPE before? If yes, call again with "
        "indication set to nifedipine_hape_prevention_adult.")
    e["field_notes"].append("Round 11 merge: confirm question fixed (both vetters) - it now tells the caller to use "
                            "the entry id; 'history of HAPE' as indication text never reached the gate because "
                            "'history' is not in the base use.")

    # ---- ibuprofen
    e = ent(entries, "ibuprofen_altitude_prevention_adult")
    e["alternative_names"] = [a for a in e["alternative_names"] if a != "ibuprofen (child)"]
    e["fixed_dose"] = ("Adult: 600 mg every 8 hours (CDC text: helps prevent AMS, 'not quite as effectively as "
                       "acetazolamide'; AAFP/WMS: 'Two studies found that 600 mg three times daily is more effective "
                       "than placebo, but a smaller study found no benefit.').")
    replace_item(e["warnings"], "Acetazolamide works better for prevention",
                 "Acetazolamide works better for prevention (CDC: ibuprofen helps 'not quite as effectively as "
                 "acetazolamide'). AAFP/WMS: a smaller study found no benefit.")
    e["contraindications"] = [
        "Third trimester of pregnancy (MSF; copied from live ibuprofen_oral_adult, round 11 merge).",
        "Asthma triggered by aspirin or NSAIDs; past stomach bleeding/perforation from NSAIDs, or recurrent ulcer; "
        "severe kidney failure (MSF; on live ibuprofen_oral_adult - drafter pointer, kept)."]
    e["warnings"] += ["First and second trimester: only if benefit outweighs risk (MSF; copied from live ibuprofen_oral_adult).",
                      "Pregnancy: avoid; do not use from the 6th month (MSF) - use paracetamol (copied from live ibuprofen_oral_adult)."]
    e["avoid_in_pregnancy"] = True
    e["field_notes"].append("Round 11 merge (vetter B change 12): pregnancy lines and the MSF source copied from live "
                            "ibuprofen_oral_adult; avoid_in_pregnancy set; 'ibuprofen (child)' alias removed (adult-only).")
    live = json.load(open(LIVEP, encoding="utf-8"))
    ib = next(x for x in live["entries"] if x["id"] == "ibuprofen_oral_adult")
    msf = next(s for s in ib["sources"] if "msf.org" in s["url"])
    e["sources"].append(copy.deepcopy(msf))


def build():
    entries = json.load(open(STAGED, encoding="utf-8"))
    entries = copy.deepcopy(entries)
    fix_al(entries)
    fix_altitude(entries)
    for e in entries:
        e["field_notes"].append("Merged round 11 (2026-12-24) after vetter A (MED_VET_11_A.md) and vetter B "
                                "(MED_VET_11_B.md); FIX items and lead rulings applied in round11_merge.py.")
    open(FINAL, "w", encoding="utf-8").write(json.dumps(entries, indent=2, ensure_ascii=False) + "\n")
    return entries


def validate(entries, live):
    sys.path.insert(0, os.path.join(HERE, "..", ".."))
    from homestead_tools.test_structure import validate as v
    t = copy.deepcopy(live)
    t["entries"] = t["entries"] + entries
    return v(t)


def merge():
    live = json.load(open(LIVEP, encoding="utf-8"))
    new = json.load(open(FINAL, encoding="utf-8"))
    ids = {e["id"] for e in live["entries"]}
    for e in new:
        assert e["id"] not in ids, e["id"]
    before = len(live["entries"])
    live["entries"] += new
    st = {}
    for e in new:
        st.setdefault(e["status"], []).append(e["id"])
    live["merge_log"].append({"date": D, "by": "lead", "change":
        "merged round 11 (17 entries: artemether-lumefantrine uncomplicated falciparum malaria x5 weight bands; "
        "altitude illness - acetazolamide prevention/treatment adult and child, dexamethasone prevention, AMS and "
        "HACE adult and child, nifedipine HAPE treatment and prevention, ibuprofen AMS prevention) after med vet A "
        "and B (MED_VET_11_A.md, MED_VET_11_B.md); all FIX items applied in staging/round11_merge.py -> "
        "round11_final.json. Lead rulings: CDC/AAFP/MSD one WMS line, NHS SPS independent, JTS not counted -> only "
        "acetazolamide_altitude_prevention_adult Verified among altitude entries; AL 5-35+ kg Verified (CDC 5-day "
        "course unranked alternative); AL 2-<5 kg Provisional, newborn_ok false pending owner policy. Nifedipine "
        "prevention confirm question now names the entry id. Verified: %d, Provisional: %d. %d -> %d entries."
        % (len(st.get("Verified", [])), len(st.get("Provisional", [])), before, len(live["entries"]))})
    errs = validate([], live)
    assert not errs, errs[:10]
    open(LIVEP, "w", encoding="utf-8").write(json.dumps(live, indent=2, ensure_ascii=False) + "\n")
    print(before, "->", len(live["entries"]))


if __name__ == "__main__":
    if "--merge" in sys.argv:
        merge()
    else:
        ents = build()
        live = json.load(open(LIVEP, encoding="utf-8"))
        errs = validate(ents, live)
        print("validation errors:", len(errs))
        for x in errs[:30]:
            print(" ", x)
        for e in ents:
            print(e["status"], e["id"], len(e["sources"]), "sources", len(e.get("alternative_doses") or []), "alts")
