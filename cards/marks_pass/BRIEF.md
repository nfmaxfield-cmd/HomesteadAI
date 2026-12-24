# Mark-clearing brief (owner request 2026-12-24 07:54: finish all cards by ~14:00)

Note: mark text inside VET/VET2 history lines is history, not an open mark — leave those lines alone.

Goal: every open vetter mark — `[unverified...]`, `[unsupported...]`, `[incomplete...]` — on your batch's cards is RESOLVED, and each card's status is re-derived.

Read /home/claude/homesteadai/CLAUDE.md first and follow it exactly. You act as SECOND VETTER (re-check from scratch; may remove unsupported records; resolves marks).

For each mark:
1. Read the record, its source [n] and the card's VET/VET2 lines explaining the mark.
2. Re-open the source (WebSearch first, then fetch the URL exactly as returned) and read the claim verbatim.
   - Confirmed: remove the mark; quote the exact wording if short; note "confirmed 2026-12-24 marks pass".
   - Different: correct the record to what the page says (never invent a number).
   - Not on the page / page unopenable: try ONE other Tier 1/2 approved source. If found, re-source the record. If not: a safety record (STOP/WARN/DONT) is KEPT and converted to a labelled "[unsourced safety lead]" with the card status reflecting it; any other unsupported record becomes a GAP (move its text into a GAP record noting what's needed) or, if clearly wrong, is removed with a VET2 line saying why.
   - Medicine doses: only via TOOL drug_dose records matching tools/data/drug_doses.json; anything else becomes a GAP.
3. Marks that only need relabelling (adaptation/inference/arithmetic labels, same-publisher notes, length splits) need no fetch — just fix them.
Owner rules to remember: show all conflicting sourced figures with use + note; document-library copies count as the original publisher; planning cards may be Provisional; logic inferences allowed when labelled, no new numbers/doses by inference.
Status: re-derive (Verified only if every critical fact has two agreeing opened Tier 1/2 sources from different publishers; Tier 3 never sole support; status = weakest critical fact). Add one VET2 line per card: "VET2 | marks pass 2026-12-24 | N marks: x confirmed, y corrected, z to GAP, w removed; status S | lead batch NN".

Web: approved main domains only (grep cards/approved_sites.txt before EVERY fetch; subdomains count); never fetch PDF URLs with query strings; never follow off-domain redirects; never curl; no mirrors. Skip anything needing a permission prompt (treat as unopenable). Append unapproved domains you'd want to cards/needs_approval.txt. Budget per batch: at most 25 fetches, 15 searches. If budget runs out, resolve the rest without fetching where possible (relabel / GAP), and list what remains.
Library limits: no weapon-making, explosives, illegal modification, traps meant to injure people, reloading load data, powder/primer making; see docs/EXCLUDED_TOPICS.md.

Git (other agents share this tree):
- Start: `cd /home/claude/homesteadai && git pull -q --rebase --autostash origin main`
- Back up each card before editing to /home/claude/scratch/marks/backup_NN/
- Log one row per mark to cards/marks_pass/batchNN.psv (`card | record label | mark | outcome | source | note`); git add it.
- Lint: `python3 tools/lint_cards.py --out /tmp/lint_mNN` (0 errors).
- Commit after every 4–5 cards: ONLY your cards + log (`git commit -q -m "marks pass batch NN: ..." -- <paths>`), then `git pull -q --rebase --autostash origin main` and `git -c push.negotiate=true push -q origin main`.
- Never commit tools/data/LINT_REPORT.md, lint_report.psv, COVERAGE.md or other agents' files.

Report leanly: commit ids; marks total / confirmed / corrected / to GAP / removed / unresolved (list); status changes; sites needing approval.
