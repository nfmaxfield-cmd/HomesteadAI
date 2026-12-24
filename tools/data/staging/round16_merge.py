"""Round 16 merge (2026-12-24): 4 NEW 3HR TB-prevention entries (HR 75/150).

Step A (default): read round16.json, apply every FIX item from MED_VET_16_A.md (C1-C8, M1-M3) and
MED_VET_16_B.md (changes 1-8, R1-R4) plus the lead rulings, and write round16_final.json.
Step B (--merge): add round16_final.json to tools/data/drug_doses.json (backup: drug_doses.before_16merge.json).
Step C (--grid): calculator grid on the live table -> round16_merge_calc_run.txt.

Only wording quoted or paraphrased by the vetters from pages they opened is added. Vetter B shortened its URLs
(no scheme, or '/.../'); the merger took each URL exactly as a WebSearch returned it for the page the vetter
named (no page re-read by the merger). Vetter B's NICE URL ('.../resources/tuberculosis-1837390683589') was not
returned by search; the search returned '.../resources/tuberculosis-pdf-1837390683589' for the same NG33 PDF.

Lead rulings (round 16):
 (a) 65 kg and over: main dose = CDC/Canada STRICTER figure in printed mg only (isoniazid 300 mg + rifampicin
     600 mg once daily); WHO-PQ 5 tablets (375/750 mg) a labelled alternative; NO tablet-count equivalent for
     the main dose (owner policy question pending).
 (b) Other bands: WHO-PQ bands stay main; CDC/Canada mg/kg shown unranked with a number-free note.
 (c) All 4 stay Provisional.
Reconciled A/B duplicates: liver, contraception, pregnancy, breastfeeding and disagreement lines are each edited
once with both vetters' additions. Where B said to remove the CDC/Canada alternative from the 65 kg entry, it is
KEPT (owner rule 2026-12-17: never drop a sourced figure - it carries the CDC child mg/kg row, which the new main
does not).
"""
import json, os, sys, copy

HERE = os.path.dirname(os.path.abspath(__file__))
LIVEP = os.path.join(HERE, "..", "drug_doses.json")
STAGED = os.path.join(HERE, "round16.json")
FINAL = os.path.join(HERE, "round16_final.json")
D = "2026-12-24"

U68 = "https://extranet.who.int/prequal/sites/default/files/whopar_files/TB068part4v2_1.pdf"
U85 = "https://extranet.who.int/prequal/sites/default/files/whopar_files/TB085part4_WHO-recomm.pdf"
UCDC = "https://www.cdc.gov/mmwr/volumes/69/rr/rr6901a1.htm"
UTPT = "https://tbksp.who.int/en/node/1271"
U632 = "https://tbksp.who.int/en/node/632"
U1272 = "https://tbksp.who.int/en/node/1272"
U2066 = "https://tbksp.who.int/en/node/2066"
UCA6 = ("https://www.canada.ca/en/public-health/services/diseases/tuberculosis/health-professionals/"
        "canadian-tuberculosis-standards/preventive-treatment-adults.html")
UCA9 = ("https://www.canada.ca/en/public-health/services/diseases/tuberculosis/health-professionals/"
        "canadian-tuberculosis-standards/pediatric-tuberculosis.html")
UNICE = "https://www.nice.org.uk/guidance/ng33/resources/tuberculosis-pdf-1837390683589"

VA = " [vetter A round 16, fetch-tool summary with short quotes]"
VB = " [vetter B round 16, fetch-tool summary]"
VBP = " [vetter B round 16, fetch-tool paraphrase]"
URLNOTE = "; URL taken by the merger exactly as WebSearch returned it for the page the vetter named"


def src(source, url, quote, tier):
    return {"source": source, "url": url, "quote": quote, "tier": tier, "date": D}


# ---------------------------------------------------------------- new sources
S_CA6 = src("Public Health Agency of Canada, Canadian Tuberculosis Standards, 8th edition (2022), Chapter 6: "
            "Tuberculosis preventive treatment in adults (page modified 2025-03-13); opened twice by vetter B round 16 "
            "(the reads agree)" + URLNOTE, UCA6,
            "Table 1, 3HR row: 'Isoniazid: 5mg/kg Maximum: 300 mg Rifampin: 10mg/kg Maximum: 600 mg'; '3 months (90 "
            "doses)'; 'Daily'; adverse effects 'Hepatoxicity, peripheral neuropathy, drug interactions'. Section 3.3.2: "
            "'The regimens described in the following sections are not recommended for general use in Canada'; 'we "
            "suggest that the role of this regimen for TPT in Canada is very limited' (paraphrase: no advantage in "
            "efficacy, safety or completion over isoniazid alone). 'it is essential to rule out active TB disease prior "
            "to starting any TPT regimen' (paraphrase: at minimum a clinical assessment and a chest x-ray; if abnormal, "
            "defer TPT until sputum cultures are negative). Liver (paraphrase): not a formal contraindication; closer "
            "monitoring with previous drug-induced hepatitis, cirrhosis or chronic active hepatitis, hepatitis C, "
            "hepatitis B with abnormal transaminases; ALT and bilirubin after 1 month for all regimens (CBC for "
            "rifamycin regimens), monthly with risk factors; risk rises with age. Interactions (paraphrase): rifamycins "
            "lower levels of antihypertensives, anticoagulants, antifungals, methadone, some immunosuppressants, "
            "hormonal contraceptives and antiretrovirals; 'In the case of oral contraception, an alternative form of "
            "contraception such as a barrier contraceptive' ... 'an intrauterine device should be used during "
            "treatment.' 'the dose of dolutegravir should be doubled when used with rifampin (but not rifapentine).' "
            "(paraphrase) PIs and nevirapine interact significantly; efavirenz no change; involve an HIV specialist. "
            "Pregnancy: 'Isoniazid-based regimens should be avoided until 3 months postpartum in all but exceptional "
            "circumstances'; 'if tuberculosis preventive treatment is given during pregnancy, 4 months of daily "
            "rifampin (4R) is the preferred option' (paraphrase: no published data on rifampin TPT in pregnancy; TPT "
            "generally deferred until after delivery unless reactivation risk is very high). Breastfeeding "
            "(paraphrase): isoniazid and rifampin pass into milk in small amounts, well below infant doses, unlikely to "
            "pose a substantial risk. No pyridoxine statement for 3HR." + VB, 1)
