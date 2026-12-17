import os
import csv, glob, re, sys, collections
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
import os
B = os.path.dirname(os.path.abspath(__file__))
EV = {'RV': 'recovered/d08959fa-review.md', 'GA': 'planning/GAP_AUDIT.md', 'SAT': 'recovered/7becf8be-saturation2.txt',
      'AN': 'recovered/03a0f674-anchors_check.md', 'EX': 'docs/EXCLUDED_TOPICS.md', 'RG': 'planning/regions.psv'}
DOMFIX = {'Farm and homestead safety': 'Farm and workshop safety', 'NEW': None}

def ev(s):
    s = s.strip()
    if s == 'C': return 'reconstructed'
    for k, v in EV.items():
        s = re.sub(r'\b%s\b' % k, v, s)
    return s

def reg(sub, flag='N'):
    return 'Yes' if ('(Regional)' in sub or flag == 'Y') else 'No'

rows = []  # dict: id, dom, sub, cov, p, reg, src, ev, rank
def add(**r):
    rows.append(r)

# 1. batch R1 rows keep ids
R1RANK = {'H001':3,'H002':4,'H003':3,'H004':3,'H005':3,'H006':4,'H007':3,'H008':3,'H009':2,'H010':2,'H011':2,'H012':3,
 'H013':2,'H014':3,'H015':3,'H016':3,'H017':3,'H018':3,'H019':3,'H020':3,'H021':3,'H022':4,'H023':3,'H024':4,'H025':3,
 'H026':3,'H027':3,'H028':4,'H029':3,'H030':3,'H031':4,'H032':3,'H033':2,'H034':3,'H035':3,'H036':4,'H038':3,'H039':4,
 'H040':4,'H041':4,'H042':3,'H043':2,'H044':2,'H045':2,'H046':2,'H047':3,'H048':3,'H049':3}
R1DOM = {'H034': 'Farm and workshop safety', 'H017': 'Farm and workshop safety', 'H018': 'Farm and workshop safety'}
R1EXTRA = {'H024': '; H037 (add_expert.psv "Rendering fats") merged here',
           'H025': '; merged add_expert.psv "Fuel-efficient stoves and solar cookers"',
           'H036': '; merged add_year.psv "Corrosion protection" (salt air, solar hardware)',
           'H004': '; overlaps H035 (review: keep K167 drop K076)', 'H035': '; overlaps H004',
           'H033': '; overlaps H010 (review: dup K097/K104)', 'H034': '; overlaps H017; review K517/K519: keep workshop focus'}
srcfile = {}
with open(f'{REPO}/cards/batchR1_input.psv') as f:
    rd = list(csv.reader(f, delimiter='|'))
for r in rd[1:]:
    i, dom, sub, cov, p, src, notes = r
    if i == 'H037': continue
    m = re.search(r'from (planning/\S+|gap_rows)', notes)
    e = m.group(1) if m else 'cards/batchR1_input.psv'
    if e == 'gap_rows': e = 'planning/gap_rows.psv'
    add(id=i, dom=R1DOM.get(i, dom), sub=sub, cov=cov, p=p, reg=reg(sub, 'Y' if 'Regional' in sub else 'N'),
        src=src, ev=e + ' (batch R1)' + R1EXTRA.get(i, ''), rank=R1RANK[i])
r1subs = {r['sub'].lower() for r in rows}
# gap_rows regional
for i in ('H043', 'H047', 'H049'):
    for r in rows:
        if r['id'] == i: r['reg'] = 'Yes'

# 2. add_* files
MERGE_SKIP = {'rendering fats', 'corrosion protection', 'fuel-efficient stoves and solar cookers',
              'major surgical emergencies', 'erosion control and hillside terracing', 'windbreaks and shelterbelts (regional)',
              'distilling alcohol'}
