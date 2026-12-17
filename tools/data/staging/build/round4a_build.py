"""Builds tools/data/staging/round4a.json (medicine round 4a draft). Writer 2026-12-17."""
import json

D = "2026-12-17"
OUT = "/home/claude/homesteadai/tools/data/staging/round4a.json"

# ---------------------------------------------------------------- source urls (all fetched 2026-12-17)
U = dict(
    oxy="https://medicalguidelines.msf.org/en/viewport/EssDr/english/oxytocin-injectable-16683014.html",
    whopph="https://cdn.who.int/media/docs/default-source/integrated-health-services-%28ihs%29/csy/pph-quick-card.pdf",
    txa="https://medicalguidelines.msf.org/en/viewport/EssDr/english/tranexamic-acid-injectable-39846220.html",
    ggc="https://clinicalguidelines.scot.nhs.uk/nhsggc-guidelines/nhsggc-guidelines/cardiac/tranexamic-acid-in-paediatric-surgery-and-trauma/",
    sickkids="https://pmc.ncbi.nlm.nih.gov/articles/PMC4095612/table/T2",
    vitk="https://medicalguidelines.msf.org/en/viewport/EssDr/english/phytomenadione-vitamin-k1-injectable-16683058.html",
    cps="https://cps.ca/documents/position/vitamin-k-prophylaxis-in-newborns",
    g50="https://medicalguidelines.msf.org/en/viewport/EssDr/english/glucose-50-dextrose-50-injectable-16682746.html",
    g10="https://medicalguidelines.msf.org/en/viewport/EssDr/english/glucose-10-dextrose-10-16688182.html",
    hypo="https://medicalguidelines.msf.org/en/viewport/CG/english/hypoglycaemia-16689019.html",
    onc="https://medicalguidelines.msf.org/en/viewport/ONC/english/10-3-care-of-the-sick-newborn-51418338.html",
    merck="https://www.merckmanuals.com/professional/pediatrics/metabolic-electrolyte-and-toxic-disorders-in-neonates/neonatal-hypoglycemia",
    mg="https://medicalguidelines.msf.org/en/viewport/EssDr/english/magnesium-sulfate-mgso4-injectable-16682893.html",
    nice="https://www.nice.org.uk/guidance/NG133/chapter/Recommendations",
    asa="https://medicalguidelines.msf.org/en/viewport/EssDr/english/acetylsalicylic-acid-aspirin-asa-oral-16684842.html",
    whoca="https://www.who.int/tools/elena/interventions/calcium-pregnancy",
    bjog="https://pmc.ncbi.nlm.nih.gov/articles/PMC4282055",
    whoifa="https://who.int/tools/elena/interventions/daily-iron-pregnancy",
    fefol="https://medicalguidelines.msf.org/en/viewport/EssDr/english/ferrous-salts-folic-acid-oral-16683776.html",
    fe="https://medicalguidelines.msf.org/en/viewport/EssDr/english/ferrous-salts-16683659.html",
    htig="https://medicalguidelines.msf.org/en/viewport/EssDr/english/human-tetanus-immunoglobulin-htig-16688425.html",
    cdctet="https://www.cdc.gov/tetanus/hcp/clinical-guidance/",
    cdctetcare="https://www.cdc.gov/tetanus/hcp/clinical-care/index.html",
    rabv="https://medicalguidelines.msf.org/en/viewport/EssDr/english/rabies-vaccine-16687811.html",
    hrig="https://medicalguidelines.msf.org/en/viewport/EssDr/english/human-rabies-immunoglobulin-hrig-16688380.html",
    rabcg="https://medicalguidelines.msf.org/en/viewport/CG/english/rabies-16689982.html",
    cdcrab="https://www.cdc.gov/rabies/hcp/clinical-care/post-exposure-prophylaxis.html",
    nhscpa="https://www.nhs.uk/medicines/chlorphenamine-including-piriton/how-and-when-to-take-chlorphenamine",
    cpasmpc="https://www.medicines.org.uk/emc/product/14298/smpc",
    lora="https://medicalguidelines.msf.org/en/viewport/EssDr/english/loratadine-oral-35652295.html",
    pred="https://medicalguidelines.msf.org/en/viewport/EssDr/english/prednisolone-and-prednisone-oral-16684491.html",
    hc="https://medicalguidelines.msf.org/en/viewport/EssDr/english/hydrocortisone-injectable-16682791.html",
    rl="https://medicalguidelines.msf.org/en/viewport/EssDr/english/ringer-lactate-16687689.html",
    dehyd="https://medicalguidelines.msf.org/en/viewport/CG/english/dehydration-62194197.html",
    app14="https://medicalguidelines.msf.org/en/viewport/mme/english/appendix-14-plan-rehydration-who-32408338.html",
)

FX = " [fetched excerpt: the fetch tool returns a summary of a stored copy, not raw page text]"


def S(source, key, quote, tier=1):
    return {"source": source, "url": U[key], "quote": quote, "tier": tier, "date": D}


def A(label, when, key, quote, fixed_dose=None, dose_mg_per_kg=None, frequency=None, covers=False,
      min_age=None, max_age=None, min_w=None, max_w=None, max_single=None, max_daily=None,
      max_daily_kg=None, duration=None, doses_per_day=None):
    a = {"label": label, "when": when, "dose_mg_per_kg": dose_mg_per_kg, "frequency": frequency,
         "max_single_dose_mg": max_single, "max_daily_mg": max_daily, "max_daily_mg_per_kg": max_daily_kg,
         "duration": duration, "fixed_dose": fixed_dose, "source_url": U[key], "quote": quote,
         "min_age_years": min_age, "max_age_years": max_age, "min_weight_kg": min_w, "max_weight_kg": max_w,
         "covers_outside_main": covers}
    if doses_per_day is not None:
        a["doses_per_day"] = doses_per_day
    return a


def E(**kw):
    e = {"id": None, "name": None, "alternative_names": [], "route": None, "indication": None,
         "dose_mg_per_kg": None, "frequency": None, "max_single_dose_mg": None, "max_daily_mg": None,
         "max_daily_mg_per_kg": None, "min_age_years": None, "max_age_years": None, "min_weight_kg": None,
         "max_weight_kg": None, "newborn_ok": False, "adult_dose_mg": None, "adult_dose": None,
         "fixed_dose": None, "duration": None, "strengths": [], "contraindications": [], "warnings": [],
         "seek_help": [], "sources": [], "disagreements": [], "status": "Provisional",
         "alternative_doses": [], "field_notes": []}
    for k, v in kw.items():
        assert k in e or k == "doses_per_day", k
        e[k] = v
    return e


POSTPARTUM_ONLY = ("Only for a woman or girl who is giving birth or has just given birth; the sources give no "
                   "age limit and no dose for anyone else (writer note; the calculator cannot refuse other ages "
                   "by itself - see NOTES).")
PREGNANT_ONLY = ("Only for a pregnant woman or girl; the sources give no age limit and no dose for anyone else "
                 "(writer note; the calculator cannot refuse other ages by itself - see NOTES).")

entries = []

# =============================================================== OXYTOCIN
OXY_NAMES = ["Pitocin", "Syntocinon", "oxytocin injection"]
entries.append(E(
    id="oxytocin_pph_prevention", name="oxytocin", alternative_names=OXY_NAMES,
    route="IM or slow IV",
    indication="prevention of heavy bleeding after birth: given right after the baby is born (before or after the placenta)",
    fixed_dose=("5 to 10 IU by IM injection or slow IV injection, once, before or after the placenta is delivered "
                "(MSF, vaginal birth). WHO: 10 IU IM, or IV diluted and given slowly over 1-2 minutes. "
                "Both sources include 10 IU IM. Never as a fast IV push."),
    adult_dose="5 to 10 IU IM or slow IV, once (MSF); 10 IU IM or slow IV (WHO)",
    frequency="once", duration="single dose",
    strengths=["10 IU in 1 ml ampoule (10 IU/ml) (MSF)"],
    contraindications=[POSTPARTUM_ONLY,
                       "Never before the baby is born for this use (prevention is given at/after birth) (writer note).",
                       "Do not give with prostaglandins (misoprostol is a prostaglandin): MSF says give oxytocin only 6 hours after the last prostaglandin dose; the misoprostol entry quotes MSF's 4-hour rule - both shown, see disagreements."],
    warnings=["Units are IU (international units), not mg.",
              "Never by rapid IV injection: risk of low blood pressure with flushing, fast heart rate (MSF).",
              "May cause nausea, vomiting, heart rhythm disorders (MSF).",
              "Storage: refrigerate 2-8 C, do not freeze, protect from light; without a fridge, ampoules below 25 C and protected from light keep up to one month (MSF). Heat-damaged oxytocin may not work."],
    seek_help=["Heavy bleeding after birth is an emergency: get help."],
    sources=[S("MSF Essential Drugs, OXYTOCIN injectable (page undated, (c) 2026)", "oxy",
               "Prevention, vaginal delivery: 5 to 10 IU by slow IV or IM injection, before or after placental delivery. Do not give by rapid IV injection. Ampoules kept below 25 C protected from light may be stored up to one month." + FX),
             S("WHO postpartum haemorrhage quick card ('Updated guidance July 2026', cdn.who.int)", "whopph",
               "Oxytocin 10 IU IV (diluted and administered slowly over 1- 2 minutes) or IM [uterotonic within 1 min of birth]")],
    disagreements=["Same use, overlapping doses: MSF 5-10 IU vs WHO 10 IU. MSF range is main (it contains the lower dose, owner rule 'stricter main'); 10 IU IM is in both.",
                   "Gap after a prostaglandin (misoprostol) before oxytocin: MSF oxytocin page 6 hours; MSF misoprostol page (existing entry) 4 hours. Both shown; the longer wait is stricter."],
    status="Verified",
    alternative_doses=[A("Caesarean section (different situation)", "after cord clamping at a caesarean", "oxy",
                         "Prevention, caesarean section: 10 IU by slow IV injection after cord clamping, then 20 IU in 1 litre of Ringer lactate or 0.9% saline over 2 hours (160 drops/min)." + FX,
                         fixed_dose="10 IU slow IV after cord clamping, then 20 IU in 1 litre Ringer lactate or 0.9% saline over 2 hours (MSF)")],
    field_notes=["Verified: 10 IU IM appears in both MSF (Tier 1) and WHO quick card (Tier 1).",
                 "WHO quick card PDF shows no organisation name on the page itself; hosted on cdn.who.int (approved who.int).",
                 "Age: no source gives an age limit; newborn_ok false refuses under 1 month only (same handling as misoprostol_pph)."],
))