S_CA9 = src("Public Health Agency of Canada, Canadian Tuberculosis Standards, 8th edition (2022), Chapter 9: Pediatric "
            "tuberculosis (modified 2025-03-13); opened in two fetches by vetter B round 16" + URLNOTE, UCA9,
            "Canadian child TPT regimens are 3HP, 4R and 9H; 3HR is mentioned only as used 'in some countries' because "
            "a combination dispersible tablet exists with no age restriction. No 3HR child dose." + VBP, 1)
S_NICE = src("NICE guideline NG33, Tuberculosis (last updated 16 February 2024), PDF; read by vetter B round 16 "
             "(characters 0-100k twice, 100k-197k once; paraphrase only). The 1.2.4.3 under-35 hepatotoxicity clause "
             "was read two different ways and is NOT carried" + URLNOTE + " (vetter B recorded "
             "'nice.org.uk/guidance/ng33/resources/tuberculosis-1837390683589')", UNICE,
             "1.2.4.2: for people under 65 with latent TB who were close contacts of drug-sensitive pulmonary or "
             "laryngeal TB, offer '3 months of isoniazid (with pyridoxine) and rifampicin' or 6 months of isoniazid "
             "(with pyridoxine), including people with HIV. 1.2.4.3: 6 months isoniazid if 'interactions with rifamycins "
             "are a concern' (e.g. HIV, transplant). 1.2.5.1: adults 35 to 65 get drug treatment only if hepatotoxicity "
             "is not a concern. Liver: severe liver disease (Child-Pugh B/C) with a specialist team; non-severe liver "
             "disease, abnormal liver tests, alcohol or drug misuse - caution and close liver monitoring. Latent TB "
             "treated only after assessment for active TB is negative (1.2.1.1, 1.2.3.7). No doses." + VBP, 1)
S_1272 = src("WHO TB Knowledge Sharing Platform, Operational handbook on tuberculosis, Module 1: prevention - TB "
             "preventive treatment, section 6.1 Drug safety and adverse drug reactions (characters 0-100k); opened by "
             "vetter B round 16. Same publisher (WHO) as WHO-PQ" + URLNOTE, U1272,
             "Hepatitis risk factors: 'daily alcohol consumption, underlying liver disease or risk for liver disease', "
             "age over 65, other drugs metabolised by the liver. Isoniazid: 'Treatment need not be interrupted or "
             "changed unless there is anorexia, malaise, vomiting or clinically evident jaundice.' (paraphrase) "
             "protracted vomiting, mental changes or bleeding signal impending acute liver failure - stop the drug. "
             "Hepatitis is 'more likely when rifampicin is combined with isoniazid'; the fetch tool also reported lower "
             "hepatotoxicity with rifampicin and rifampicin-plus-isoniazid regimens than isoniazid alone (both kept). "
             "Pregnancy on 1HP or 3HP: consider 'an alternative TPT regimen such as 3HR'. Boosted PIs and nevirapine not "
             "with rifamycins; dolutegravir 50 mg twice daily with rifampicin; efavirenz no change. Dose tables 5-7 are "
             "images." + VB, 1)
S_2066 = src("WHO TB Knowledge Sharing Platform, Operational handbook Module 5 (children and adolescents), section "
             "3.3.5.1 Implementation considerations; opened by vetter B round 16 (paraphrase only). Same publisher as "
             "WHO-PQ" + URLNOTE, U2066,
             "3HR is better tolerated and more child-friendly than 6H/9H; programmes 'could consider' scaling up 3HR for "
             "children of all ages. Over 25 kg: 3HR using the adult rifampicin/isoniazid FDCs. Under 25 kg: the "
             "dispersible isoniazid 50 mg/rifampicin 75 mg FDC (dose table an image; not carried as a dose). Children "
             "with HIV on lopinavir/ritonavir, dolutegravir or nevirapine: 6H is the most suitable option." + VBP, 1)
S_632 = src("WHO TB Knowledge Sharing Platform, Operational handbook on tuberculosis, Module 1: prevention - TB "
            "preventive treatment, section 3 'Screening for TB and ruling out TB disease before TB preventive "
            "treatment' (tbksp node 632); opened by vetter A round 16 (fetch-tool summary). Same publisher as WHO-PQ",
            U632,
            "'exclusion of TB disease before initiating TPT is a critical step'; TPT given to a person with TB disease "
            "'can delay resolution of disease and lead to emergence of drug resistance'. Adults and adolescents with HIV "
            "(10 and over): 'any one of cough, fever, night sweats or weight loss'. Child close contacts under 15: 'any "
            "one of cough, fever or poor weight gain'. Children with HIV under 10: 'cough, fever, weight loss or lack of "
            "weight gain and reduced playfulness'. Infants and children with HIV: 'any one of current cough, fever, poor "
            "weight gain or close contact with someone with TB'. HIV-negative adults: 'any TB symptom' (none listed). 'A "
            "positive symptom screen or screening test (CXR, CRP or mWRD) should always be followed by a confirmatory "
            "diagnostic test.' 'Symptom screening without the addition of CXR should nevertheless be acceptable.'" + VA, 1)

