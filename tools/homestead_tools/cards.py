"""Card library reading and keyword search (stdlib only, works offline).

Cards are text files cards/<batch>/<ID>.md, one record per line:
    TYPE | label | text | source/notes
Line 1:  CARD | <ID> | <title> | status <Verified|Provisional|Unverified>

Folders:
- cards folder: env HOMESTEAD_CARDS, else <repo>/cards (two levels above this package).
- index file:   env HOMESTEAD_CARDS_INDEX, else <tool data folder>/cards_index.json,
  where the tool data folder is env HOMESTEAD_TOOLDATA, else tools/data.
The index is optional. Any card whose file is new, gone, or changed (size or
modified time) since the index was built is re-read from its file, so a stale
index never hides an edit.
"""
import glob
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
INDEX_VERSION = 1

CARD_STATUS_MEANINGS = {
    "Verified": "Every critical fact on this card has two agreeing Tier 1/2 sources that were opened.",
    "Provisional": "At least one critical fact rests on one source only, or sources disagree and "
                   "both are shown. Use with care.",
    "Unverified": "Not yet checked against opened sources. Treat every number as unconfirmed.",
}
FLAG_MARKS = ("[unsupported", "[unverified")

STOPWORDS = {
    "a", "an", "the", "and", "or", "of", "to", "in", "on", "for", "with", "is", "are", "be",
    "it", "my", "i", "we", "our", "do", "does", "how", "what", "when", "where", "which", "who",
    "can", "should", "at", "by", "from", "as", "if", "this", "that", "me", "you", "your", "much",
    "many", "there", "about", "into", "than", "then", "so", "no", "not", "get", "has", "have",
}
TYPE_WEIGHT = {"CARD": 6, "ASKS": 3, "STOP": 2, "DONT": 2, "WARN": 2, "DECIDE": 2,
               "TOOL": 2, "STEP": 1.5, "FACT": 1.5}
CARD_ID_RE = re.compile(r"^H\d{3}[a-z]?$", re.I)


# ------------------------------------------------------------------ paths
def cards_dir():
    d = os.environ.get("HOMESTEAD_CARDS")
    if d:
        return d
    return os.path.join(os.path.dirname(os.path.dirname(HERE)), "cards")


def tooldata_dir():
    d = os.environ.get("HOMESTEAD_TOOLDATA")
    if d:
        return d
    return os.path.join(os.path.dirname(HERE), "data")


def index_path():
    return os.environ.get("HOMESTEAD_CARDS_INDEX") or os.path.join(tooldata_dir(), "cards_index.json")


def card_files(root=None):
    root = root or cards_dir()
    files = glob.glob(os.path.join(root, "*", "H*.md")) + glob.glob(os.path.join(root, "H*.md"))
    return sorted(f for f in files if CARD_ID_RE.match(os.path.splitext(os.path.basename(f))[0]))


# ------------------------------------------------------------------ parsing
def split_record(line):
    parts = [p.strip() for p in line.split("|")]
    if len(parts) > 4:  # a '|' inside the text: keep the last field as source
        parts = parts[:2] + [" | ".join(parts[2:-1]), parts[-1]]
    while len(parts) < 4:
        parts.append("")
    return parts


def parse_card(path, root=None):
    root = root or cards_dir()
    with open(path, encoding="utf-8", errors="replace") as f:
        lines = [ln.rstrip("\r\n") for ln in f]
    records = [ln for ln in lines if ln.strip()]
    card_id = os.path.splitext(os.path.basename(path))[0]
    title, status = "", "Unverified"
    if records and records[0].startswith("CARD"):
        p = split_record(records[0])
        card_id = p[1] or card_id
        title = p[2]
        m = re.search(r"status\s+(Verified|Provisional|Unverified)", p[3], re.I)
        status = m.group(1).capitalize() if m else "Unverified (no status on line 1)"
    asks = [split_record(r)[2] for r in records if r.startswith("ASKS")]
    flagged = sum(1 for r in records if any(mk in r.lower() for mk in FLAG_MARKS))
    st = os.stat(path)
    return {
        "id": card_id, "title": title, "status": status,
        "path": os.path.relpath(path, root).replace("\\", "/"),
        "asks": asks, "record_count": len(records), "flagged_records": flagged,
        "size": st.st_size, "mtime": int(st.st_mtime), "records": records,
    }