entries.append(E(
    id="oxytocin_pph_treatment", name="oxytocin", alternative_names=OXY_NAMES,
    route="IM or slow IV",
    indication="heavy bleeding after birth (postpartum haemorrhage from a soft uterus): treatment",
    fixed_dose=("Treatment, both sources shown: WHO: 10 IU IV (diluted, slowly over 1-2 minutes) or IM, then 20 IU in "
                "1 litre IV over 4 hours, continued at least 1 hour after bleeding stops. MSF: 5 to 10 IU by slow IV "
                "injection, repeated if needed until the uterus firms, with 20 IU in 1 litre of Ringer lactate or 0.9% "
                "saline over 2 hours. MSF maximum total dose: 60 IU. If there is no IV: WHO allows 10 IU IM; MSF gives no IM treatment dose."),
    adult_dose="10 IU IV or IM, then 20 IU/1 L IV over 4 h (WHO); 5-10 IU slow IV + 20 IU/1 L over 2 h, max 60 IU total (MSF)",
    frequency="first dose once, then by drip; MSF repeats the 5-10 IU injection if needed", duration="according to clinical response; WHO: at least 1 hour after bleeding stops",
    strengths=["10 IU in 1 ml ampoule (10 IU/ml) (MSF)"],
    contraindications=[POSTPARTUM_ONLY,
                       "Do not give with prostaglandins (misoprostol): MSF oxytocin page says wait 6 hours after the last prostaglandin dose (misoprostol entry quotes 4 hours)."],
    warnings=["Units are IU, not mg.",
              "Never by rapid IV injection (MSF).",
              "Do not go over 60 IU in total (MSF).",
              "Treatment needs the other steps too (rub the uterus, empty the bladder, check for tears/placenta) - see the bleeding-after-birth card (writer note).",
              "WHO uses 'IU' and 'units' for the same oxytocin dose on the same card."],
    seek_help=["Heavy bleeding after birth is an emergency: get help.",
               "Bleeding continues after oxytocin: WHO escalation lists misoprostol 800 mcg under the tongue or ergometrine; tranexamic acid is given with the first treatment (see tranexamic_acid_pph)."],
    sources=[S("WHO postpartum haemorrhage quick card ('Updated guidance July 2026', cdn.who.int)", "whopph",
               "Give Oxytocin 10 units IV (diluted and administered slowly over 1- 2 minutes) or IM ... Continue oxytocin at least 1 hour after bleeding stops (20 units in 1 L IV over 4 hrs)"),
             S("MSF Essential Drugs, OXYTOCIN injectable (page undated, (c) 2026)", "oxy",
               "Treatment of postpartum haemorrhage: 20 IU in 1 litre of Ringer lactate or 0.9% saline over 2 hours (160 drops/min); at the same time 5 to 10 IU by slow IV injection, repeated if needed until the uterus retracts. Maximum total dose: 60 IU." + FX)],
    disagreements=["Same use, different drip speed: WHO 20 IU in 1 L over 4 hours vs MSF 20 IU in 1 L over 2 hours. Both shown; WHO (slower) is the stricter for the drip.",
                   "First injection: WHO 10 IU IV or IM vs MSF 5-10 IU slow IV (repeatable). MSF lower end is the stricter; only WHO gives IM for treatment.",
                   "Only MSF gives a total maximum (60 IU)."],
    status="Provisional",
    field_notes=["Provisional: the two Tier 1 sources disagree on the drip speed and on IM use; both shown.",
                 "MSF page gives no IM dose for treatment (fetch summary)."],
))

# =============================================================== TRANEXAMIC ACID
TXA_NAMES = ["TXA", "Cyklokapron", "tranexamic"]
TXA_CI = ["History of blood clots in veins or arteries (thromboembolism), severe kidney failure, or a history of seizures (MSF).",
          "MSF: not for bleeding DURING pregnancy (this entry is after birth / injury only)."]
TXA_W = ["IV only in these sources. Injecting faster than 1 ml per minute can cause stomach upset, low blood pressure, malaise; high doses can cause seizures (MSF).",
         "Reduce the dose in mild to moderate kidney impairment (MSF; no reduced number read - GAP).",
         "Avoid with oestrogens or other drugs that raise clot risk (MSF)."]
entries.append(E(
    id="tranexamic_acid_pph", name="tranexamic acid", alternative_names=TXA_NAMES,
    route="IV",
    indication="heavy bleeding after birth (postpartum haemorrhage): given with oxytocin as soon as heavy bleeding is recognised",
    fixed_dose=("1 g (1000 mg) IV. MSF: over 15 minutes, in the first litre of resuscitation fluid or in 100 ml of 0.9% "
                "sodium chloride, within 3 hours of the birth; second 1 g if bleeding continues 15 minutes after the first "
                "dose or restarts within 24 hours; maximum 2 g. WHO: 1 g IV over 10 minutes in 200 ml crystalloid; repeat "
                "1 g 30 minutes after the first dose."),
    adult_dose="1 g IV (both sources); second 1 g per the rules shown; maximum 2 g (MSF)",
    max_daily_mg=2000, frequency="once; one repeat dose allowed (see the two rules)", duration="1 or 2 doses",
    strengths=[], contraindications=[POSTPARTUM_ONLY] + TXA_CI, warnings=TXA_W,
    seek_help=["Heavy bleeding after birth is an emergency: get help."],
    sources=[S("MSF Essential Drugs, TRANEXAMIC ACID injectable (last updated Sep 2023)", "txa",
               "Postpartum haemorrhage: Adult: 1 g over 15 minutes, in the first litre used for fluid resuscitation or in 100 ml of 0.9% sodium chloride, within 3 hours of delivery. If bleeding persists 15 minutes after the first dose or restarts within 24 hours, a second dose. Maximum total 2 g." + FX),
             S("WHO postpartum haemorrhage quick card ('Updated guidance July 2026', cdn.who.int)", "whopph",
               "Give Tranexamic acid 1g IV over 10 min (in 200ml crystalloid) ... Repeat Tranexamic acid (1g IV over 10 min in 200ml crystalloid) 30 min after 1 dose.")],
    disagreements=["Same use, same 1 g dose; different speed (MSF 15 min vs WHO 10 min - slower MSF is stricter) and different repeat rule (MSF: only if still bleeding after 15 min or bleeding restarts within 24 h; WHO quick card: 30 min after the first dose). Both shown.",
                   "Only MSF states the 3-hour window and the 2 g maximum (WHO card: two 1 g doses)."],
    status="Provisional",
    field_notes=["1 g agreed by MSF and WHO (both Tier 1); Provisional because the repeat rule and the speed differ.",
                 "WHO TXA guideline (NCBI Bookshelf) could not be opened: browser-check page."],
))

entries.append(E(
    id="tranexamic_acid_trauma_child", name="tranexamic acid", alternative_names=TXA_NAMES,
    route="IV",
    indication="major bleeding after injury (trauma): child under 12, within 3 hours of the injury",
    dose_mg_per_kg=[15, 15], max_single_dose_mg=1000, frequency="once (loading dose), then a continuous drip (see fixed_dose)",
    doses_per_day=[1, 1],
    min_age_years=None, max_age_years=11.99, newborn_ok=False,
    fixed_dose=("Loading dose 15 mg/kg (max 1 g) IV over 10 minutes, within 3 hours of the injury, then a drip. "
                "Drip: 2 mg/kg per hour over 8 hours or until bleeding stops (SickKids/RCPCH table; NHS GGC '2 mg/kg/hr'). "
                "MSF: 'a second dose by continuous IV infusion over 8 hours' (amount not read). Under 20 kg MSF dilutes the first dose in 5 ml/kg of 0.9% sodium chloride."),
    duration="loading dose then up to 8 hours", strengths=[],
    contraindications=TXA_CI[:1], warnings=TXA_W + ["Given more than 3 hours after the injury: the sources read give no dose (GAP)."],
    seek_help=["Major bleeding is an emergency: stop the bleeding first (pressure, tourniquet) and get help."],
    sources=[S("MSF Essential Drugs, TRANEXAMIC ACID injectable (last updated Sep 2023)", "txa",
               "Trauma-associated haemorrhage: Child: 15 mg/kg (max. 1 g); Adult: 1 g. First dose over 10 minutes, in 5 ml/kg of 0.9% sodium chloride for children under 20 kg or in 100 ml for children 20 kg and over and adults, within 3 hours of injury; then a second dose by continuous IV infusion over 8 hours." + FX),
             S("NHS Greater Glasgow & Clyde: Tranexamic acid in paediatric surgery and trauma (v2, reviewed 11/10/2022, next review 31/10/2025)", "ggc",
               "15mg/kg tranexamic acid (max 1g) over 10 minutes ... commence 2mg/kg/hr infusion until closure or reduction of risk of haemorrhage", tier=2),
             S("Crit Care 2014;18(4):313, Table 2 'Tranexamic acid dosing in pediatric trauma' (SickKids protocol adapted from RCPCH)", "sickkids",
               "<12 years: 15 mg/kg intravenously over 10 minutes (maximum dose 1 g); 2 mg/kg/hr intravenous infusion over 8 hours or until bleeding stops. >=12 years: adult protocol [loading within 3 hours]" + FX, tier=2)],
    disagreements=["Drip after the loading dose: SickKids/RCPCH and NHS GGC 2 mg/kg/hour (8 hours or until bleeding stops); MSF 'second dose over 8 hours' with no amount read. Shown as read.",
                   "Age line: SickKids '<12 years'; MSF 'child' with no age. 11.99 = under 12 (SickKids)."],
    status="Verified",
    alternative_doses=[],
    field_notes=["Verified for the 15 mg/kg (max 1 g) loading dose: MSF (Tier 1) + NHS GGC (Tier 2) + SickKids table (Tier 2).",
                 "Newborns: no source gives a newborn line -> refused (newborn_ok false).",
                 "doses_per_day [1,1] = the single loading dose; the drip is in fixed_dose text (calculator cannot do mg/kg/hour)."],
))