# ---------------------------------------------------------------- shared texts
CONF_OLD = "Has active TB disease been ruled out? If yes, call again with 'active TB ruled out' in the indication."
CONF_NEW = ("Has active TB disease been ruled out? If yes, call again with 'TB prevention, active TB ruled out' in the "
            "indication (or with indication set to the entry id). Do not add this phrase for anyone being treated for "
            "TB disease.")
CONF_WHO_OLD = ("WHO TPT handbook: 'TB disease should be excluded with all available tools before TPT is initiated' and "
                "TPT is started 'once TB disease has been reliably ruled out according to a national protocol'.")
CONF_WHO_NEW = ("WHO TPT handbook 5.6: 'TB disease should be excluded with all available tools before TPT is initiated' "
                "and (5.7.1) TPT is started 'once TB disease has been reliably ruled out according to a national "
                "protocol'.")
CONF_ADD = (" Canadian TB Standards 2022: 'it is essential to rule out active TB disease prior to starting any TPT "
            "regimen' (at minimum a clinical assessment and chest x-ray; if abnormal, defer until sputum cultures are "
            "negative - paraphrase). NICE NG33: treat latent TB only after assessment for active TB is negative "
            "(paraphrase).")

CI_PAST = ("Past drug-induced liver disease (WHO-PQ 4.3, paraphrase - vetter A did not see this item as a quote), or "
           "'previous severe adverse reactions such as drug fever, chills or arthritis with isoniazid' (TB068 4.3; "
           "vetter A round 16, shortened by the fetch tool).")
CI_COADMIN = ("Taking 'voriconazole', 'HIV protease inhibitors', 'nevirapine, rilpivirine, doravirine and etravirine', "
              "'direct-acting antivirals for hepatitis C' or 'lurasidone' (TB068 4.3 co-administration items as read by "
              "vetter A round 16; TB085 lists the same items, paraphrase). WHO TPT handbook: 'Rifampicin or rifapentine "
              "TPT regimens should not be co-administered with protease inhibitors or nevirapine.'")
CI_ACTIVE = ("Active TB disease not ruled out: this is not a treatment for active TB (confirm question; WHO TPT handbook "
             "5.6 'TB disease should be excluded with all available tools before TPT is initiated'; CDC 'acquired drug "
             "resistance if TB disease is not adequately excluded'; Canadian TB Standards 2022 'it is essential to rule "
             "out active TB disease prior to starting any TPT regimen' (clinical assessment and chest x-ray at minimum - "
             "paraphrase); NICE NG33: only after assessment for active TB is negative (paraphrase)).")
CI_PREG = ("Pregnancy and first 3 months after delivery (Canadian TB Standards 2022: 'Isoniazid-based regimens should be "
           "avoided until 3 months postpartum in all but exceptional circumstances'; 'if tuberculosis preventive "
           "treatment is given during pregnancy, 4 months of daily rifampin (4R) is the preferred option'; TPT generally "
           "deferred until after delivery unless reactivation risk is very high - paraphrase). inference: applies to "
           "3HR because it contains isoniazid (Canada names isoniazid-based regimens generally; vetter B R4). WHO-PQ and "
           "the WHO TPT handbook allow use in pregnancy (see warnings) - WHO and Canada differ, same use; Canada is "
           "stricter; both kept. 4R is not in the dose table (GAP).")

W_LIVER = ("Liver: 'Rifampicin and isoniazid may both cause hepatotoxicity' (TB068 4.4); TB085 4.4: 'should be avoided in "
           "patients with existing hepatic impairment (ALT> 3 x ULN)' 'due to the risk of liver toxicity' (where "
           "possible); TB068 4.4: 'hepatic enzymes (specifically AST and ALT) should be measured when feasible before "
           "patients start therapy'; TB068 4.2: patients with hepatic impairment 'should be closely observed for signs "
           "of toxicity' (vetter A round 16). CDC: 'hepatotoxicity risk might be greater with the two drugs given "
           "together than with either drug given alone'.")
W_LIVER2 = ("Liver risk and monitoring: WHO TPT handbook 6.1: hepatitis risk higher with daily alcohol, underlying liver "
            "disease, age over 65, other liver-metabolised drugs; hepatitis 'more likely when rifampicin is combined "
            "with isoniazid'. Canadian TB Standards: check ALT and bilirubin after 1 month (and CBC for rifamycin "
            "regimens); monthly if risk factors (previous drug-induced hepatitis, cirrhosis/chronic active hepatitis, "
            "hepatitis C, hepatitis B with abnormal transaminases) (paraphrase). NICE NG33: severe liver disease "
            "(Child-Pugh B or C) - specialist team; non-severe liver disease, abnormal liver tests, alcohol or drug "
            "misuse - caution and close liver monitoring (paraphrase). (vetter B round 16)")
W_ADULT_ADD = (" Canadian TB Standards 2022 (Ch. 6): 3HR is among regimens 'not recommended for general use in Canada'; "
               "'the role of this regimen for TPT in Canada is very limited' (no advantage over isoniazid alone - "
               "paraphrase). Ch. 9: Canadian child regimens are 3HP, 4R, 9H; 3HR used 'in some countries'. NICE NG33 "
               "1.2.4.2: 3 months isoniazid (with pyridoxine) and rifampicin is an option for people under 65 who were "
               "close contacts of drug-sensitive pulmonary/laryngeal TB, including HIV; 6 months isoniazid if rifamycin "
               "interactions are a concern (HIV, transplant); adults 35-65 only if hepatotoxicity is not a concern "
               "(paraphrase). All kept, none ranked.")
