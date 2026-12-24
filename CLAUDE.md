# HomesteadAI — offline homestead AI and its vetted card library

Owner: Nick. Purpose: an offline AI plus library for a future off-grid homestead (shortlist: New England, New York or Michigan), for a scenario about 2 years out where the rule of law has broken down. Runs on a Dell Inspiron 16 5630 (16 GB, Windows 11) with LM Studio, AnythingLLM, Kiwix and the homestead-tools MCP server (see docs/build_instructions.md).

## Hard rule learned 2026-12-17
The whole library (575 cards, 90-entry dose table, tools, 615 approved sites) was lost when the cloud workspace was replaced, because it lived only there.
**Commit and push to this repo after every batch, every merge and every approval paste. Never leave work only in the cloud workspace.**

## Library limits (never cross)
No weapon-making, explosives, illegal modification, traps meant to injure people, reloading load data, or making powder or primers. Topics left out on purpose: docs/EXCLUDED_TOPICS.md. No opioids or other controlled substances in the dose table, with one exception the owner accepted before the 2026-12-17 loss: rectal diazepam for seizures (age-banded).

## Card format (v2)
One record per line: `TYPE | label | text | source/notes`. Types: CARD (line 1: id, title, status), ASKS, FACT, STEP, WARN, STOP, DONT, NEED, GAP, SEE, SRC, VET, VET2, WHY, VARIANT, DECIDE, ASK, EXAMPLE, TOOL. Keep records under about 300 characters.
Tiers: 1 = government, WHO/MSF, university extension, peer-reviewed; 2 = established professional bodies, manufacturers' manuals, recognised field manuals; 3 = everything else (lead only, never sole support).
Status: Verified (every critical fact has two agreeing Tier 1/2 sources that were opened), Provisional, Unverified. Tier 3 is never sole support. Status = weakest critical fact.
Lead with the realistic PRIMARY method and the BACKUP, and give planning numbers the sources support.

## Owner rules
- Where sources disagree on a dose, limit or safety number: show both. Name the stricter one as main ONLY when both are for the SAME use and the same quantity; different uses are labelled as different uses.
- A dose from a single source is Provisional.
- Owner may decide "both and notate the difference": then show both, neither ranked, with a note explaining the difference.
- (Owner, 2026-12-17) The reader is the offline AI, not a human: include ALL the information, even when sources conflict. Never drop a sourced figure, warning or method to resolve a conflict; keep every one with its source, the use it applies to and a note on how they differ (the stricter one may still be labelled as such). Do not ask the owner to pick between conflicting sources; ask only about things sources cannot settle (location, family facts, policy).
- (Owner, 2026-12-23) Where sources only say "don't" and the owner sets a last-resort policy (e.g. an excursion vaccine when no one can be reached), the card may carry it as a DECIDE labelled "owner policy", with the sourced warning and any sourced follow-up (e.g. repeat the dose) beside it. Owner policy never adds a number that was not read on an opened page.
- (Owner, 2026-12-23) Logic is allowed: where no source covers a point, a card may carry a conclusion inferred from sourced facts, labelled "inference" with the facts it rests on. Vetters check the logic and keep sound inferences. No new numbers and no medicine doses by inference.
- Never write a number that was not read on an opened page. Writer or vetter adaptations are labelled as such.
- Medicine doses on cards only via TOOL drug_dose records that match tools/data/drug_doses.json; anything else is a GAP.
- (Owner, 2026-12-24) Document libraries allowed: a copy hosted on a recognised library (SuSanA, SSWM, NCBI Bookshelf, Project Gutenberg and similar approved hosts) counts as the original publisher's source, credited to that publisher and noting where the copy was read. The "copy on library/other site - owner rule pending" marks are resolved by this.
- (Owner, 2026-12-24) Planning cards: a card whose PRIMARY/BACKUP are household planning choices no source can settle may be Provisional when every safety fact on it is sourced and every planning choice is clearly labelled (writer adaptation / owner policy).
- (Owner, 2026-12-24) Location shortlist: New England (CT, RI, MA, VT, NH, ME), New York or Michigan. Regional cards cover these states (Canada content may stay but is secondary).

## Vetting
Writer -> first vetter (never deletes; marks [unsupported]/[unverified] or turns into GAP) -> second vetter for high-risk cards (re-checks from scratch, may remove unsupported records, resolves). Medicine entries: two independent vetters before merge, then all tests.

## Web rules
Approved main domains only: cards/approved_sites.txt (owner approves via paste-back URL boxes; give all approvals in one box). Fetch rule: WebSearch first, then fetch the URL exactly as returned (never type or edit a URL). Never curl. Search budget: about 200 WebSearches per owner message, shared by all agents.

## Owner preferences that apply here
Lean reports; list tasks being started; time estimate before anything over 10 minutes; end every message with pending alerts; very specific steps for setup (walk through live); flag chosen numbers and whether a design of experiment would help; retype instructions rather than refer back; push quick changes without asking; time tracker TIME.md lives in nfmaxfield-cmd/tower-defense-rpg.

## Status
See RESUME.md.