# ------------------------------------------------------------------ index
def build_index(root=None, out=None):
    root = root or cards_dir()
    out = out or index_path()
    cards = [parse_card(f, root) for f in card_files(root)]
    data = {"index_version": INDEX_VERSION, "card_count": len(cards),
            "status_meanings": CARD_STATUS_MEANINGS, "cards": cards}
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    tmp = out + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False)
    os.replace(tmp, out)
    return data


def _read_index():
    try:
        with open(index_path(), encoding="utf-8") as f:
            idx = json.load(f)
    except (OSError, ValueError):
        return {}
    if idx.get("index_version") != INDEX_VERSION:
        return {}
    return {c["path"]: c for c in idx.get("cards", []) if isinstance(c, dict) and "path" in c}


def _fresh(c, st):
    return bool(c) and "records" in c and c.get("size") == st.st_size and c.get("mtime") == int(st.st_mtime)


_MEM = {}  # (root, index path) -> {rel path: card}; kept while the server runs


def load_cards(root=None):
    """All cards as parsed dicts. Uses memory, then the index, where they match the files on disk."""
    root = root or cards_dir()
    mem = _MEM.setdefault((os.path.abspath(root), index_path()), {})
    cached = None
    cards = []
    for path in card_files(root):
        rel = os.path.relpath(path, root).replace("\\", "/")
        try:
            st = os.stat(path)
        except OSError:
            continue
        c = mem.get(rel)
        if not _fresh(c, st):
            if cached is None:
                cached = _read_index()
            c = cached.get(rel)
        if _fresh(c, st):
            cards.append(c)
        else:
            c = parse_card(path, root)
            cards.append(c)
        mem[rel] = c
    return cards


# ------------------------------------------------------------------ search
def _stem(w):
    for suf in ("ing", "es", "ed", "s"):
        if len(w) > len(suf) + 3 and w.endswith(suf):
            return w[: -len(suf)]
    return w


def _terms(text):
    return [_stem(w) for w in re.findall(r"[a-z0-9]+", str(text).lower()) if w not in STOPWORDS]


_TERM_CACHE = {}


def _line_terms(line):
    w = _TERM_CACHE.get(line)
    if w is None:
        w = _TERM_CACHE[line] = frozenset(_terms(line))
    return w


def _line_hits(qterms, line):
    words = _line_terms(line)
    return {t for t in qterms if t in words or (len(t) >= 4 and any(w.startswith(t) for w in words))}


def search(query, limit=10, max_lines=8, root=None):
    qterms = list(dict.fromkeys(_terms(query)))
    qid = str(query).strip().upper()
    results = []
    for c in load_cards(root):
        if c["id"].upper() == qid:
            results.append((1e9, c, c["records"][:max_lines]))
            continue
        if not qterms:
            continue
        score, covered, hits = 0.0, set(), []
        for i, r in enumerate(c["records"]):
            h = _line_hits(qterms, r)
            if not h:
                continue
            w = TYPE_WEIGHT.get(r.split("|", 1)[0].strip(), 1)
            s = w * len(h) * (1 + len(h) / len(qterms))
            score += s
            covered |= h
            hits.append((s, i, r))
        if not hits:
            continue
        score *= (len(covered) / len(qterms)) ** 2  # cards matching every word rank first
        hits.sort(key=lambda x: (-x[0], x[1]))
        results.append((score, c, [r for _, _, r in sorted(hits[:max_lines], key=lambda x: x[1])]))
    results.sort(key=lambda x: (-x[0], x[1]["id"]))
    out = []
    for score, c, lines in results[: max(1, int(limit))]:
        out.append({"card_id": c["id"], "title": c["title"], "status": c["status"],
                    "status_note": CARD_STATUS_MEANINGS.get(c["status"], ""),
                    "flagged_records": c.get("flagged_records", 0),
                    "score": round(score, 2), "matching_lines": lines})
    return out


def get_card(card_id, root=None):
    key = str(card_id).strip().upper()
    for c in load_cards(root):
        if c["id"].upper() == key or os.path.splitext(os.path.basename(c["path"]))[0].upper() == key:
            return c
    return None