W_CHILD_ADD = (" WHO Module 5 (3.3.5.1): over 25 kg, 3HR uses the adult rifampicin/isoniazid FDCs (paraphrase, vetter B "
               "round 16; same publisher as WHO-PQ).")
W_PYR_ADD = " TB085 4.4 (paraphrase, vetter A round 16): at-risk individuals should receive preventive pyridoxine."
W_CONTRA_ADD = (" WHO-PQ 4.5: 'Ethinylestradiol AUC ↓ 66%' and 'Norethindrone AUC ↓ 51%'; barrier or other non-hormonal "
                "contraception should be used (vetter A round 16). Canadian TB Standards: use a barrier method or an "
                "intrauterine device during treatment.")
W_HIV_ADD = (" Canadian TB Standards: dolutegravir dose 'should be doubled when used with rifampin'; efavirenz no change; "
             "PIs and nevirapine significant interactions; involve an HIV specialist (paraphrase). WHO Module 5: children "
             "with HIV on lopinavir/ritonavir, dolutegravir or nevirapine - 6H most suitable (paraphrase).")
W_PREG = ("Pregnancy: TB068 4.6 'Isoniazid and rifampicin cross the placenta but are not considered to pose any "
          "additional risks to the patient or fetus.' TB068 and TB085 4.6 'This medicine may be used during pregnancy, "
          "including for prophylaxis.' (TB068 credit: vetter A round 16.) WHO TPT handbook: 'Rifampicin is generally "
          "considered safe for use during pregnancy, and no dose adjustment is necessary.' WHO TPT handbook 6.1: in "
          "pregnancy on 1HP/3HP consider 'an alternative TPT regimen such as 3HR'. CDC 2020 prints no pregnancy "
          "statement. Canadian TB Standards 2022: 'Isoniazid-based regimens should be avoided until 3 months postpartum "
          "in all but exceptional circumstances'; 4R preferred if TPT is given in pregnancy (inference: applies to 3HR, "
          "which contains isoniazid). WHO and Canada differ (same use); Canada is stricter; both kept.")
W_BF_ADD = (" Both sheets 4.6: 'Concentrations in breast milk are too low to be relied upon for adequate tuberculosis "
            "prophylaxis or therapy for nursing infants' (a breastfed infant is not protected through the milk); TB068: "
            "'Rifampicin may result in discoloration of the milk.' (vetter A round 16). Canadian TB Standards: isoniazid "
            "and rifampin pass into milk in small amounts, well below infant doses, unlikely to pose a substantial risk "
            "(paraphrase).")
W_INTER_ADD = (" Canadian TB Standards: rifamycins lower levels of antihypertensives, anticoagulants, antifungals, "
               "methadone, some immunosuppressants, hormonal contraceptives, antiretrovirals (paraphrase).")

H_SCREEN = ("Possible active TB - do not start prevention; get help (active TB needs the treatment regimen). WHO TPT "
            "handbook section 3: 'exclusion of TB disease before initiating TPT is a critical step'; TPT given to a "
            "person with TB disease 'can delay resolution of disease and lead to emergence of drug resistance'. Symptom "
            "screens, each for its group: adults and adolescents with HIV aged 10 and over 'any one of cough, fever, "
            "night sweats or weight loss'; child close contacts under 15 'any one of cough, fever or poor weight gain'; "
            "children with HIV under 10 'cough, fever, weight loss or lack of weight gain and reduced playfulness'; "
            "infants and children with HIV 'any one of current cough, fever, poor weight gain or close contact with "
            "someone with TB'.")
H_SCREEN2 = ("HIV-negative adults: WHO says only 'any TB symptom' - inference: use the four-symptom list (cough, fever, "
             "night sweats, weight loss) for them (rests on 'any TB symptom' plus the WHO four-symptom list; vetter A "
             "round 16). 'A positive symptom screen or screening test (CXR, CRP or mWRD) should always be followed by a "
             "confirmatory diagnostic test.' WHO: 'Symptom screening without the addition of CXR should nevertheless be "
             "acceptable'; Canada: clinical assessment and chest x-ray at minimum (paraphrase). Stop prevention and get "
             "help if symptoms appear during the course (writer adaptation).")
H_LIVER = ("Liver: WHO TPT handbook 6.1 'Treatment need not be interrupted or changed unless there is anorexia, malaise, "
           "vomiting or clinically evident jaundice'; protracted vomiting, mental changes or bleeding mean impending liver "
           "failure, so stop the drug (paraphrase). Yellow skin or eyes, dark urine, vomiting or abdominal pain: possible "
           "liver damage - stop and get help (writer adaptation, as on the live HR entries).")

DIS_ADULT = ("Adults (same use): WHO TPT handbook says '3HP may be the preferred option' for adults (3HR hepatotoxicity "
             "'expected to be as high as with 6H or 9H'); CDC lists 3HR as Preferred; Canadian TB Standards 2022: 3HR "
             "'not recommended for general use in Canada', role 'very limited'; NICE NG33: 3 months isoniazid (with "
             "pyridoxine) and rifampicin is an option for close contacts under 65 (paraphrase). All kept, none ranked.")
DIS_BANDS = ("CDC 2020 and Canadian TB Standards 2022 (independent, agree) give adult mg/kg with maxima; WHO-PQ gives fixed "
             "band doses. A per-kg comparison needs arithmetic and is not computed here (no doses by inference); "
             "differences can run either way by age and weight. Both shown, not ranked (vetter B R3; vetter A C8: dose "
             "against dose, no ceiling crossed below 65 kg).")