entries.append(E(
    id="tranexamic_acid_trauma_adult", name="tranexamic acid", alternative_names=TXA_NAMES,
    route="IV",
    indication="major bleeding after injury (trauma): 12 years and over and adults, within 3 hours of the injury",
    min_age_years=12, newborn_ok=False,
    adult_dose_mg=1000, adult_dose="1 g IV over 10 minutes within 3 hours of injury, then 1 g IV over 8 hours",
    fixed_dose=("12 years and over and adults: 1 g IV over 10 minutes (in 100 ml 0.9% sodium chloride, MSF) within 3 hours "
                "of the injury, then 1 g by IV drip over 8 hours (SickKids table; MSF: 'second dose over 8 hours')."),
    max_daily_mg=None, frequency="once, then an 8-hour drip", duration="loading dose then 8 hours",
    contraindications=TXA_CI[:1], warnings=TXA_W + ["Given more than 3 hours after the injury: the sources read give no dose (GAP)."],
    seek_help=["Major bleeding is an emergency: stop the bleeding first (pressure, tourniquet) and get help."],
    sources=[S("MSF Essential Drugs, TRANEXAMIC ACID injectable (last updated Sep 2023)", "txa",
               "Trauma-associated haemorrhage: Adult: 1 g ... first dose over 10 minutes ... in 100 ml for children 20 kg and over and adults, within 3 hours of injury; then a second dose by continuous IV infusion over 8 hours." + FX),
             S("Crit Care 2014;18(4):313, Table 2 (SickKids protocol adapted from RCPCH)", "sickkids",
               ">=12 years: adult protocol - 1 g intravenously over 10 minutes, then 1 g intravenous infusion over 8 hours [loading within 3 hours]" + FX, tier=2)],
    disagreements=["Age 12-17: SickKids uses the adult 1 g protocol from 12 years; MSF uses 15 mg/kg (max 1 g) for any 'child' (no age given). For a light teenager 15 mg/kg is less. Both shown (alternative below); MSF child rule is stricter."],
    status="Verified",
    alternative_doses=[A("MSF child dose for a teenager (same use)", "12-17 years: MSF gives 'child' 15 mg/kg (max 1 g) with no upper age", "txa",
                         "Trauma-associated haemorrhage: Child: 15 mg/kg (max. 1 g)" + FX,
                         dose_mg_per_kg=[15, 15], max_single=1000, frequency="once (loading dose)", doses_per_day=[1, 1],
                         min_age=12, max_age=17.99)],
    field_notes=["Verified: 1 g loading in MSF (Tier 1) and SickKids/RCPCH table (Tier 2). Second 1 g over 8 hours read only in the SickKids table; MSF says 'second dose over 8 hours' (amount not in fetch summary)."],
))

# =============================================================== VITAMIN K (newborn)
VK_NAMES = ["phytomenadione", "phytonadione", "vitamin K1", "Konakion", "vitamin K"]
VK_SRC = [S("MSF Essential Drugs, PHYTOMENADIONE = VITAMIN K1 injectable (last updated Mar 2024)", "vitk",
            "Prevention of haemorrhagic disease of the newborn, IM, on the day of birth: neonate under 1.5 kg: 0.5 mg single dose; neonate 1.5 kg or more: 1 mg single dose. Treatment of bleeding: 1 mg IM or slow IV every 8 hours if needed." + FX),
          S("Canadian Paediatric Society position statement: Guidelines for vitamin K prophylaxis in newborns (posted 2018-08-16; page shows reaffirmed 2026-11-24)", "cps",
            "Single IM dose: 0.5 mg for infants 1500 g or less, 1.0 mg for infants over 1500 g, within the first 6 hours after birth. If parents decline IM: 2.0 mg orally at the first feeding, repeated at 2 to 4 weeks and at 6 to 8 weeks of age." + FX, tier=2)]
VK_ALTS = [A("Parents decline the injection (CPS oral schedule)", "only if the injection is refused; CPS says counsel on the risk of bleeding first", "cps",
             "If they still decline, offer 2.0 mg orally at the first feeding, repeated at 2 to 4 weeks and at 6 to 8 weeks of age." + FX,
             fixed_dose="2 mg by mouth at the first feed, again at 2-4 weeks and at 6-8 weeks (CPS)", covers=False),
           A("Treatment of bleeding in a newborn (different use)", "newborn who is bleeding", "vitk",
             "Treatment of newborn bleeding: 1 mg every 8 hours if needed (IM or slow IV), depending on clinical course and coagulation tests." + FX,
             fixed_dose="1 mg IM or slow IV every 8 hours if needed (MSF)", covers=False)]
VK_NOTE = ("max_age_years 0.08 (under 1 month) is a WRITER CHOICE equal to the calculator's newborn line: the sources give the dose at birth only "
           "('day of birth' MSF, 'within 6 hours' CPS) and no dose for older babies, children or adults (explicit refusal). Design of experiment: not applicable.")
entries.append(E(
    id="vitamin_k_newborn_term", name="vitamin K", alternative_names=VK_NAMES, route="IM",
    indication="prevention of newborn bleeding (vitamin K deficiency bleeding): newborn 1.5 kg and over, at birth",
    min_age_years=0, max_age_years=0.08, min_weight_kg=1.5, newborn_ok=True,
    fixed_dose="1 mg IM once, on the day of birth (MSF) / within the first 6 hours (CPS). Outer thigh (writer note: usual newborn IM site; not on these pages).",
    frequency="once", duration="single dose",
    strengths=["2 mg in 0.2 ml ampoule (10 mg/ml), can be given by mouth, IM or slow IV (MSF)"],
    warnings=["At exactly 1.5 kg (1500 g) the sources differ: MSF gives 1 mg (1.5 kg or more), CPS gives 0.5 mg (1500 g or less). The stricter is 0.5 mg.",
              "Allergic reactions (mainly IV) and bruising at the injection site (MSF).",
              "Do not mix with other drugs in the same syringe (MSF)."],
    seek_help=["Bleeding from the cord, nose, gut or skin in a baby: get help (treatment dose is a different use)."],
    sources=VK_SRC,
    disagreements=["Weight line: MSF 'under 1.5 kg' = 0.5 mg vs CPS '1500 g or less' = 0.5 mg. They differ only at exactly 1.5 kg; stricter (0.5 mg) given as a warning.",
                   "Timing: MSF 'on the day of birth' vs CPS 'within the first 6 hours'. Both shown."],
    status="Verified", alternative_doses=VK_ALTS,
    field_notes=["Verified: MSF (Tier 1) + CPS (Tier 2) agree 1 mg IM for the heavier band.", VK_NOTE,
                 "MSF also lists 10 mg for adults bleeding on anti-vitamin-K blood thinners (not drafted: not in round 4a scope)."],
))
entries.append(E(
    id="vitamin_k_newborn_preterm", name="vitamin K", alternative_names=VK_NAMES, route="IM",
    indication="prevention of newborn bleeding (vitamin K deficiency bleeding): newborn under 1.5 kg (small/premature), at birth",
    min_age_years=0, max_age_years=0.08, max_weight_kg=1.5, newborn_ok=True,
    fixed_dose="0.5 mg IM once, on the day of birth (MSF) / within the first 6 hours (CPS).",
    frequency="once", duration="single dose",
    strengths=["2 mg in 0.2 ml ampoule (10 mg/ml) (MSF) - 0.5 mg = 0.05 ml of 10 mg/ml (writer arithmetic)"],
    warnings=["Very small volume: 0.5 mg of a 10 mg/ml ampoule is 0.05 ml (writer arithmetic) - use a 1 ml syringe.",
              "Do not mix with other drugs in the same syringe (MSF)."],
    seek_help=["A baby under 1.5 kg needs specialist newborn care: get help."],
    sources=VK_SRC,
    disagreements=["Weight line: MSF under 1.5 kg vs CPS 1500 g or less (differ only at exactly 1.5 kg; see term entry warning)."],
    status="Verified", alternative_doses=VK_ALTS[1:],
    field_notes=["Verified: MSF (Tier 1) + CPS (Tier 2) agree 0.5 mg IM for the lighter band.", VK_NOTE,
                 "CPS oral schedule (2 mg) not offered under 1.5 kg: CPS text read does not split the oral schedule by weight (fetch summary); left out to be safe."],
))

