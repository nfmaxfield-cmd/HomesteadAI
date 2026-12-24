# Gap-fill brief (owner 2026-12-24 11:04: "fill the most important gaps")

Read /home/claude/homesteadai/CLAUDE.md first and follow it exactly. You are a WRITER (new records) and also check your own work against the page before saving.
Your list: cards/gap_pass/gN.txt (id|path|title) — high-risk cards with the most open GAP records.
For each card, in list order:
1. Read the card and its GAP records. Pick the GAPs that matter most for safety (STOP/WARN-level missing dangers first, then the PRIMARY/BACKUP method steps, then numbers).
2. Find Tier 1/2 sources on approved domains (WebSearch first, fetch the URL exactly as returned) and read them verbatim.
3. Write new records (FACT/STEP/WARN/STOP/DONT) with [n] and new SRC lines. Never write a number not read on an opened page. Show conflicting figures with use + note. Label adaptations/inferences. Medicine doses and dose timings: NEVER on cards — add the sourced text to tools/data/MEDICINE_NEEDS.md (dated section "2026-12-24 gap-fill") and leave a GAP pointer. Library limits (CLAUDE.md, docs/EXCLUDED_TOPICS.md) — e.g. H778 no load data, no weapon content anywhere.
4. Narrow or close the GAP record (edit its text to say what is still missing; delete a GAP only when fully covered, with a VET2 line saying so).
5. Re-derive status. Add "VET2 | gap-fill 2026-12-24 | x gaps closed, y narrowed; status S | lead gN". New records are writer work: also add "VET2 | needs first vet (gap-fill)".
Depth over breadth: fully fill the important gaps on 3–5 cards rather than one record on each of 10.

Web: approved main domains only (grep cards/approved_sites.txt before EVERY fetch; subdomains count); no PDF URLs with query strings; no off-domain redirects; never curl; skip anything needing a permission prompt. Budget per batch: 15 searches, 22 fetches.
Git: pull first (on "Cannot rebase onto multiple branches" use `git fetch -q origin main && git rebase -q --autostash FETCH_HEAD`); back up to /home/claude/scratch/gapfill/backup_N/; log to cards/gap_pass/gN.psv (card | gap | outcome | sources); lint `python3 tools/lint_cards.py --out /tmp/lint_gN` (0 errors); commit after each card (only your files), push with `git -c push.negotiate=true push -q origin main`. Never commit LINT_REPORT.md, lint_report.psv, COVERAGE.md or other agents' files.
Report leanly: commit ids; per card gaps closed/narrowed and key new facts; sites needing approval.