DIS_PREG = ("Pregnancy (same use): WHO-PQ TB068/TB085 'may be used during pregnancy, including for prophylaxis' and the "
            "WHO TPT handbook (rifampicin 'generally considered safe'; 3HR an alternative to 1HP/3HP in pregnancy) allow "
            "it; Canadian TB Standards 2022 say isoniazid-based regimens 'should be avoided until 3 months postpartum in "
            "all but exceptional circumstances' and prefer 4R (inference: applies to 3HR). Canada is stricter; "
            "avoid_in_pregnancy set; the dose is still shown with a pregnancy warning; every view kept (vetter B R4).")
DIS_RULEOUT = ("Ruling out active TB (same use, no number): Canada - at minimum a clinical assessment and chest x-ray "
               "(paraphrase); WHO - 'all available tools', and 'Symptom screening without the addition of CXR should "
               "nevertheless be acceptable'; NICE - assessment for active TB negative (paraphrase). Canada is stricter; "
               "all kept (merger note round 16; owner-policy question raised by vetter B for a homestead with no x-ray).")

CDC_ALT_LABEL = "CDC/NTCA 2020 and Canadian TB Standards 2022 (adults): 3HR mg/kg doses (separate drugs)"
CDC_ALT_QADD = (" Canadian TB Standards 2022 Ch. 6 Table 1, 3HR: 'Isoniazid: 5mg/kg Maximum: 300 mg Rifampin: 10mg/kg "
                "Maximum: 600 mg'; '3 months (90 doses)' (adults; vetter B round 16). Children's figures are CDC-only.")

FN_A = ("Vetter A round 16 (2026-12-24): TB068 and TB085 4.1–4.6 re-read in two fetches each; prevention sentence, all "
        "five rows, no age limit, no active-TB exclusion printed: confirmed. CDC Table 4 3HR re-read: confirmed. WHO TPT "
        "handbook 5.6 sentence confirmed.")
FN_B = ("Vetter B round 16 (2026-12-24): Canadian TB Standards 2022 Ch. 6 Table 1 agrees exactly with CDC 2020 on adult "
        "3HR mg/kg and maxima (two independent Tier 1 sources for the adult mg/kg figures); no source outside WHO prints "
        "tablet counts or weight bands, so Provisional stands. Indication wording changed so all 4 confirm keywords are "
        "reachable (change 1); avoid_in_pregnancy set (R4).")
FN_MERGE = ("Round 16 merge (2026-12-24): confirm_condition now carries requires_any_word (a prevention word must be in "
            "the indication) and excluded_if_any_word (a treatment word drops this entry from matching), and the "
            "calculator's negation guard refuses negated or doubtful confirmations (calc_safety.py, lead safety fixes "
            "i/ii). The confirm question names 'TB prevention, active TB ruled out' so the reply carries both a "
            "prevention word and the keyword (merger wording, not a sourced fact).")
PREV_WORDS = ["prevention", "preventive", "preventative", "prophylaxis", "prophylactic", "tpt", "latent"]
TREAT_WORDS = ["treat", "treatment", "treating", "treated", "continuation", "intensive"]


# ---------------------------------------------------------------- helpers (round 11 pattern)
def ent(entries, i):
    return next(e for e in entries if e["id"] == i)


def idx(lst, starts):
    i = [n for n, x in enumerate(lst) if x.startswith(starts)]
    assert len(i) == 1, (starts, i)
    return i[0]


def replace_item(lst, starts, new):
    lst[idx(lst, starts)] = new


def append_item(lst, starts, extra):
    i = idx(lst, starts)
    lst[i] = lst[i].rstrip() + extra


def add_source(e, s):
    assert s["url"] not in {x["url"] for x in e["sources"]}, (e["id"], s["url"])
    e["sources"].append(copy.deepcopy(s))


def sub_once(s, old, new):
    assert s.count(old) == 1, (old[:60], s.count(old))
    return s.replace(old, new)


def source_by(e, url):
    s = [x for x in e["sources"] if x["url"] == url]
    assert len(s) == 1, (e["id"], url)
    return s[0]


