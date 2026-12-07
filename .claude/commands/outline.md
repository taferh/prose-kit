---
description: Check the facts, then propose an outline (the spec) from the brief; freeze it on approval
argument-hint: <slug> [freeze]
---

Arguments: $ARGUMENTS. The first word is the slug.

**If the second word is `freeze`:** read `pieces/<slug>/facts.md`. If it has
open questions that are not marked `(deferred)`, list them and ask the author
to answer or defer each one; do not freeze yet. Otherwise set `status: frozen`
in `pieces/<slug>/outline.md`, run the check, and stop.

**Otherwise:**
1. Read `pieces/<slug>/brief.md` and the listed Sources.
2. **Check the facts before anything is drafted.** Copy `templates/facts.md`
   to `pieces/<slug>/facts.md` if it is not there. For every line of the
   brief's Proof, and every number, name, date and quote the piece will rest
   on, open the Source and confirm it. A summary of a measurement is not the
   measurement: when a report states a result, open the record behind it.
   - A confirmed fact goes under **Verified facts**, with its source and the
     limit a sentence must carry.
   - A fact you could not confirm, or that only the author can supply, goes
     under **Open questions**, tagged with the section that needs it.
   - Where a Source and the brief disagree, say so and ask. The brief is the
     author's: do not correct it yourself.
3. Write `pieces/<slug>/outline.md` in the template format, keeping `status: draft`:
   - 3–7 sections. Each `## <nn-short-id>` has a one-sentence `claim:`, an
     `evidence:` pointing to lines of `facts.md` or to a concrete example the
     author must supply, and a `words:` budget.
   - The budgets add up to the brief's `length_words`.
   - Reading only the claims in order must give the brief's Main claim.
     Each Takeaway maps to at least one section.
   - No section serves a Non-goal.
4. Run `python3 scripts/check.py pieces/<slug> --no-vale`.
5. Show the author the claims as a numbered list, which is the argument at a
   glance. Then show **all open questions as one numbered list**, so the
   author answers them in one go, and flag any disagreement between a Source
   and the brief. Tell them to edit the outline directly or run
   `/outline <slug> freeze`. Do not freeze it yourself.
