# Review of the post-check 21 code fixes (commit d286771), 2026-12-24

Independent review of the P1 and P2 fixes in `calc_safety.py`, compared with `calc_safety.before_postcheck21.py`. No web. Probes and outputs: `tools/data/staging/review_postcheck21/`.
**Verdict:** P2 is sound. P1 was right but too narrow: 5 real negations that route still gave **LEAD DOSE 3 mg**. I fixed it (R1) the same way as the post-check, as an anchored edit on `round21_build.py`, so the staged module is still the build output and live still equals it.
**After the fix:** `pytest`: **627 passed, 1 skipped** (599 + 28 new in `test_review_postcheck21.py`). Live calc_safety.py: 40f9336f… (was 30dd6eec…). Backups: `homestead_tools/calc_safety.before_review_postcheck21.py`, `staging/round21_build.before_review_postcheck21.py`. Table not touched.

## R1 (fixed): P1 missed a negation more than 2 words before the lead word
- **The bug:** P1 used `_negated_words`, which only looks 2 words back. The EC main use text contains "medicines or medication such as rifampicin or rifampin …", so these phrasings route and still **gave LEAD DOSE 3 mg** after P1:
  - "emergency contraception, no medicines such as rifampin"
  - "… no drugs such as rifampin"
  - "… no medication or rifampin"
  - "… no medicines or rifampin"
  - "… no medication such as rifampin or efavirenz"
  - "… rape no drugs such as rifampin"
- **The fix:** a new helper, `_clause_negated_words`, used only for `lead_if_any_word`. It counts no/without/non **anywhere earlier in the same clause**. A comma, semicolon or full stop ends the clause. `_negated_words`, with its 2-word window, is unchanged for `requires_any_word` (the wound veto).
- **What the fix costs:** "no vomiting on phenytoin" (no comma) goes from LEAD to CHECK. CHECK still points to the 3 mg dose, which meets the rule ("lead, or at least CHECK"). "no vomiting, on carbamazepine" still leads.
- **Compare, post-check module vs fixed** (`cmp.py`, `cmp.txt`): 16,548 calls (all 7 EC names, the round's phrasings plus mine, a 1-in-25 sample of other names, with and without strengths). **252 changed.** All of them are the 5 negations above plus "no vomiting on phenytoin", going from LEAD to CHECK, 42 each. Nothing else changed.

## P1: the phrasings you asked about
These are the results after R1. "Decision" is the lead logic run on the text directly; "routes" shows whether a real call reaches the EC entry.

| phrasing (after "emergency contraception, ") | before P1 | P1 | R1 | routes? |
|---|---|---|---|---|
| no rifampin but on efavirenz | LEAD | CHECK | CHECK | no ("but" isn't in the use text) |
| not without rifampin | CHECK | CHECK | CHECK | no |
| rifampin, no | CHECK | CHECK | CHECK | yes |
| no, on rifampin | CHECK | CHECK | CHECK | yes |
| no vomiting, on carbamazepine | LEAD | LEAD | LEAD | yes |
| on rifampin; no inducers otherwise | LEAD | CHECK | CHECK | no ("otherwise") |
| on rifampin / on rifampin, no vomiting | LEAD | LEAD | LEAD | yes |
| on nevirapine and no rifampin | LEAD | CHECK | CHECK | yes |

- **No real negation leads** among the 30+ negated phrasings that route (`p1b.py`, `p1c.py`).
- **Real use still leads when it has its own clause.** Inside a clause that also has an unrelated "no", it gets CHECK.
- **Not fixed, and they don't route today:** "stopped rifampin", "off rifampin", "rifampin none", "no other drugs on rifampin". If routing is widened later, "rifampin none" / "rifampin - none" would LEAD (the negation comes after the word and isn't "no"). Note: WHO counts "now or in the last 4 weeks", so a lead for "stopped rifampin" would be right.

## P2: strength validation, sound
Run on paracetamol 5 y / 18 kg, for both strength_mg and strength_per_ml (`p2.py`):
- **Refused ("IS NOT A USABLE NUMBER"):** 0, -0.0, "-0", "250 mg", "2,5", "0x10", "inf", "-inf", "nan", [250], {}.
- **Refused as before ("IS NOT A NUMBER"):** True and False.
- **Read as the number:** " 250 ", "250", "1e3", and fullwidth "１２" (Python reads Unicode digits; harmless).
- **None:** no strength, the same as before.
- **No valid call changed** (`sgrid.py`, `sgrid.txt`): all 509 entries × 10 ages × (id, full indication) × no strength plus every strength parsed from each entry's `strengths` text (480 strengths). **19,780 calls, 0 differences**, before_postcheck21 vs live. 2,094 of them give tablet or ml counts.
- **Left open (minor, both there before P2):**
  - **Tiny strengths are accepted.** 1e-9 mg gives "269999999999.5 tablets" and the arithmetic text reads "/ 0 mg tablet", because `_fmt` rounds to 2 decimals. Any real strength is far above that, and the count is plainly absurd. A floor would be a chosen number with no source (a policy call; a design of experiment wouldn't help).
  - **Subnormal strengths crash the tool.** At 5e-324 (below about 1e-305), `_tablets` gives OverflowError and the tool fails. No dose is given, so it fails safe. A JSON client could send this, but an AI never would.
  - **Display rounding.** `_fmt` shows a strength like 0.0625 mg as 0.06 in the arithmetic text. The count itself is right. This only matters if a table entry has a sub-0.1 mg tablet strength.

## Paths
`paths_rv.py`: 34 cases (10 EC phrasings, 24 strength values), compared as full replies on direct, call_tool, built-in stdio and SDK stdio. **0 differ**, with the R1 module.

## New tests that may now be needed
- One test per lead word: every word in `lead_if_any_word`, behind "no … such as <word>", gives CHECK.
- A whole-table test that no strength above 0 can give a non-finite count or crash.

## Possible inaccuracies relied on
- The strength grid parses strengths from free text with a regex I wrote. Combination products ("400 mg/80 mg") give the first number only, so some combo strengths weren't tested as the pack would read.
- The grid weights are the post-check's rough medians by age (mechanics only).
- I chose the "same clause" boundary (`,;.:!?()` and newline). "but" and "and" don't split a clause, so "no X and on rifampin" gets CHECK, not LEAD. I took that as the safe side.