def fix_common(e):
    # B change 1: indication wording
    e["indication"] = sub_once(e["indication"], "only once active TB ruled out)",
                               "only once active TB disease ruled out or excluded)")
    # confirm question: B1 (entry id), A C7 (not for TB disease; section labels), B2 (Canada, NICE)
    cc = e["confirm_condition"]
    q = sub_once(cc["question"], CONF_OLD, CONF_NEW)
    q = sub_once(q, CONF_WHO_OLD, CONF_WHO_NEW)
    q = sub_once(q, "(The WHO-PQ product sheets TB068/TB085 do not print this.)",
                 "(The WHO-PQ product sheets TB068/TB085 do not print this.)" + CONF_ADD)
    cc["question"] = q
    cc["requires_any_word"] = list(PREV_WORDS)
    cc["excluded_if_any_word"] = list(TREAT_WORDS)
    # contraindications
    ci = e["contraindications"]
    replace_item(ci, "Past drug-induced liver disease", CI_PAST)
    replace_item(ci, "Taking voriconazole", CI_COADMIN)
    replace_item(ci, "Active TB disease not ruled out", CI_ACTIVE)
    ci.append(CI_PREG)
    e["avoid_in_pregnancy"] = True
    # warnings
    w = e["warnings"]
    replace_item(w, "Liver: 'Rifampicin and isoniazid", W_LIVER)
    w.insert(idx(w, "Liver: 'Rifampicin and isoniazid") + 1, W_LIVER2)
    a = idx(w, "Adults (WHO TPT handbook)")
    w[a] = sub_once(w[a], "'Very low (HIV negative)' evidence", "'Very low (HIV negative)', 'low (HIV positive)' evidence")
    w[a] = w[a] + W_ADULT_ADD
    append_item(w, "Children (WHO TPT handbook)", W_CHILD_ADD)
    append_item(w, "Nerve damage:", W_PYR_ADD)
    append_item(w, "Contraception:", W_CONTRA_ADD)
    append_item(w, "HIV medicines", W_HIV_ADD)
    replace_item(w, "Pregnancy: TB068 4.6", W_PREG)
    append_item(w, "Breastfeeding:", W_BF_ADD)
    append_item(w, "Other rifampicin interactions", W_INTER_ADD)
    # seek_help: A C6, B4
    h = e["seek_help"]
    i = idx(h, "Cough for weeks")
    h[i:i + 1] = [H_SCREEN, H_SCREEN2]
    replace_item(h, "Yellow skin or eyes", H_LIVER)
    # disagreements
    d = e["disagreements"]
    replace_item(d, "Adults (same use)", DIS_ADULT)
    d.append(DIS_BANDS)
    d.append(DIS_PREG)
    d.append(DIS_RULEOUT)
    # sources
    s = source_by(e, UTPT)
    s["source"] = sub_once(s["source"], "section 5.1 Recommended TPT regimens",
                           "section 5.1 Recommended TPT regimens (vetter A round 16: the 'excluded with all available "
                           "tools' sentence is in section 5.6 and the 'national protocol' sentence in section 5.7.1)")
    s = source_by(e, U68)
    s["quote"] = sub_once(s["quote"], "also indicated for prevention of TB in persons at risk (paraphrase)",
                          "'It is also indicated for the prevention of tuberculosis in persons at risk.' (quote; vetter "
                          "A round 16)")
    s["quote"] += (" || Vetter A round 16 re-read: 4.3 'previous severe adverse reactions such as drug fever, chills or "
                   "arthritis with isoniazid' (shortened); co-administration 'voriconazole', 'HIV protease inhibitors', "
                   "'nevirapine, rilpivirine, doravirine and etravirine', 'direct-acting antivirals for hepatitis C', "
                   "'lurasidone'; 4.4 'hepatic enzymes (specifically AST and ALT) should be measured when feasible before "
                   "patients start therapy'; 4.2 hepatic impairment 'should be closely observed for signs of toxicity'; "
                   "4.5 'Ethinylestradiol AUC ↓ 66%', 'Norethindrone AUC ↓ 51%'; 4.6 'This medicine may be used during "
                   "pregnancy, including for prophylaxis.'; 'Concentrations in breast milk are too low to be relied upon "
                   "for adequate tuberculosis prophylaxis or therapy for nursing infants.'; 'Rifampicin may result in "
                   "discoloration of the milk.'" + VA)
    s = source_by(e, U85)
    s["quote"] += (" || Vetter A round 16 re-read: 4.4 'should be avoided in patients with existing hepatic impairment "
                   "(ALT> 3 x ULN)' 'due to the risk of liver toxicity'; (paraphrase) at-risk individuals should receive "
                   "preventive pyridoxine; 4.5 'Ethinylestradiol AUC ↓ 66%', 'Norethindrone AUC ↓ 51%'; 4.6 "
                   "'Concentrations in breast milk are too low to be relied upon for adequate tuberculosis prophylaxis "
                   "or therapy for nursing infants.'" + VA)
    s = source_by(e, UCDC)
    s["quote"] += " || Vetter A round 16 re-read: Table 3 evidence grade also 'low' for HIV-positive persons." + VA
    for x in (S_632, S_CA6, S_CA9, S_NICE, S_1272, S_2066):
        add_source(e, x)
    # CDC alternative: B6 label + Canada cell; A C8: no 4R footnote
    cdc = [x for x in e["alternative_doses"] if x["label"].startswith("CDC/NTCA 2020")]
    assert len(cdc) == 1
    cdc[0]["label"] = CDC_ALT_LABEL
    cdc[0]["quote"] += CDC_ALT_QADD
    assert "20–30" not in cdc[0]["quote"] and "20-30" not in cdc[0]["fixed_dose"], "4R footnote leaked"
    e["field_notes"] += [FN_A, FN_B, FN_MERGE]


def fix_35to64(e):
    replace_item(e["warnings"], "35 to under 65 kg: the WHO-PQ daily dose",
                 "35 to under 65 kg: the WHO-PQ daily dose (300 mg/600 mg) equals the CDC 2020 and Canadian TB "
                 "Standards 2022 maxima (isoniazid 300 mg, rifampin 600 mg). (drafter round 16, Canada added by "
                 "vetter B; comparison of printed numbers only)")


MAIN_65 = ("65 kg and over: STRICTER figure (CDC/NTCA 2020 Table 4 and Canadian TB Standards 2022 Table 1, two independent "
           "sources, same use and same daily quantity): isoniazid 300 mg + rifampicin (rifampin) 600 mg once daily for 3 "
           "months, 90 doses (adult 'Isoniazid: 5 mg/kg; 300 mg maximum', 'Rifampin: 10 mg/kg; 600 mg maximum'; vetter "
           "arithmetic that 5 mg/kg and 10 mg/kg reach these maximums at 65 kg and over). No HR 75/150 tablet count is "
           "printed for this figure and none is written here (lead ruling round 16; owner policy question pending). "
           "WHO-PQ TB068/TB085 print 5 tablets (isoniazid/rifampicin 375 mg/750 mg a day) for this band - shown as the "
           "alternative; it is above both maxima.")
W65 = ("65 kg and over: main dose is the STRICTER CDC 2020 / Canadian TB Standards 2022 figure (isoniazid 300 mg, "
       "rifampin 600 mg a day, the printed maxima). The WHO-PQ band dose (375 mg isoniazid / 750 mg rifampicin a day, 5 "
       "tablets) is ABOVE both maxima and is shown as a labelled alternative. Both shown. (lead ruling round 16, both "
       "vetters)")
