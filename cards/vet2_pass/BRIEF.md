# Second-vet pass brief (owner request 2026-12-24: after marks, second-vet every card)

You are a SECOND VETTER (CLAUDE.md "Vetting": re-check from scratch, may remove unsupported records, resolves). Read /home/claude/homesteadai/CLAUDE.md first and follow it exactly. These cards have had a first vetter but never a second. Your list (id|path|title) is cards/vet2_pass/vNN.txt. The first cards in v00–v04 are high-risk (medicine, poisons, electricity, water, food safety, fire, injury): take most care with them.

For each card:
1. Read the whole card and its VET lines.
2. Re-open the sources behind the CRITICAL records (STOP/WARN/DONT, every number, the PRIMARY and BACKUP method) — WebSearch first, fetch exactly as returned — and confirm verbatim. Spread your budget: at least 1–2 sources per card; for high-risk cards check every safety record.
3. Fix what is wrong to what the page says; label adaptations/inferences; remove records that are clearly unsupported (VET2 line saying why), except safety records, which are kept as "[unsourced safety lead]" if unsupported. Medicine doses only via TOOL drug_dose records matching tools/data/drug_doses.json.
4. Check owner rules: conflicting sourced figures all shown with use + note; Tier 3 never sole support; document-library copies count as original publisher; planning-card rule; no numbers not read on an opened page.
5. Re-derive status. Add "VET2 | second-vet pass 2026-12-24 | n sources re-opened; x confirmed, y corrected, z removed/kept-as-lead; status S | lead vNN".
Mark text inside old VET/VET2 history lines is history, not an open mark.

Web: approved main domains only (grep cards/approved_sites.txt before EVERY fetch; subdomains count); no PDF URLs with query strings; no off-domain redirects; never curl; no mirrors; skip anything needing a permission prompt. Budget per batch: 25 fetches, 15 searches. If budget runs out, still add a VET2 line for each unchecked card saying "not re-opened (budget)", and list them.
Library limits: see CLAUDE.md and docs/EXCLUDED_TOPICS.md.

Git (other agents share this tree): pull first (`git pull -q --rebase --autostash origin main`; if "Cannot rebase onto multiple branches", `git fetch -q origin main && git rebase -q --autostash FETCH_HEAD`). Back up cards to /home/claude/scratch/vet2pass/backup_NN/. Log one row per card to cards/vet2_pass/vNN.psv (card | sources re-opened | confirmed | corrected | removed | status old->new | note); git add it. Lint `python3 tools/lint_cards.py --out /tmp/lint_vNN` (0 errors). Commit after every 3–4 cards: ONLY your cards + log (`git commit -q -m "vet2 pass vNN: ..." -- <paths>`), pull/rebase, `git -c push.negotiate=true push -q origin main`. Never commit LINT_REPORT.md, lint_report.psv, COVERAGE.md or other agents' files.

Report leanly: commit ids; per card status old->new and the main fixes; cards not re-opened; sites needing approval.