# =============================================================== GLUCOSE
G_NAMES = ["dextrose", "glucose 10%", "dextrose 10%", "glucose 50%", "dextrose 50%", "D10", "D50", "sugar"]
entries.append(E(
    id="glucose_low_sugar_newborn", name="glucose", alternative_names=G_NAMES, route="IV or by mouth",
    indication="low blood sugar (hypoglycaemia): newborn (under 1 month)",
    min_age_years=0, max_age_years=0.08, newborn_ok=True,
    fixed_dose=("Glucose 10%: 2 ml per kg IV, slowly (MSF: over 2-3 minutes; Merck: over 10 minutes). No IV: 5 ml per kg of "
                "glucose 10% by mouth or by gastric tube over 5-10 minutes (MSF). Only if no IV and no tube: 1 ml per kg of glucose 50% "
                "under the tongue (MSF). Then keep feeding (breast milk first)."),
    frequency="once; recheck after 30 minutes and repeat once if still low (MSF)", duration="until sugar stays normal",
    strengths=["glucose 10% (100 mg/ml) infusion fluid", "glucose 50% (500 mg/ml) ampoule/vial"],
    contraindications=["Never glucose 50% into a newborn's vein (writer note from MSF: 50% is for adults; children get 10%)."],
    warnings=["Doses are ml of glucose SOLUTION per kg, not mg.",
              "Thresholds (MSF newborn guide): low = under 2.5 mmol/l (45 mg/dl); severe = under 2 mmol/l (35 mg/dl). Merck treats at 50 mg/dl (2.75 mmol/l) or less - see disagreements.",
              "After treatment MSF starts a 10% glucose drip at 80 ml/kg per 24 hours while arranging transfer; Merck 4-8 mg/kg/minute of glucose.",
              "Recheck sugar 30 minutes after treatment; check before each feed until 3 normal results in a row (MSF)."],
    seek_help=["Still low or still unwell after a second dose: transfer to newborn care (MSF).",
               "Fits, floppiness, poor feeding in a newborn: get help."],
    sources=[S("MSF Essential obstetric and newborn care, 10.3 Care of the sick newborn (hypoglycaemia section)", "onc",
               "Severe (below 2 mmol/l), symptomatic or recurrent: 5 ml/kg of 10% glucose by mouth or gastric tube over 5 to 10 minutes; if an IV line is in place, 2 ml/kg of 10% glucose slowly IV over 2 to 3 minutes; only if infusion or gastric tube impossible, 1 ml/kg of 50% glucose sublingually. Maintenance 10% glucose 80 ml/kg per 24 hours. Recheck after 30 minutes; if still low a second dose (5 ml/kg by mouth or 2 ml/kg IV) and transfer." + FX),
             S("Merck Manual Professional: Neonatal hypoglycemia (full review Dec 2024, updated Dec 2025)", "merck",
               "an IV infusion of 10% to 12.5% D/W, 2 mL/kg over 10 minutes ... continue at a rate that provides 4 to 8 mg/kg/minute of glucose", tier=2)],
    disagreements=["IV speed: MSF 2-3 minutes vs Merck 10 minutes for the same 2 ml/kg. Both shown; slower (Merck) is the gentler.",
                   "Treatment threshold: MSF under 2.5 mmol/l (45 mg/dl) vs Merck treat at 50 mg/dl (2.75 mmol/l) or less. Different cut-offs shown."],
    status="Verified",
    field_notes=["Verified for 2 ml/kg glucose 10% IV: MSF (Tier 1) + Merck (Tier 2). By-mouth 5 ml/kg and sublingual 50% are MSF only.",
                 "max_age 0.08 = calculator's newborn line (writer choice; MSF newborn guide applies to neonates)."],
))
entries.append(E(
    id="glucose_low_sugar_child", name="glucose", alternative_names=G_NAMES, route="IV or by mouth",
    indication="low blood sugar (hypoglycaemia): child 1 month to 11 years",
    min_age_years=0.08, max_age_years=11.99, newborn_ok=False,
    fixed_dose=("Awake and able to swallow: 1 teaspoon of sugar in a few ml of water, or 50 ml of fruit juice, or milk, or 10 ml per kg "
                "of glucose 10% by mouth or gastric tube (MSF). Drowsy, unconscious or fitting: 2 ml per kg of glucose 10% by slow IV "
                "(2-3 minutes) (MSF). Never glucose 50% for a child."),
    frequency="once; recheck after 15 minutes and repeat if still low (MSF)", duration="until sugar is normal and the child eats",
    strengths=["glucose 10% (100 mg/ml)", "glucose 50% (500 mg/ml): to make 10%, add 10 ml of 50% to 100 ml of 5% glucose (MSF)"],
    contraindications=["Glucose 50% is too thick, concentrated and irritating for children (MSF)."],
    warnings=["Doses are ml of glucose SOLUTION per kg, not mg.",
              "Low = under 3.3 mmol/l (60 mg/dl); severe = under 2.2 mmol/l (40 mg/dl) (MSF, non-diabetic).",
              "Never IM or under the skin; can damage tissue if it leaks out of the vein (MSF)."],
    seek_help=["Not waking up, fits, or low again: get help; find the cause (MSF)."],
    sources=[S("MSF Essential Drugs, GLUCOSE 10% = DEXTROSE 10% (last updated Nov 2023)", "g10",
               "Conscious child:10 ml/kg by oral route or nasogastric tube. Child with impaired consciousness: 2 ml/kg by slow IV injection (2 to 3 minutes). Check blood glucose level 15 minutes after injection."),
             S("MSF Clinical guidelines: Hypoglycaemia", "hypo",
               "Children: a teaspoon of powdered sugar in a few ml of water or 50 ml of fruit juice ... 2 ml/kg of 10% glucose by slow IV (2 to 3 minutes) ... Check blood glucose after 15 minutes. If it is still low, re-administer." + FX),
             S("MSF Essential Drugs, GLUCOSE 50% injectable (page undated)", "g50",
               "Children: 50% glucose is too viscous, concentrated and irritant; use 10% glucose, 2 ml/kg by slow IV. To make 10%: add 10 ml of 50% glucose to 100 ml of 5% glucose." + FX)],
    disagreements=[],
    status="Provisional",
    field_notes=["Provisional: three MSF pages agree, but no source outside MSF was opened for children (writer's reading of the two-source rule: same organisation is not independent).",
                 "Age line 12 years is a WRITER CHOICE: the MSF glucose pages say only 'children' and 'adults'; 12 is the child/adult line MSF uses on its other drug pages. If wrong, the 12-17 band moves to whichever page the vetter finds. Design of experiment: not applicable."],
))
entries.append(E(
    id="glucose_low_sugar_adult", name="glucose", alternative_names=G_NAMES, route="IV or by mouth",
    indication="low blood sugar (hypoglycaemia): 12 years and over and adults (including pregnancy)",
    min_age_years=12, newborn_ok=False,
    fixed_dose=("Awake and able to swallow: 15 to 20 g of sugar (3 or 4 cubes) or sugar water, fruit juice, soda (MSF). Drowsy, "
                "unconscious or fitting: glucose 50%, 1 ml per kg by slow IV over 3-5 minutes, into a large vein (MSF). Glucose 10% IV "
                "for adults: no adult dose read (GAP); MSF shows how to make 10% (10 ml of 50% into 100 ml of 5%)."),
    adult_dose="15-20 g sugar by mouth; or glucose 50% 1 ml/kg slow IV (MSF)",
    frequency="once; recheck after 15 minutes and repeat if still low (MSF)", duration="until sugar is normal and the person eats",
    strengths=["glucose 50% (500 mg/ml)", "glucose 10% (100 mg/ml)"],
    warnings=["Glucose 50% irritates veins; leaking outside the vein can kill tissue - large vein, large needle (MSF).",
              "Never IM or under the skin (MSF).",
              "Low = under 3.3 mmol/l (60 mg/dl) without diabetes; under 3.9 mmol/l (70 mg/dl) in a diabetic on home treatment (MSF)."],
    seek_help=["Not waking up, or low again (e.g. insulin or tablets for diabetes): get help."],
    sources=[S("MSF Essential Drugs, GLUCOSE 50% injectable (page undated)", "g50",
               "Adults: 1 ml/kg by slow IV injection. Check blood glucose 15 minutes later; if still below 3.3 mmol/l or 60 mg/dl, give a second dose or oral glucose. Slow IV over 3 to 5 minutes. Never IM or SC." + FX),
             S("MSF Clinical guidelines: Hypoglycaemia", "hypo",
               "Adults: 15 to 20 g of sugar (3 or 4 cubes) or sugar water, fruit juice, soda, etc. ... 1 ml/kg of 50% glucose by slow IV (3 to 5 minutes)" + FX)],
    status="Provisional",
    field_notes=["Provisional: two MSF pages agree; no source outside MSF opened.",
                 "Age line 12 years: WRITER CHOICE (see child entry).",
                 "Pregnancy: MSF pages give no separate pregnancy dose; same adult dose shown (writer reading)."],
))

# =============================================================== MAGNESIUM SULFATE
entries.append(E(
    id="magnesium_sulfate_eclampsia", name="magnesium sulfate", alternative_names=["magnesium sulphate", "MgSO4", "Epsom salt injection"],
    route="IV (IM option)",
    indication="eclampsia (fits in pregnancy or after birth) and severe pre-eclampsia: prevent and treat fits",
    fixed_dose=("IV regimen (MSF and NICE): loading 4 g IV in 100 ml 0.9% sodium chloride over 15 to 20 minutes (MSF; NICE: over 5 to 15 "
                "minutes), then 1 g per hour by continuous IV drip, for 24 hours after the birth or the last fit. Another fit: a further "
                "2 g (under 70 kg) to 4 g IV (MSF; NICE 2-4 g over 5-15 min); MSF: no more than 8 g in total in the first hour."),
    adult_dose="4 g IV loading, then 1 g/hour IV for 24 h (MSF, NICE); IM option 4 g IV + 10 g IM, then 5 g IM every 4 h (MSF)",
    frequency="loading dose then a continuous drip (or IM every 4 hours)", duration="24 hours after the birth or the last fit (MSF, NICE)",
    strengths=[],
    contraindications=[PREGNANT_ONLY.replace("pregnant woman or girl", "pregnant woman or girl or one who has just given birth"),
                       "Severe kidney failure: do not give; reduce the dose in kidney impairment (MSF; no reduced number read - GAP).",
                       "Do not combine with nifedipine (MSF)."],
    warnings=["Doses are GRAMS of magnesium sulfate.",
              "Check knee reflex, blood pressure, heart and breathing rate every 15 minutes in the first hour, then every hour; check urine every hour (MSF).",
              "STOP if urine under 30 ml/hour (or 100 ml in 4 hours); overdose signs: knee reflex fading then gone (early), breathing under 12 per minute (MSF).",
              "Antidote for overdose: calcium gluconate 1 g slowly IV (fits may come back) (MSF)."],
    seek_help=["Fits in pregnancy or after birth are an emergency: get help; delivery is the real treatment."],
    sources=[S("MSF Essential Drugs, MAGNESIUM SULFATE injectable (last updated Oct 2024)", "mg",
               "4 g by IV infusion in 100 ml of 0.9% sodium chloride over 15 to 20 minutes then 1 g per hour by continuous IV infusion ... a further 2 g (patients less than 70 kg) to 4 g by IV infusion ... without exceeding 8 g total dose during the first hour ... Continue the treatment for 24 hours after the delivery or the last seizure."),
             S("NICE NG133 Hypertension in pregnancy, recommendation 1.8.4", "nice",
               "Use the Collaborative Eclampsia Trial regimen: loading dose of 4 g IV over 5 to 15 minutes, followed by an infusion of 1 g/hour maintained for 24 hours (24 hours after the last fit if the woman has had a fit); recurrent fits: a further dose of 2 g to 4 g given intravenously over 5 to 15 minutes." + FX)],
    disagreements=["Same use; loading dose speed differs: MSF 15-20 minutes vs NICE 5-15 minutes. 15 minutes is in both; slower MSF is main (stricter).",
                   "Repeat dose: MSF ties 2 g to weight under 70 kg; NICE gives 2-4 g without a weight. Only MSF gives the 8 g first-hour limit."],
    status="Verified",
    alternative_doses=[A("IV + IM regimen (no drip pump) (MSF)", "when a continuous drip cannot be run safely", "mg",
                         "4 g by IV infusion in 100 ml of 0.9% sodium chloride over 15 to 20 minutes then, 10 g by IM route ... 5 g by IM route every 4 hours (changing buttock for each injection)",
                         fixed_dose="4 g IV over 15-20 min, then 10 g IM, then 5 g IM every 4 hours, changing buttock each time, for 24 h after birth or last fit (MSF)",
                         covers=False)],
    field_notes=["Verified: 4 g loading + 1 g/hour + 24 hours agree in MSF (Tier 1) and NICE (Tier 1). The IV+IM regimen is MSF only (alternative).",
                 "MSF page does not name Zuspan/Pritchard; the names are not used here."],
))