mushroom_seen = False
OVR = {
 'major emergency surgery': dict(p='P1', rank=3, cov='Appendicitis, bowel obstruction, strangulated hernia, ectopic pregnancy, C-section, amputation, chest drains, abdominal trauma; deciding when to operate',
        ev_add='; merged add_year.psv "Major surgical emergencies"; recovered/d08959fa-review.md K029 -> P1'),
 'erosion control and soil conservation (regional)': dict(ev_add='; merged add_year.psv "Erosion control and hillside terracing"'),
 'shelterbelts and windbreaks (regional)': dict(ev_add='; merged add_expert.psv "Windbreaks and shelterbelts"'),
 'distillation': dict(ev_add='; merged add_year.psv "Distilling alcohol"'),
 'seaweed and marine fertilizers (regional)': dict(dom='Soil and crops', ev_add='; moved per review K313 -> 10'),
 'camp and group sanitation': dict(dom='Sanitation and waste', ev_add='; moved per review K080 -> 33'),
 'receiving newcomers and displaced groups': dict(p='P1', rank=2, ev_add='; review K459 -> P1 (screening lives in "Newcomer health screening")'),
 'famine, severe malnutrition and refeeding': dict(p='P1', rank=3, ev_add='; review K087 -> P1'),
 'genealogy and vital records': dict(ev_add='; review keep K418 drop K416'),
 'oral history and storytelling': dict(ev_add='; review keep K514 drop K475 (recording elders\' skills)'),
 'community justice': dict(ev_add='; recovered/7becf8be-saturation2.txt K458 theft scenario'),
 'mutual aid and cooperatives': dict(ev_add='; recovered/7becf8be-saturation2.txt K463 co-op scenarios'),
 'sustainable game and fish harvest': dict(cov='Population signs, harvest limits and seasons without wildlife agencies; carrying capacity and depletion when every household hunts the same range',
        ev_add='; planning/GAP_AUDIT.md K166 merged'),
 'basic industrial chemicals': dict(cov='Potash and soda ash; sulfuric acid and chlorine are excluded (see docs/EXCLUDED_TOPICS.md)',
        ev_add='; covers trimmed to library limits'),
 'making antiseptics and simple drugs': dict(cov='Distilled alcohol, honey dressings, salt solutions; growing mould antibiotics is excluded (docs/EXCLUDED_TOPICS.md)',
        ev_add='; covers trimmed to library limits'),
 'roofing from local materials (regional)': dict(ev_add='; review K205/K211 split: this row = making roofs'),
 'library catalog and index': dict(ev_add='; review K419 -> 44'),
}
for fn in ('add_year', 'add_expert', 'add_r5'):
    with open(f'{REPO}/planning/{fn}.psv') as f:
        rd = list(csv.reader(f, delimiter='|'))
    for r in rd[1:]:
        dom_n, dom, sub, cov, p, typ, anchor, era, why = r
        key = sub.lower()
        if key in r1subs or key in MERGE_SKIP: continue
        if key == 'mushroom cultivation':
            if fn == 'add_year': continue
            ev_add = '; merged add_year.psv "Mushroom cultivation"'
        else: ev_add = ''
        if key in r1subs: continue
        dom = DOMFIX.get(dom, dom) or dom
        o = OVR.get(key, {})
        add(id=None, dom=o.get('dom', dom), sub=sub, cov=o.get('cov', cov), p=o.get('p', p), reg=reg(sub),
            src=anchor, ev=f'planning/{fn}.psv' + ev_add + o.get('ev_add', ''), rank=o.get('rank', 3))

# 3. hand rows
for fn in sorted(glob.glob(f'{B}/rows*.txt'), key=lambda s: int(re.search(r'rows(\d+)', s).group(1))):
    dom = None
    for line in open(fn):
        line = line.rstrip('\n')
        if not line.strip(): continue
        if line.startswith('# '): dom = line[2:].strip(); continue
        sub, cov, p, rg, src, e, rk = line.split('|')
        add(id=None, dom=dom, sub=sub, cov=cov, p=p, reg=reg(sub, rg), src=src or 'To identify', ev=ev(e),
            rank=int(rk) if rk.strip() else 3)

# dup check
c = collections.Counter(r['sub'].lower() for r in rows)
d = [k for k, v in c.items() if v > 1]
if d: print('DUPS', d); sys.exit(1)
for r in rows:
    assert '|' not in r['cov'] + r['src'] + r['ev'], r

# order: P1 by rank, then P2, P3 grouped by domain order
domorder = []
for r in rows:
    if r['dom'] not in domorder: domorder.append(r['dom'])
pk = {'P1': 0, 'P2': 1, 'P3': 2}
REAL = ['Water','Sanitation and waste','Heating, cooling and ventilation','Emergency and trauma care','Public health and infectious disease',
 'Food preservation and storage','Fire safety and wildfire','Nutrition','General and long-term medicine','Medicines and pharmacy',
 "Women's health, pregnancy and birth",'Children and parenting','Soil and crops','Food processing and cooking','Livestock','Veterinary care',
 'Homestead planning and design','Home and property security','Governance, law and conflict','Disasters and emergencies','Mental health and resilience',
 'Woodworking, forestry and lumber','Energy and power','Communications','Farm and workshop safety','Hunting, trapping and butchering','Fish and aquaculture']
def dk(d): return REAL.index(d) if d in REAL else 100 + domorder.index(d)
rows.sort(key=lambda r: (pk[r['p']], r['rank'] if r['p'] == 'P1' else 0, dk(r['dom']) if r['p']=='P1' else domorder.index(r['dom'])))
n = 50
for r in rows:
    if r['id'] is None:
        r['id'] = f'H{n:03d}'; n += 1
with open(f'{REPO}/planning/master_list.psv', 'w') as f:
    f.write('ID|Domain|Subcategory|Covers|Priority|Regional|Best source|Evidence\n')
    for r in rows:
        f.write('|'.join([r['id'], r['dom'], r['sub'], r['cov'], r['p'], r['reg'], r['src'], r['ev']]) + '\n')
cp = collections.Counter(r['p'] for r in rows)
print(len(rows), dict(cp))
print('evidence-based', sum(1 for r in rows if r['ev'] != 'reconstructed'), 'reconstructed', sum(1 for r in rows if r['ev'] == 'reconstructed'))
dc = collections.Counter(r['dom'] for r in rows)
for k, v in sorted(dc.items(), key=lambda x: x[1]): print(v, k)
