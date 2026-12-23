# Card brief (rebuild, from 2026-12-17)

Read /home/claude/homesteadai/CLAUDE.md first: its card format, status rules, owner rules, library limits and web rules all apply.

## Writer job
- Write each assigned card to cards/<batch>/<ID>.md. Line 1: `CARD | <ID> | <title> | status Unverified`.
- Row details: the batch input .psv (Domain, Subcategory, Covers, Priority, Best source, Notes). Best source is a starting point, not a limit.
- Shape of a good card (about 30-70 records): ASKS (questions a family would ask that this card answers), the PRIMARY method and the BACKUP, FACT/STEP records with planning numbers, WARN/STOP/DONT for every danger, NEED (gear and supplies), DECIDE (choices with the rule for choosing), EXAMPLE (a worked example), GAP (what no opened source covers), SEE (related cards by ID or topic), SRC list ([1], [2] ... with title, publisher, year, URL, tier).
- Tiers: 1 = government, WHO/MSF, university extension, peer-reviewed; 2 = established professional bodies, manufacturers' manuals, recognised field manuals; 3 = everything else (lead only, never sole support).
- Every number and every STOP/DONT must cite a source you opened, with the figure as printed. Your own reasoning is labelled "writer adaptation".
- Reasoned conclusions are welcome (owner 12-23): where no source covers a point, you may infer it from facts you DID source, as long as the logic is sound. Label it `inference:` and name the facts it rests on, e.g. "inference from [1] (rabies is fatal once symptoms start) and [2] (vaccine must be given before symptoms): give it as early as possible". Arithmetic from sourced numbers is fine and labelled the same way. Do not invent a new number, and never infer a medicine dose (doses come only from the dose table).
- Sources disagree: show ALL of them (owner 12-17: the reader is the offline AI, so include all info even when it conflicts), each with source, use and a note on the difference; label the stricter one ONLY for the same use and same quantity. Never drop a sourced figure to resolve a conflict.
- Medicines: the dose table is being rebuilt. Write `TOOL | drug_dose | <medicine>, <use> | dose from the table only` and never a dose number on the card.
- "(Regional)" rows: cover US and Canadian regions; where rules differ by state/province say so.
- Realism: this is for a family on an off-grid homestead after a rule-of-law breakdown. Say what actually feeds, protects or heals them, and what is marginal.
- Library limits: no weapon-making, explosives, illegal modification, traps meant to injure people, reloading load data, powder or primers. Community defence = organisation, communication, de-escalation and law only.

## Web
**HARD RULE (broken twice on 12-17): before EVERY fetch, check the domain is in cards/approved_sites.txt (`grep -i <domain> cards/approved_sites.txt`). Not there = do NOT open it, not even a copy or mirror of an approved document. Log it to needs_approval and move on. Facts from an unapproved page may not appear on a card, even as a GAP note.**
WebSearch first, then fetch the URL exactly as the search returned it. Approved domains only (cards/approved_sites.txt, subdomains of an approved domain count). For any needed but unapproved site, append `<batch> | <ID> | <domain> | <url> | <why>` to cards/needs_approval.txt and move on. Never curl. Stay within your search budget; fetches of URLs you already have are free.

## Output and backup
Append one line per card to cards/<batch>/writer_log.psv: ID|records|main sources|key GAPs|searches used. When done: `git -C /home/claude/homesteadai pull --rebase -q`, add your files, commit (message ending with the two lines below) and `git -C /home/claude/homesteadai -c push.negotiate=true push origin main`. If the push is rejected, pull --rebase and push again.

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01SeLcg2StFEYaroRb5RhRb5

## First vetter job
- Labelled inferences: check that each one follows from the facts it names; mark `[inference does not follow: reason]` if it does not. Do not mark a sound inference [unsupported].
- You did not write these cards. Re-open every cited source and check every number, STOP/DONT/DECIDE and quote. Never delete a record: mark it `[unsupported: reason]` or `[unverified: reason]`, or turn it into a GAP. Fix wrong numbers/wording to what the source prints (log each fix).
- Check every "stricter" choice compares the SAME use and quantity. Check Tier 3 is never sole support. Split records over about 300 characters.
- Old card IDs (K###) in SEE lines are dead links: replace with H### ids from cards/batchR1_input.psv or planning/master_list.psv where the topic exists, otherwise name the topic in words.
- Set line-1 status (weakest critical fact: Verified only with two agreeing Tier 1/2 sources you opened). Add `VET | first <date> | ...` records listing what you checked and changed. List dangers the second vetter should add.
- Log one line per card to cards/<batch>/vetting_<group>.psv: ID|status|claims checked|errors found|errors fixed|first|note. Backups of cards before editing go under /home/claude/scratch/<batch>_v1/.

## Second vetter job (high-risk cards)
- Re-check every critical number and every STOP/DONT/DECIDE from scratch against the sources; do not trust the first vetter's VET lines. You MAY remove unsupported records (but keep a labelled inference whose logic follows from the cited facts; remove or fix it only if the logic does not follow) and resolve [unverified] marks either way.
- Add the dangers the first vetter listed, from approved sources (many sites were approved 12-17: canada.ca, epa.gov, osha.gov, usda.gov, fema.gov, ready.gov, hesperian.org, merckvetmanual.com, psu.edu, nchfp via uga.edu, chemm needs approval). Use newly approved sources to close GAPs where cheap.
- Check every "stricter" choice is the same use and quantity. Status = weakest critical fact; never upgrade past what you verified.
- Add `VET2 | second <date> | ...` records; log to cards/<batch>/vetting2_<group>.psv. Backups under /home/claude/scratch/<batch>_v2/<group>/.