# =============================================================== ASPIRIN, CALCIUM, IRON+FOLIC (pregnancy)
entries.append(E(
    id="aspirin_preeclampsia_prevention", name="aspirin", alternative_names=["acetylsalicylic acid", "ASA", "low-dose aspirin", "aspirin (pregnancy)"],
    route="oral",
    indication="prevention of pre-eclampsia: pregnant woman at high or moderate risk, from 12 weeks",
    fixed_dose=("75 to 150 mg by mouth once a day, from 12 weeks of pregnancy. MSF: until 36 weeks, stopping 5 to 10 days before "
                "the expected birth. NICE: until the birth. Do not go over 150 mg a day (MSF)."),
    adult_dose="75 to 150 mg once daily from 12 weeks (MSF, NICE)", max_daily_mg=150,
    frequency="once a day", duration="12 weeks to 36 weeks (MSF) or until the birth (NICE)",
    strengths=["75 mg or 81 mg low-dose tablets (writer note: common strengths; not from these pages)"],
    contraindications=[PREGNANT_ONLY,
                       "Not for pain or fever in pregnancy: MSF says avoid, and do not use from the 6th month (use paracetamol)."],
    warnings=["This is the low (prevention) dose only; it is not the pain dose or the heart-attack dose.",
              "Who is 'high or moderate risk' is set by NICE NG133 1.1.2-1.1.3 (risk list not copied here - see the pre-eclampsia card) (writer note)."],
    seek_help=["Headache, vision changes, swelling, high blood pressure in pregnancy: get help (pre-eclampsia signs)."],
    sources=[S("MSF Essential Drugs, ACETYLSALICYLIC ACID oral (last updated Apr 2024)", "asa",
               "75 to 150 mg once daily from the 12th to the 36th week of gestation ... stop 5 to 10 days before the expected date of delivery ... do not exceed 150 mg daily" + FX),
             S("NICE NG133 Hypertension in pregnancy, recommendations 1.1.2-1.1.3", "nice",
               "75 mg to 150 mg of aspirin daily from 12 weeks until the birth of the baby")],
    disagreements=["Same dose (75-150 mg) and start (12 weeks). Stop time differs: MSF 36 weeks (5-10 days before the due date) vs NICE until the birth. Both shown; MSF (shorter) is the stricter."],
    status="Verified",
    field_notes=["Verified: dose and start agree in MSF (Tier 1) and NICE (Tier 1)."],
))
entries.append(E(
    id="calcium_preeclampsia_prevention", name="calcium", alternative_names=["calcium carbonate", "elemental calcium", "calcium supplement"],
    route="oral",
    indication="prevention of pre-eclampsia: pregnant women where the diet is low in calcium",
    fixed_dose="1.5 g to 2.0 g of ELEMENTAL calcium by mouth per day (WHO). Trials behind it started from 20 weeks of pregnancy (BJOG review).",
    adult_dose="1.5-2.0 g elemental calcium daily (WHO)", max_daily_mg=2000,
    frequency="daily", duration="during pregnancy (start: BJOG review says trials began at 20 weeks)",
    contraindications=[PREGNANT_ONLY],
    warnings=["Dose is ELEMENTAL calcium, not tablet weight (writer note: check the label for 'elemental').",
              "Calcium lowers iron absorption at doses over 800 mg a day (BJOG review): take it apart from iron tablets (spacing time not read - GAP).",
              "WHO restricts this to populations with low dietary calcium."],
    sources=[S("WHO eLENA: Calcium supplementation during pregnancy (last updated 2023-08-09)", "whoca",
               "daily calcium supplementation (1.5 g-2.0 g oral elemental calcium) is recommended for pregnant women [in populations with low dietary calcium intake]"),
             S("BJOG 2014: Low-dose calcium supplementation for preventing pre-eclampsia: a systematic review and commentary", "bjog",
               "WHO recommended calcium supplementation with 1.5-2.0 g elemental calcium daily [2011] ... trials from 20 weeks of gestation ... calcium decreases iron absorption at doses of calcium >800 mg/day" + FX, tier=2)],
    status="Provisional",
    field_notes=["Provisional: the second source restates the WHO recommendation (not independent); start time (20 weeks) and the iron note are from the review only.",
                 "WHO divided-dose schedule not on the eLENA page read (GAP)."],
))
entries.append(E(
    id="iron_folic_acid_pregnancy", name="Iron (ferrous sulfate/elemental iron)",
    alternative_names=["iron", "iron and folic acid", "iron + folic acid", "IFA", "ferrous sulfate + folic acid", "folic acid", "prenatal iron"],
    route="oral",
    indication="iron and folic acid supplement in pregnancy (prevention - not anaemia treatment): every pregnant woman, daily",
    fixed_dose=("30 mg to 60 mg ELEMENTAL iron plus 400 micrograms (0.4 mg) folic acid, by mouth, once a day through pregnancy (WHO). "
                "Start folic acid as early as possible, ideally before conception (WHO). MSF combined tablet = 60 mg iron + 400 micrograms folic acid."),
    adult_dose="30-60 mg elemental iron + 400 mcg folic acid daily (WHO)", max_daily_mg=None,
    frequency="once a day", duration="throughout pregnancy (MSF: 'during risk period (pregnancy...)')",
    strengths=["ferrous fumarate or sulfate 185 mg (60 mg elemental iron) + folic acid 400 micrograms tablet (MSF)",
               "60 mg elemental iron = 300 mg ferrous sulfate heptahydrate = 180 mg ferrous fumarate = 500 mg ferrous gluconate (WHO)"],
    contraindications=[PREGNANT_ONLY,
                       "This low-dose combination does not treat folic-acid-deficiency anaemia (MSF) - see folic_acid / iron_anaemia entries for treatment."],
    warnings=["Doses are ELEMENTAL iron, not tablet weight.",
              "Iron overdose kills children: 20 mg/kg elemental iron is toxic (MSF) - store out of reach.",
              "Calcium tablets lower iron absorption (see calcium entry)."],
    seek_help=["Pale, breathless, very tired in pregnancy: may be anaemia (treatment dose is a different entry) - get checked."],
    sources=[S("WHO eLENA: Daily iron and folic acid supplementation during pregnancy (last updated 2024-07-26)", "whoifa",
               "Daily oral iron and folic acid supplementation with 30 mg to 60 mg of elemental iron and 400 ug (0.4 mg) folic acid ... Folic acid should be commenced as early as possible (ideally before conception) ... The equivalent of 60 mg of elemental iron is 300 mg ferrous sulfate heptahydrate"),
             S("MSF Essential Drugs, FERROUS SALTS + FOLIC ACID oral (last updated Oct 2023)", "fefol",
               "Tablet of 185 mg ferrous fumurate or sulfate (60 mg of elemental iron) + 400 micrograms folic acid (vitamin B9) ... See dosage of ferrous salts ... not effective for the treatment of folic acid deficiency" + FX),
             S("MSF Essential Drugs, FERROUS SALTS oral (page undated)", "fe",
               "Prevention: child >=12 years and adult: 65 mg once daily ... during risk period (pregnancy, malnutrition); 20 mg/kg of elemental iron ... is considered toxic" + FX)],
    disagreements=["Same use: WHO 30-60 mg elemental iron daily vs MSF prevention 65 mg once daily (MSF combined tablet 60 mg). Both shown; WHO is main (lower top dose = stricter). Folic acid 400 micrograms agrees (WHO + MSF tablet)."],
    status="Provisional",
    alternative_doses=[A("MSF prevention dose (same use)", "pregnancy (MSF 'risk period')", "fe",
                         "Child >=12 years and adult: 65 mg once daily [prevention, during risk period (pregnancy, malnutrition)]" + FX,
                         fixed_dose="65 mg elemental iron once a day during pregnancy (MSF; folic acid from the combined tablet)", frequency="once a day")],
    field_notes=["Provisional: iron amount differs between WHO and MSF (both shown).",
                 "name copied from iron_anaemia so 'iron' lookups list both uses (treatment vs pregnancy prevention); 'folic acid' alias added so folic acid lookups list it too."],
))

