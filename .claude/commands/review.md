---
description: Test run on a piece - full (checks, rubric, cold readers), the changes since the last review, or one section
argument-hint: <slug> [changes | <section-id>]
---

Arguments: $ARGUMENTS (slug, then nothing, `changes`, or a section id).
Read-only: this command never edits sections.

The piece is judged **once** as a whole, then fixed in **one round**, then the
changes are judged **once**. After that the author decides. A fresh reviewer
on the same text finds different faults each time, so more passes move the
text and do not settle it.

## Full review: `/review <slug>`

1. `python3 scripts/check.py pieces/<slug>`: record the result.
2. `python3 scripts/assemble.py pieces/<slug>`: this produces `build/<slug>.md`.
   Copy it to `pieces/<slug>/reviews/<YYYY-MM-DD>.reviewed.md`: the text this
   review judged, kept so that the changes can be compared with it later.
3. In parallel, spawn:
   - `reviewer` with target "piece" (items R10–R19, plus R1–R9 and R13 across sections);
   - one `cold-reader` per persona in `tests/comprehension.md`. Give each ONLY
     the path `build/<slug>.md`, the persona text (for the target reader, copy
     the brief's `## Reader` and `## Business problem` verbatim, leaving out any
     note that reveals the Main claim) and the time budget. Never pass the brief,
     and never point the cold reader at `tests/comprehension.md`: it reads only the draft and
     `tests/reader-questions.md`.
   Give the reviewer the piece directory and the target, and nothing else:
   what the author decided is in `facts.md`. If you find yourself explaining a
   decision or a fact in the reviewer's prompt, write it into `facts.md` first.
4. Score the cold-reader answers yourself using the Scoring table in
   `tests/comprehension.md`. Be strict: a partial match on C1 is a FAIL.
5. Write `pieces/<slug>/reviews/<YYYY-MM-DD>.md` containing:
   - a verdict line: SHIP / FIX / RETHINK (RETHINK if C1, C2 or C6 fails, because
     then the structure, proof or offer is wrong, not the sentences);
   - a table of every test: check.py, R1–R19, C1–C8;
   - the cold readers' Q4, Q5, Q8 and Q10 answers verbatim;
   - the R9 fact-risk list;
   - a prioritised fix list, with each fix tagged `/revise` (sentence level)
     or `/outline` (structure level), and each one marked as a decision for
     the author where it is one.
6. Show the author the verdict and the fix list, then stop.

## Changes review: `/review <slug> changes`

Run it once, after the round of fixes that follows a full review.

1. Run the check and assemble the piece.
2. Write the difference between the last `reviews/*.reviewed.md` and
   `build/<slug>.md` to `pieces/<slug>/reviews/<YYYY-MM-DD>.changes.diff`
   (`git diff --no-index`).
3. Spawn one `reviewer` with target "changes". Give it the piece directory,
   the last review file and the diff file. No cold readers, unless the last
   review failed C1, C2 or C6 and the author asks for them again.
4. Append the result to the review file under "## Changes review", with the
   state of every fix: repaired, not repaired, or left to the author. Copy the
   new `build/<slug>.md` over the `.reviewed.md` file.
5. Show the author what is repaired and what is still open, then stop. For
   each open item the author chooses: fix it, accept it (record it under
   Decisions in `facts.md`), or rethink the outline. A further pass is worth
   its time only for a blocking error of fact.

## One section: `/review <slug> <section-id>`

Only when the author asks for it. Spawn one `reviewer` on that section, show
its table, and stop. Do not fix anything.
