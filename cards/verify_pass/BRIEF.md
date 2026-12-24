# Verified-push brief (owner 2026-12-24: after marks + second vets, "continue with the rest")

Goal: move high-risk cards (medicine, first aid, poisons, birth/infant, water safety, canning, CO) toward **Verified**: every CRITICAL fact (STOP/WARN/DONT, every number, PRIMARY/BACKUP method, TOOL dose pointers) backed by two agreeing, opened Tier 1/2 sources from DIFFERENT publishers (same publisher family = one; WHO + WHO-PQ = one; a copy on a document library = its original publisher).

Read /home/claude/homesteadai/CLAUDE.md first and follow it exactly. You act as a second vetter.
For each card in your list (cards/verify_pass/pNN.txt, id|path|title):
1. List its critical facts and which already have two independent publishers.
2. For the single-source ones, find a second independent Tier 1/2 source on an approved domain (WebSearch first, fetch exactly as returned) and read it verbatim. Agrees → attach [n]. Differs → keep both with use + note (stricter labelled only when same use and quantity). Never drop a sourced figure; never write a number not read on an opened page. Medicine doses ONLY via TOOL drug_dose records matching tools/data/drug_doses.json — do not edit the dose table.
3. Re-derive status. Set **Verified** only if every critical fact now meets the rule; otherwise stay Provisional and add a GAP-style VET2 note listing which critical facts are still single-source.
4. Add "VET2 | verify pass 2026-12-24 | x facts newly two-sourced; y still single; status S | lead pNN".
Prioritise depth on a few cards over shallow passes on all: better 4 cards Verified than 10 half-done. Cards you can't reach get a VET2 "not reached (budget)".

Web: approved main domains only (grep cards/approved_sites.txt before EVERY fetch; subdomains count); no PDF URLs with query strings; no off-domain redirects; never curl; skip anything needing a permission prompt. Budget per batch: 25 fetches, 15 searches. Append wanted unapproved domains to cards/needs_approval.txt.

Git: pull first (`git pull -q --rebase --autostash origin main`; on "Cannot rebase onto multiple branches" use `git fetch -q origin main && git rebase -q --autostash FETCH_HEAD`). Back up to /home/claude/scratch/verify/backup_NN/. Log to cards/verify_pass/pNN.psv (card | critical facts | newly two-sourced | still single | status old->new). Lint `python3 tools/lint_cards.py --out /tmp/lint_pNN` (0 errors). Commit after each card: ONLY your files, then push (`git -c push.negotiate=true push -q origin main`). Never commit LINT_REPORT.md, lint_report.psv, COVERAGE.md or other agents' files.

Report leanly: commit ids; per card status old->new; facts newly two-sourced; what blocks Verified; sites needing approval.

## Lead rulings added 2026-12-24 ~09:45
- Never leave a sourced figure, warning or method off a card to reach Verified. Purely descriptive figures that drive no action may be labelled "background (not used for action)" and are not critical.
- Medicine doses AND dose timings/intervals go only via the dose table (record as a GAP for the dose table).
- Publisher families: MedlinePlus, NIMH, NIH institutes = one family (NIH); CDC = HHS but counted separately from NIH only if its text is not copied from NIH. StatPearls on NCBI Bookshelf = StatPearls Publishing (its own publisher, document-library rule), not NIH. NY DOH + NY DEC = one (NY State). WHO + WHO-PQ = one.
- Wave 2 batches q00+ are cards an earlier verify batch did not reach; aim 3–4 cards each, closest to Verified first.