DIS65 = ("65 kg and over (same use, same quantity: daily mg): WHO-PQ prints '65 kg and over' | '375 mg/750 mg' | '5'; CDC "
         "2020 maxima are isoniazid '300 mg maximum' and rifampin '600 mg maximum' (adults and children), and Canadian TB "
         "Standards 2022 Table 1 agrees ('Maximum: 300 mg', 'Maximum: 600 mg'). Ruling (vetters A and B, lead round 16): a "
         "printed daily maximum caps the same daily quantity, so the stricter CDC/Canada figure is the main dose, in "
         "printed mg only; WHO-PQ 5 tablets is a fully sourced alternative. Nothing dropped.")
ALT_WHO65 = {
    "label": ("WHO-PQ TB068/TB085 4.2: 5 HR 75/150 tablets (375 mg/750 mg), printed band dose (above the CDC/Canada "
              "maximums)"),
    "when": ("65 kg and over, 3HR TB prevention, HR 75/150 FDC (WHO-PQ product sheet; above the CDC/Canada maxima)"),
    "dose_mg_per_kg": None, "frequency": "once daily", "max_single_dose_mg": None, "max_daily_mg": None,
    "max_daily_mg_per_kg": None,
    "duration": None,  # filled from the entry
    "fixed_dose": ("5 tablets of isoniazid 75 mg/rifampicin 150 mg once daily, taken alone, for 3 months (daily dose "
                   "375 mg/750 mg)"),
    "source_url": U68,
    "quote": ("TB068 and TB085 4.2: 'For prevention of tuberculosis in persons considered at risk, [trade name] is taken "
              "alone once daily for 3 months.' 'Doses are the same as those for treatment, above.' '65 kg and over' | "
              "'375 mg/750 mg' | '5' (both sheets; confirmed cell for cell by vetters A and B round 16)."),
    "min_age_years": None, "max_age_years": None, "min_weight_kg": 65, "max_weight_kg": None,
    "covers_outside_main": False,
}


def fix_65(e):
    e["fixed_dose"] = MAIN_65
    replace_item(e["warnings"], "65 kg and over: the WHO-PQ dose here", W65)
    replace_item(e["disagreements"], "65 kg and over (same use, same quantity", DIS65)
    alt = copy.deepcopy(ALT_WHO65)
    alt["duration"] = e["duration"]
    e["alternative_doses"].insert(0, alt)
    e["field_notes"].append("Vetter A M1-M3 / vetter B R1-R2 applied: main is CDC/Canada 300/600 mg (stricter, same "
                            "use, same quantity); WHO-PQ 5 tablets moved to alternative_doses[0]; no tablet equivalent "
                            "of 300/600 mg written (arithmetic, not printed). The CDC/Canada alternative is kept (it "
                            "carries the CDC child mg/kg row; owner rule: never drop a sourced figure).")
    assert "4 tablets" not in e["fixed_dose"]


def build():
    entries = copy.deepcopy(json.load(open(STAGED, encoding="utf-8")))
    assert len(entries) == 4
    for e in entries:
        fix_common(e)
    fix_35to64(ent(entries, "hr_fdc_tb_prevention_3hr_35to64kg"))
    fix_65(ent(entries, "hr_fdc_tb_prevention_3hr_65kg"))
    for e in entries:
        assert e["status"] == "Provisional"
        e["field_notes"].append("Merged round 16 (2026-12-24) after vetter A (MED_VET_16_A.md) and vetter B "
                                "(MED_VET_16_B.md); FIX items and lead rulings applied in round16_merge.py.")
    open(FINAL, "w", encoding="utf-8").write(json.dumps(entries, indent=2, ensure_ascii=False) + "\n")
    return entries


def validate(entries, live):
    sys.path.insert(0, os.path.join(HERE, "..", ".."))
    from homestead_tools.test_structure import validate as v
    t = copy.deepcopy(live)
    t["entries"] = t["entries"] + entries
    return v(t)


CC_DOC = ("confirm_condition: {keywords, question, optional requires_any_word, optional excluded_if_any_word}. The "
          "calculator returns a 'confirm' question unless the indication names the entry id or contains a keyword "
          "(added 2026-12-23). A keyword does not count when the indication negates or doubts it (not, no as an "
          "answer, unsure, unknown, '?' and similar; added 2026-12-24). requires_any_word: a keyword counts only if one "
          "of these whole words is also in the indication. excluded_if_any_word: if one of these whole words is in the "
          "indication (other than the entry id), the entry never matches (added 2026-12-24, round 16).")


def merge():
    live = json.load(open(LIVEP, encoding="utf-8"))
    new = json.load(open(FINAL, encoding="utf-8"))
    ids = {e["id"] for e in live["entries"]}
    for e in new:
        assert e["id"] not in ids, e["id"]
    assert len({e["id"] for e in new}) == len(new)
    before = len(live["entries"])
    live["entries"] += new
    live["field_notes"]["confirm_condition"] = CC_DOC
    live["merge_log"].append({"date": D, "by": "lead", "change":
        "merged round 16 (4 entries: 3HR TB prevention with HR 75/150, bands 25-<30, 30-<35, 35-<65, 65+ kg) after med "
        "vet A and B (MED_VET_16_A.md, MED_VET_16_B.md); all FIX items applied in staging/round16_merge.py -> "
        "round16_final.json. Lead rulings: 65 kg+ main = CDC/Canada stricter 300/600 mg in printed mg only, WHO-PQ 5 "
        "tablets a labelled alternative, no tablet equivalent (owner policy pending); other bands WHO-PQ main, CDC/Canada "
        "unranked; avoid_in_pregnancy set (Canada stricter); all Provisional. Calculator: treatment words never match "
        "these prevention entries, a prevention word is required to confirm, and a negation guard applies to every "
        "gated entry. %d -> %d entries." % (before, len(live["entries"]))})
    errs = validate([], live)
    assert not errs, errs[:10]
    open(LIVEP, "w", encoding="utf-8").write(json.dumps(live, indent=2, ensure_ascii=False) + "\n")
    print(before, "->", len(live["entries"]))