# =============================================================== TETANUS IMMUNE GLOBULIN
TIG_NAMES = ["TIG", "HTIG", "human tetanus immunoglobulin", "tetanus immunoglobulin", "HyperTET"]
entries.append(E(
    id="tetanus_immune_globulin_wound", name="tetanus immune globulin", alternative_names=TIG_NAMES, route="IM",
    indication="tetanus prevention after a dirty or major wound: person not fully vaccinated (unknown, none or incomplete), or weak immune system",
    min_age_years=None, newborn_ok=False,
    fixed_dose=("OWNER DECISION 2026-11-19 - both shown, neither ranked: (a) 250 IU IM, single dose (CDC; MSF base dose). "
                "(b) 500 IU IM, single dose, if more than 24 hours have passed since the injury (MSF). Child and adult same dose (MSF). "
                "Give as soon as possible after the injury (MSF), in a different site from the tetanus vaccine (writer note)."),
    adult_dose="250 IU IM (CDC, MSF); 500 IU if more than 24 hours since injury (MSF)",
    frequency="once", duration="single dose",
    contraindications=["Known allergy to tetanus immunoglobulin (MSF).", "Never IV (MSF); under the skin only if IM is impossible (MSF)."],
    warnings=["Units are IU, not mg.",
              "Not for clean minor wounds (CDC).",
              "Make sure it does not go into a vein - risk of shock (MSF).",
              "Pregnancy and breastfeeding: no contraindication (MSF)."],
    seek_help=["Jaw stiffness, muscle spasms after a wound: tetanus disease - see tetanus_immune_globulin_treatment and get help."],
    sources=[S("CDC: Clinical Guidance for Wound Management to Prevent Tetanus (updated 2026-09-08)", "cdctet",
               "If indicated, administer 250 international units of TIG intramuscularly. [indicated for dirty or major wounds with unknown, none or incomplete tetanus vaccination, HIV or severe immunodeficiency]" + FX),
             S("MSF Essential Drugs, HUMAN TETANUS IMMUNOGLOBULIN (HTIG) (page undated)", "htig",
               "Child and adult: 250 IU single dose; 500 IU if more than 24 hours has elapsed ... HTIG should be administered as soon as possible after injury ... DO NOT ADMINISTER BY IV ROUTE.")],
    disagreements=["OWNER 'both and notate the difference' (2026-11-19): 250 IU (CDC and MSF) vs 500 IU when more than 24 hours have passed (MSF). Neither is ranked; 250 IU sits in the first slot only because the format needs one. Difference: CDC gives one dose with no time trigger; MSF doubles it for late presentation.",
                   "The owner decision names WHO's 500 IU triggers; this round read the 500 IU trigger on MSF's page (WHO document not opened) - other WHO triggers (if any) are a GAP."],
    status="Provisional",
    alternative_doses=[A("500 IU - more than 24 hours after injury (MSF; owner: both, neither ranked)", "more than 24 hours since the injury", "htig",
                         "Child and adult: 250 IU single dose; 500 IU if more than 24 hours has elapsed",
                         fixed_dose="500 IU IM, single dose (MSF)", frequency="once")],
    field_notes=["250 IU: CDC (Tier 1) + MSF (Tier 1) agree. 500 IU trigger: MSF only. Provisional because both are shown (owner decision).",
                 "Newborns: MSF prophylaxis line says 'child and adult' (newborn not named; MSF treatment line names neonates) -> newborn refused for this use (explicit)."],
))
entries.append(E(
    id="tetanus_immune_globulin_treatment", name="tetanus immune globulin", alternative_names=TIG_NAMES, route="IM",
    indication="tetanus disease (jaw stiffness and spasms): treatment for newborn and child and adult",
    min_age_years=0, newborn_ok=True,
    fixed_dose="500 IU IM, single dose, injected into 2 different sites (MSF; CDC: single 500 IU IM). Same for newborn, child and adult (MSF).",
    adult_dose="500 IU IM single dose (MSF, CDC)",
    frequency="once", duration="single dose",
    contraindications=["Known allergy to tetanus immunoglobulin (MSF).", "Never IV (MSF)."],
    warnings=["Units are IU, not mg.",
              "CDC: some experts inject part of the dose around the wound (benefit not proven).",
              "CDC: if no TIG, IV immune globulin 200-400 mg/kg (not FDA-approved for this; hospital only)."],
    seek_help=["Tetanus disease needs hospital care (spasms can stop breathing): get help."],
    sources=[S("MSF Essential Drugs, HUMAN TETANUS IMMUNOGLOBULIN (HTIG) (page undated)", "htig",
               "Neonate, child and adult: 500 IU single dose, to be injected into 2 different sites"),
             S("CDC: Clinical Care of Tetanus (updated 2026-09-08)", "cdctetcare",
               "Medical experts recommend a single, 500 international unit (IU) dose of TIG for tetanus treatment ... Administer TIG preparations intramuscularly." + FX)],
    status="Verified",
    field_notes=["Verified: 500 IU single IM dose in MSF (Tier 1) + CDC (Tier 1). CDC gives no separate child dose; MSF names neonate, child and adult."],
))

# =============================================================== RABIES
entries.append(E(
    id="rabies_vaccine_pep", name="rabies vaccine", alternative_names=["HDCV", "PCECV", "Imovax", "RabAvert", "Verorab", "rabies PEP"],
    route="IM (deltoid; thigh in young children)",
    indication="rabies post-exposure prophylaxis (after a bite or scratch or lick on broken skin from a possibly rabid animal): never vaccinated before",
    min_age_years=0, newborn_ok=True,
    fixed_dose=("Never vaccinated: 1 dose IM on days 0, 3, 7 and 14 (CDC: 1.0 ml HDCV or PCECV in the deltoid; MSF Essen: last dose "
                "can be day 14 to 28). Same dose for children and adults (MSF; CDC: suitable for all ages). Plus rabies immune globulin "
                "on day 0 for category III exposure (see rabies_immune_globulin). Weak immune system: see alternatives."),
    frequency="days 0, 3, 7 and 14", duration="4 doses over 14 days",
    strengths=["one IM dose = 0.5 or 1 ml depending on the vaccine (MSF); CDC: 1.0 ml HDCV or PCECV"],
    contraindications=["Never in the buttock (CDC, MSF): a buttock dose must be repeated (CDC)."],
    warnings=["Child under 2: front-outer thigh; 2 and over and adults: deltoid (MSF).",
              "Do not give corticosteroids at the same time - they lower vaccine effect (MSF).",
              "Pregnancy is not a contraindication (CDC, MSF).",
              "Category I (licks on intact skin) needs no vaccine (MSF). Wash every wound for 15 minutes first (MSF)."],
    seek_help=["Any bite or scratch from a bat, or an animal that may have rabies: start the schedule and get help; rabies is almost always fatal once symptoms start."],
    sources=[S("CDC: Rabies post-exposure prophylaxis (updated 2026-11-30)", "cdcrab",
               "Administer 1.0 mL of HDCV or PCECV ... intramuscularly in the deltoid ... One injection each on days 0, 3, 7, and 14 ... PEP is suitable for all age groups including infants and children ... Do not administer rabies vaccines in the gluteal area." + FX),
             S("MSF Essential Drugs, RABIES VACCINE (page undated)", "rabv",
               "IM Essen (1-1-1-1-0): D0 1 dose, D3 1 dose, D7 1 dose, D14 1 dose (last dose between D14 and D28); one IM dose = 0.5 or 1 ml, depending on the vaccine used; same volumes for children and adults" + FX),
             S("MSF Clinical guidelines: Rabies", "rabcg",
               "Essen (1-1-1-1-0): D0, D3, D7 and D14 ... Zagreb (2-0-1-0-1) ... ID: D0 2 doses, D3 2 doses, D7 2 doses ... Immunocompromised: 1 dose on D0, 1 dose on D7 and 1 dose between D21 and D28" + FX)],
    disagreements=["Weak immune system: CDC 5 doses (days 0, 3, 7, 14 and 28) vs MSF 3 doses (day 0, day 7, day 21-28) plus immunoglobulin. Different schedules; both shown as alternatives.",
                   "Previously vaccinated: CDC days 0 and 3, NO immunoglobulin; MSF days 0 and 3 (or 4 ID doses on day 0) and MSF says immunoglobulin is still indicated in some cases (fetch summary unclear - vetter to re-read). Both shown."],
    status="Verified",
    alternative_doses=[
        A("Previously fully vaccinated (CDC)", "had a full pre-exposure or post-exposure course before", "cdcrab",
          "Previously vaccinated: Do not give RIG. HDCV or PCECV 1.0 mL, intramuscularly in the deltoid area, one each on days 0 and 3" + FX,
          fixed_dose="1 dose IM on days 0 and 3; no immune globulin (CDC)", covers=False),
        A("Previously fully vaccinated (MSF)", "complete earlier course", "rabcg",
          "1 dose on D0 and 1 dose D3 by IM or ID route or 4 doses by ID route on D0" + FX,
          fixed_dose="1 dose on day 0 and day 3 (IM or ID), or 4 ID doses on day 0 (MSF)", covers=False),
        A("Weak immune system (CDC)", "immunocompromised", "cdcrab",
          "5-dose regimen ... vaccine on days 0, 3, 7, 14, and 28 [with RIG]" + FX,
          fixed_dose="1 dose IM on days 0, 3, 7, 14 and 28, plus immune globulin (CDC)", covers=False),
        A("Weak immune system (MSF)", "immunocompromised", "rabv",
          "1 dose on D0, D7 and between D21 and D28 by IM or ID route, plus a single dose of rabies immunoglobulin" + FX,
          fixed_dose="1 dose on day 0, day 7 and day 21-28 (IM or ID), plus immune globulin (MSF)", covers=False),
        A("Zagreb IM schedule (MSF, WHO-endorsed)", "alternative never-vaccinated schedule", "rabv",
          "IM Zagreb (2-0-1-0-1): D0 2 doses (one in each arm or thigh), D7 1 dose, D21 1 dose" + FX,
          fixed_dose="2 doses on day 0 (one in each arm/thigh), 1 on day 7, 1 on day 21 (MSF)", covers=False),
        A("Intradermal schedule (MSF)", "only with correct ID technique; otherwise IM", "rabv",
          "ID: D0, D3, and D7 each get 2 doses (one in each arm); 0.1 mL per dose" + FX,
          fixed_dose="0.1 ml intradermal x 2 sites on days 0, 3 and 7 (MSF)", covers=False)],
    field_notes=["Verified: days 0, 3, 7, 14 IM in CDC (Tier 1) + MSF (Tier 1). Schedules for previously vaccinated / weak immune system differ - alternatives.",
                 "Newborns: CDC 'all age groups including infants'; MSF no age limit -> newborn_ok true, min_age 0."],
))
entries.append(E(
    id="rabies_immune_globulin", name="rabies immune globulin", alternative_names=["RIG", "HRIG", "human rabies immunoglobulin", "HyperRAB", "Imogam", "KedRAB", "ERIG"],
    route="infiltrated into the wound (rest IM)",
    indication="rabies post-exposure prophylaxis: category III exposure in a person never vaccinated before, given once with the first vaccine dose",
    min_age_years=0, newborn_ok=True,
    fixed_dose=("Human rabies immune globulin (HRIG): 20 IU per kg body weight, once, on day 0 with the first vaccine dose (CDC, MSF). "
                "Infiltrate as much as possible into and around the washed wound(s); CDC: give any rest IM at a site away from the vaccine. "
                "Not given on day 0: give up to day 7; from day 8 not needed (CDC, MSF). Do not give more than the recommended dose (CDC)."),
    adult_dose="20 IU/kg once (CDC, MSF)", frequency="once", duration="single dose (day 0 to day 7)",
    contraindications=["Previously fully vaccinated person: no immune globulin (CDC).",
                       "Never into a vein - aspirate first (MSF)."],
    warnings=["Units are IU per kg - multiply 20 x weight in kg (the calculator does not do IU arithmetic).",
              "Many wounds: dilute 2 to 3 times with sterile 0.9% sodium chloride so all wounds are covered (MSF).",
              "Finger wounds: infiltrate carefully to avoid raising pressure in the finger (MSF).",
              "Separate syringe and site from the vaccine (MSF, CDC).",
              "Pregnancy and breastfeeding: no contraindication (MSF)."],
    seek_help=["Rabies exposure: start vaccine on day 0 even if no immune globulin is available (MSF)."],
    sources=[S("CDC: Rabies post-exposure prophylaxis (updated 2026-11-30)", "cdcrab",
               "The recommended dose for HRIG is 20 IU/kg, administered directly into the wound ... If possible, infiltrate the full dose around any wound(s) ... remaining volume intramuscularly at an anatomical site distant from vaccine administration ... can be administered up to and including day 7 ... Do not give more than the recommended dose." + FX),
             S("MSF Essential Drugs, HUMAN RABIES IMMUNOGLOBULIN (HRIG) (page undated)", "hrig",
               "20 IU/kg for children and adults, single dose on D0 with the first rabies vaccine dose ... between D0 and D7; from D8 not needed ... equine F(ab')2 ... 40 IU/kg" + FX),
             S("MSF Clinical guidelines: Rabies", "rabcg",
               "Human rabies immunoglobulin: Children and adults: 20 IU/kg. Highly purified F(ab')2 fragments: Children and adults: 40 IU/kg." + FX)],
    disagreements=["CDC: give the rest IM away from the vaccine site; MSF pages read do not say what to do with leftover volume. Shown as read.",
                   "CDC says total must not exceed 40 IU/kg if re-infiltrating (fetch summary) - vetter to re-read."],
    status="Verified",
    alternative_doses=[A("Equine F(ab')2 (MSF) - only if human RIG unavailable", "human RIG not available", "hrig",
                         "Purified equine rabies F(ab')2 may replace HRIG if unavailable, using the same method at 40 IU/kg." + FX,
                         fixed_dose="40 IU per kg, same method (MSF)", covers=False)],
    field_notes=["Verified: 20 IU/kg in CDC (Tier 1) + MSF (Tier 1).",
                 "Units per kg kept as text (dose_mg_per_kg is mg only)."],
))