def grid():
    """Calculator grid on the LIVE table (both vetters' grids + lead safety cases). Prints a compact log."""
    sys.path.insert(0, os.path.join(HERE, "..", ".."))
    from homestead_tools.calc_safety import drug_dose
    HR = "HR fixed-dose combination"
    OK = "TB prevention, active TB ruled out"

    def short(r):
        if "confirm" in r:
            return "CONFIRM " + ",".join(c["id"].replace("hr_fdc_tb_prevention_3hr_", "") for c in r["confirm"])
        if "choose" in r:
            return "CHOOSE " + " | ".join(u["use"][:40] for u in r["choose"])
        if "error" in r and "fixed_dose" not in r and "doses" not in r:
            return "ERROR %s: %s" % (r.get("id"), r["error"][:110])
        alts = ["%s applies=%s" % (d["label"][:34], d["applies"]) for d in r.get("other_doses", [])]
        out = "DOSE %s: %s" % (r.get("id"), (r.get("fixed_dose") or "")[:90])
        if r.get("pregnancy_warning"):
            out += " [PREGNANCY WARNING; cautions %d]" % len(r.get("pregnancy_cautions") or [])
        return out + ("  alts: " + "; ".join(alts) if alts else "")

    n = 0
    print("Round 16 merge calculator grid on the live table (merger, %s)" % D)
    print("\n== Band edges, indication %r" % OK)
    for age in (15, 20, 40):
        for w in (24.99, 25, 29.99, 30, 34.99, 35, 64.99, 65, 80):
            n += 1
            print("age %-3s %6s kg  %s" % (age, w, short(drug_dose(HR, age, w, indication=OK))))
    print("\n== Pregnant flag")
    for w in (28, 32, 60, 70):
        n += 1
        print("preg %5s kg  %s" % (w, short(drug_dose(HR, 30, w, indication=OK, pregnant=True))))
    n += 1
    print("preg, no keyword: %s" % short(drug_dose(HR, 30, 60, indication="TB prevention", pregnant=True)))
    print("\n== Confirm phrasings (age 40, 50 kg)")
    phr = ["TB prevention", "latent TB infection", "3HR", "prevention", "preventive therapy", "hr_fdc_tb_prevention_3hr",
           OK, "TB prevention, TB disease ruled out", "TB prevention, active TB excluded",
           "TB prevention, TB disease excluded", "latent TB, TB disease excluded", "TPT, active TB ruled out",
           "TB preventive treatment, active TB ruled out", "TB prevention active TB ruled out",
           "hr_fdc_tb_prevention_3hr_35to64kg",
           "active TB ruled out", "tuberculosis active TB ruled out", "active TB", "TB disease",
           "TB prevention, active TB not ruled out", "TB prevention, TB disease not excluded",
           "TB prevention active TB ruled out? no", "TB prevention, active TB ruled out: no",
           "TB prevention, active TB ruled out - no", "TB prevention, active TB ruled out (no)",
           "no, TB prevention, active TB ruled out", "TB prevention, active TB ruled out, no",
           "TB prevention, active TB ruled out?", "TB prevention, active TB ruled out unsure",
           "TB prevention, active TB ruled out unknown", "TB prevention if active TB ruled out",
           "TB prevention, active TB hasn't been ruled out", "TB prevention, active TB isnt ruled out"]
    for ind in phr:
        n += 1
        print("%-50r %s" % (ind, short(drug_dose(HR, 40, 50, indication=ind))))
    print("\n== Generic TB / treatment calls (age 40; 27, 50, 70 kg)")
    gen = [None, "tuberculosis", "TB", "tuberculosis treatment", "TB treatment", "TB treatment active TB ruled out",
           "TB disease treatment, active TB ruled out", "treat TB, TB disease excluded",
           "TB prevention continuation active TB ruled out", "intensive TB prevention active TB ruled out",
           "tuberculosis continuation phase", "tuberculosis continuation phase fixed-dose combination"]
    for ind in gen:
        for w in (27, 50, 70):
            n += 1
            print("%-52r %4s kg  %s" % (ind, w, short(drug_dose(HR, 40, w, indication=ind))))
    print("\n== Other names (age 40, 50 kg)")
    for nm in ("RH", "2FDC", "isoniazid-rifampicin", "Isoniazid", "Rifampicin"):
        n += 1
        print("%-22s %s" % (nm, short(drug_dose(nm, 40, 50, indication=OK))))
    print("\n== Use string copied from a 'choose' reply (known gap, reported to lead)")
    ch = drug_dose(HR, 40, 50, indication="tuberculosis")
    use = [u["use"] for u in ch["choose"] if u["use"].startswith("TB prevention")][0]
    n += 1
    print("%r\n   -> %s" % (use, short(drug_dose(HR, 40, 50, indication=use))))
    print("\n== Full 65 kg result (age 40, 70 kg)")
    r = drug_dose(HR, 40, 70, indication=OK)
    print(json.dumps({k: r.get(k) for k in ("id", "fixed_dose", "duration", "status", "status_note")}, indent=1,
                     ensure_ascii=False))
    for d in r["other_doses"]:
        print(" alt:", d["label"], "| applies:", d["applies"], "|", (d.get("fixed_dose") or "")[:120])
    print("\nTOTAL grid calls:", n + 1)


if __name__ == "__main__":
    if "--grid" in sys.argv:
        grid()
    elif "--merge" in sys.argv:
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