# =============================================================== ANTIHISTAMINES
CPA_NAMES = ["chlorpheniramine", "Piriton", "Chlor-Trimeton", "chlorphenamine maleate"]
entries.append(E(
    id="chlorphenamine_allergy_adult", name="chlorphenamine", alternative_names=CPA_NAMES, route="oral",
    indication="allergy symptoms (itchy rash or hives or hay fever or mild allergic reaction): 12 years and over and adults",
    min_age_years=12, newborn_ok=False,
    adult_dose_mg=4, adult_dose="4 mg every 4 to 6 hours, max 24 mg in 24 hours",
    fixed_dose="12 years and over and adults: 4 mg (1 tablet) every 4 to 6 hours; no more than 24 mg (6 tablets) in 24 hours (NHS, UK SmPC). Frail older adults: 4 mg every 6 to 8 hours, max 3 tablets (12 mg) in 24 hours (NHS).",
    max_daily_mg=24, frequency="every 4 to 6 hours", duration="as needed",
    strengths=["4 mg tablet"],
    contraindications=["Took an MAOI antidepressant in the last 14 days (UK SmPC).", "Allergy to antihistamines (UK SmPC)."],
    warnings=["NOT a treatment for anaphylaxis (swelling of throat, trouble breathing, collapse): give epinephrine first (writer note; see epinephrine entries).",
              "Causes drowsiness (writer note; class effect - not read on these pages).",
              "Pregnancy: no adequate data; not to be used unless considered essential; third-trimester use can affect the newborn (UK SmPC)."],
    seek_help=["Trouble breathing, throat or tongue swelling, collapse: anaphylaxis - epinephrine and get help."],
    sources=[S("NHS: How and when to take chlorphenamine (reviewed 2025-05-14)", "nhscpa",
               "Adults and children 12 and over: 1 tablet (4mg) every 4 to 6 hours. Do not take more than 6 tablets in 24 hours. Frail older adults: 1 tablet every 6 to 8 hours. Do not take more than 3 tablets in 24 hours." + FX),
             S("UK SmPC Chlorphenamine 4mg Tablets (Strides; rev 2024-09-02)", "cpasmpc",
               "Adults and elderly: 4mg every 4 - 6 hours (maximum of 24mg daily). Children 6-12 years: 2mg every 4 - 6 hours (maximum of 12mg daily). Not recommended for use in children under 6 years of age.")],
    disagreements=["Older adults: SmPC 'adults and elderly' same 4 mg every 4-6 h (max 24 mg); NHS frail older adults every 6-8 h, max 12 mg. Different groups; NHS frail-elderly limit shown in the dose text (stricter)."],
    status="Verified",
    field_notes=["Verified: NHS (Tier 1) + UK SmPC (Tier 1) agree on 4 mg every 4-6 h, max 24 mg/day."],
))
entries.append(E(
    id="chlorphenamine_allergy_child", name="chlorphenamine", alternative_names=CPA_NAMES, route="oral",
    indication="allergy symptoms (itchy rash or hives or hay fever or mild allergic reaction): child 6 to 11 years",
    min_age_years=6, max_age_years=11.99, newborn_ok=False,
    fixed_dose="Child 6 to 11 years: 2 mg (half a 4 mg tablet) every 4 to 6 hours, no more than 12 mg in 24 hours (UK SmPC). Under 6: tablets not recommended (UK SmPC) - no dose in this table (syrup label not read: GAP).",
    max_daily_mg=12, frequency="every 4 to 6 hours", duration="as needed",
    strengths=["4 mg tablet (half tablet = 2 mg)"],
    contraindications=["Under 6 years: not recommended (UK SmPC tablets); NHS: under 1 year only if a doctor prescribed it.",
                       "Took an MAOI in the last 14 days (UK SmPC)."],
    warnings=["NOT a treatment for anaphylaxis: epinephrine first (writer note).",
              "NHS: do not give children under 6 cough or cold medicines that contain chlorphenamine."],
    seek_help=["Trouble breathing, throat or tongue swelling, collapse: anaphylaxis - epinephrine and get help."],
    sources=[S("UK SmPC Chlorphenamine 4mg Tablets (Strides; rev 2024-09-02)", "cpasmpc",
               "Children 6-12 years: 2mg every 4 - 6 hours (maximum of 12mg daily). Not recommended for use in children under 6 years of age."),
             S("NHS: How and when to take chlorphenamine (reviewed 2025-05-14)", "nhscpa",
               "doses are lower for children under 12 ... Follow the instructions in the box ... Babies under 1 year old should only take chlorphenamine that's been prescribed by a doctor. Do not give children under 6 years old cough or cold medicines that contain chlorphenamine." + FX)],
    status="Provisional",
    field_notes=["Provisional: the 2 mg child dose is from the UK SmPC only (NHS page gives no child mg).",
                 "11.99 = 'under 12' (writer arithmetic for SmPC '6-12' with NHS '12 and over' adult band)."],
))
LORA_SRC = S("MSF Essential Drugs, LORATADINE oral (last updated Feb 2024)", "lora",
             "Child over 2 years and under 30 kg: 5 mg (5 ml) once daily. Child over 30 kg and adult: 10 mg (1 tablet) once daily. Duration: as short as possible, a few days. Pregnancy: avoid in the first trimester. Severe renal or hepatic impairment: reduce to every other day." + FX)
LORA_W = ["NOT a treatment for anaphylaxis: epinephrine first (writer note).",
          "Pregnancy: avoid in the first 3 months (uncertain risk of hypospadias) (MSF). Breastfeeding: no contraindication (MSF).",
          "Can cause drowsiness; avoid alcohol (MSF).",
          "Severe kidney or liver disease: same dose every other day (MSF)."]
entries.append(E(
    id="loratadine_allergy_child", name="loratadine", alternative_names=["Claritin", "Clarityn"], route="oral",
    indication="mild allergic reactions (hives or allergic eye irritation): child over 2 years and under 30 kg",
    min_age_years=2, max_weight_kg=30, newborn_ok=False,
    fixed_dose="Child over 2 years and under 30 kg: 5 mg (5 ml of 5 mg/5 ml syrup) once a day, for a few days (MSF). Under 2 years: no dose (MSF gives none).",
    max_daily_mg=5, frequency="once a day", duration="as short as possible, a few days (MSF)",
    strengths=["5 mg/5 ml syrup", "10 mg tablet"],
    warnings=LORA_W, seek_help=["Trouble breathing, throat or tongue swelling, collapse: anaphylaxis - epinephrine and get help."],
    sources=[LORA_SRC], status="Provisional",
    field_notes=["Provisional: single source (MSF). min_age 2 = MSF 'over 2 years' (age exactly 2 covered: writer reading)."],
))
entries.append(E(
    id="loratadine_allergy_30kg", name="loratadine", alternative_names=["Claritin", "Clarityn"], route="oral",
    indication="mild allergic reactions (hives or allergic eye irritation): child over 30 kg and adult",
    min_age_years=2, min_weight_kg=30, newborn_ok=False,
    adult_dose_mg=10, adult_dose="10 mg once daily",
    fixed_dose="Child over 30 kg and adult: 10 mg (1 tablet) once a day, for a few days (MSF).",
    max_daily_mg=10, frequency="once a day", duration="as short as possible, a few days (MSF)",
    strengths=["10 mg tablet"],
    warnings=LORA_W, seek_help=["Trouble breathing, throat or tongue swelling, collapse: anaphylaxis - epinephrine and get help."],
    sources=[LORA_SRC], status="Provisional",
    field_notes=["Provisional: single source (MSF). min_age 2 copied from the child band so a heavy toddler is refused (MSF gives no dose under 2 at any weight; writer reading)."],
))

# =============================================================== STEROIDS
entries.append(E(
    id="prednisolone_allergic_inflammatory", name="prednisolone", alternative_names=["prednisone", "Deltasone"], route="oral",
    indication="severe allergic and inflammatory reactions (e.g. after anaphylaxis or a severe asthma attack): child and adult",
    dose_mg_per_kg=[0.5, 2], doses_per_day=[1, 1], max_single_dose_mg=80, max_daily_mg=80,
    min_age_years=None, newborn_ok=False,
    fixed_dose=None,
    frequency="once daily in the morning (or the same daily total split into 2 doses) (MSF)",
    duration="as short as possible; if longer than 3 weeks, reduce the dose gradually (MSF)",
    strengths=["5 mg tablet (writer note: common strength; not on the page read)"],
    contraindications=["Active stomach ulcer, unless under treatment (MSF)."],
    warnings=["The mg/kg here is the DAILY amount: give it once in the morning, or split it into 2 doses (MSF).",
              "Long or high-dose use: adrenal suppression, muscle wasting, slowed growth (MSF); over 3 weeks - taper (MSF).",
              "Pregnancy: no contraindication (MSF).",
              "Specific asthma and croup doses: MSF clinical guideline chapters not opened this round (GAP)."],
    seek_help=["Severe asthma or allergic reaction: get help; steroids work slowly (hours) and do not replace epinephrine or inhalers (writer note)."],
    sources=[S("MSF Essential Drugs, PREDNISOLONE and PREDNISONE oral (last updated Sep 2023)", "pred",
               "Symptomatic treatment of allergic and inflammatory diseases or reactions. Child and adult: 0.5 to 2 mg/kg once daily in the morning or in 2 divided doses (max. 80 mg daily). In the event of treatment longer than 3 weeks, decrease doses gradually.")],
    status="Provisional",
    field_notes=["Provisional: single source (MSF).",
                 "Newborns: MSF says 'child and adult' with no age; calculator refuses under 1 month (newborn_ok false) - explicit refusal.",
                 "max_single_dose_mg 80 = MSF daily max applied to a once-daily dose (writer arithmetic, same number)."],
))
HC_SRC = S("MSF Essential Drugs, HYDROCORTISONE injectable (last updated Sep 2023)", "hc",
           "Symptomatic treatment of severe allergic and inflammatory reactions, when oral administration is not possible. Child one month to 11 years: 4 mg/kg (max. 100 mg). Child 12 years and over and adult: 100 to 200 mg. Doses may be repeated at 6 or 8 hour-intervals up to 3 or 4 times according to reaction severity and clinical response. Change to oral route with prednisolone as soon as possible.")
HC_W = ["Switch to prednisolone by mouth as soon as possible (MSF).",
        "Systemic infection: only if on antibiotics (MSF).",
        "Pregnancy and breastfeeding: no contraindication (MSF).",
        "Does not replace epinephrine in anaphylaxis (writer note)."]
entries.append(E(
    id="hydrocortisone_severe_allergic_child", name="hydrocortisone", alternative_names=["Solu-Cortef", "hydrocortisone sodium succinate"],
    route="IM or slow IV",
    indication="severe allergic and inflammatory reactions when the person cannot swallow: child 1 month to 11 years",
    dose_mg_per_kg=[4, 4], max_single_dose_mg=100, doses_per_day=[3, 4],
    min_age_years=0.08, max_age_years=11.99, newborn_ok=False,
    frequency="may repeat every 6 or 8 hours, up to 3 or 4 times (MSF)", duration="until able to take prednisolone by mouth",
    strengths=["100 mg powder vial (writer note: common strength; not on the page read)"],
    warnings=HC_W, sources=[HC_SRC], status="Provisional",
    seek_help=["Severe allergic reaction: epinephrine first and get help."],
    field_notes=["Provisional: single source (MSF).", "doses_per_day [3,4] read from 'up to 3 or 4 times' (writer reading)."],
))
entries.append(E(
    id="hydrocortisone_severe_allergic_adult", name="hydrocortisone", alternative_names=["Solu-Cortef", "hydrocortisone sodium succinate"],
    route="IM or slow IV",
    indication="severe allergic and inflammatory reactions when the person cannot swallow: 12 years and over and adults",
    min_age_years=12, newborn_ok=False,
    adult_dose="100 to 200 mg IM or slow IV",
    fixed_dose="12 years and over and adults: 100 to 200 mg IM or slow IV; may repeat every 6 or 8 hours, up to 3 or 4 times (MSF).",
    frequency="may repeat every 6 or 8 hours, up to 3 or 4 times (MSF)", duration="until able to take prednisolone by mouth",
    warnings=HC_W, sources=[HC_SRC], status="Provisional",
    seek_help=["Severe allergic reaction: epinephrine first and get help."],
    field_notes=["Provisional: single source (MSF)."],
))

# =============================================================== RINGER LACTATE
RL_NAMES = ["Ringer's lactate", "lactated Ringer's", "Hartmann's solution", "RL", "LR", "IV fluids"]
RL_SRCS = [S("MSF Clinical guidelines: Dehydration (WHO Treatment Plan C)", "dehyd",
             "Children < 1 year: 30 ml/kg over 1 hour, then 70 ml/kg over 5 hours. Children >= 1 year and adults: 30 ml/kg over 30 minutes, then 70 ml/kg over 2 1/2 hours. Repeat once if radial pulse remains weak or absent after first bolus. If RL not available, 0.9% sodium chloride can be used." + FX),
           S("MSF Management of a measles epidemic, Appendix 14: Plan C rehydration (WHO)", "app14",
             "< 12 months: 30 ml/kg over 1 hour, then 70 ml/kg over 5 hours; >= 12 months: 30 ml/kg over 30 minutes, then 70 ml/kg over 2 1/2 hours; repeat the first 30 ml/kg if radial pulse remains weak or absent" + FX)]
RL_CI = ["Severe malnutrition: do NOT use this plan - different protocol (MSF).",
         "MSF prefers 0.9% sodium chloride over Ringer lactate in head injury, severe kidney or liver failure, diabetes, high potassium, metabolic alkalosis."]
RL_W = ["Volumes are ml of fluid per kg (not mg) - multiply by weight in kg (the calculator does not do this).",
        "Check signs of dehydration and vital signs every 15-30 minutes; watch urine and for fluid overload (MSF Appendix 14).",
        "Start ORS as soon as the person can drink (often within 2 hours) (MSF).",
        "Shock from other causes (bleeding, infection, anaphylaxis): separate shock volumes not read this round (GAP)."]
entries.append(E(
    id="ringer_lactate_severe_dehydration_infant", name="Ringer lactate", alternative_names=RL_NAMES, route="IV",
    indication="severe dehydration (WHO Plan C): baby under 12 months",
    min_age_years=0, max_age_years=0.99, newborn_ok=True,
    fixed_dose="Under 12 months: 30 ml per kg over 1 hour, then 70 ml per kg over 5 hours (total 100 ml/kg in 6 hours). Repeat the first 30 ml/kg once if the pulse at the wrist stays weak or absent. No Ringer lactate: 0.9% sodium chloride.",
    frequency="once (Plan C course)", duration="6 hours, then reassess",
    contraindications=RL_CI, warnings=RL_W + ["Newborns: sources give no separate newborn line (under 12 months band covers them as written)."],
    seek_help=["Severe dehydration in a baby is an emergency: get help."],
    sources=RL_SRCS, status="Verified",
    field_notes=["Verified: MSF CG Dehydration (Tier 1) and MSF Appendix 14 reproducing WHO Plan C (Tier 1) agree. Note both are MSF-hosted; the Appendix is WHO's plan.",
                 "100 ml/kg and 6 hours totals: writer arithmetic (30+70; 1+5)."],
))
entries.append(E(
    id="ringer_lactate_severe_dehydration", name="Ringer lactate", alternative_names=RL_NAMES, route="IV",
    indication="severe dehydration (WHO Plan C): 12 months and over and adults",
    min_age_years=1, newborn_ok=False,
    fixed_dose="12 months and over and adults: 30 ml per kg over 30 minutes, then 70 ml per kg over 2 1/2 hours (total 100 ml/kg in 3 hours). Repeat the first 30 ml/kg once if the pulse at the wrist stays weak or absent. No Ringer lactate: 0.9% sodium chloride.",
    frequency="once (Plan C course)", duration="3 hours, then reassess",
    contraindications=RL_CI, warnings=RL_W,
    seek_help=["Severe dehydration is an emergency: get help."],
    sources=RL_SRCS, status="Verified",
    alternative_doses=[A("Blood loss (different use): adults", "replacing blood lost, adults, loss not over 1500 ml, heart and kidneys normal", "rl",
                         "Give 3 times the lost volume only if blood loss does not exceed 1500 ml in adults and cardiac and renal function are not impaired." + FX,
                         fixed_dose="3 times the volume of blood lost, only if loss is not over 1500 ml and heart and kidneys are normal (MSF)",
                         min_age=18, covers=False)],
    field_notes=["Verified: as infant entry.", "100 ml/kg and 3 hours totals: writer arithmetic."],
))

for e in entries:
    if e.get("doses_per_day") is None and "doses_per_day" in e:
        del e["doses_per_day"]

json.dump(entries, open(OUT, "w"), indent=1, ensure_ascii=False)
print(len(entries), "entries")
