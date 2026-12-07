---
description: Draft one section, or several at once, against the frozen outline; lint and fix. No reviewer here.
argument-hint: <slug> <section-id> [<section-id> ...]
---

Arguments: $ARGUMENTS (slug, then one or more section ids).

Preconditions: `pieces/<slug>/outline.md` has `status: frozen`, the brief
check passes, and `pieces/<slug>/facts.md` holds no open question for a
section you are asked to draft (the check fails on one). If any fails, stop
and say so.

**Several sections.** The first section of a piece is drafted alone, so that
the author can correct the voice before it is multiplied: if no section file
exists yet, draft only the first id and stop for the author's reaction. After
that, draft the sections named in one call at the same time, one subagent per
section. Give each the brief, its outline entry, `facts.md`, `style.md` and
one section the author has accepted as the voice sample. A writer does not
read the sections that are being drafted beside it; the outline's claims and
the brief's terms keep them apart. Report all results together.

For each section:

1. **Load context**, in this order: brief.md, the outline entry for this
   section, `facts.md`, `style.md` (Exemplars first), and the previous
   section file if it exists (for continuity).
2. **Draft** `pieces/<slug>/sections/<section-id>.md`:
   - Start with a `## ` heading in sentence case that states something.
   - State the outline claim within the first two sentences, or straight after an
     opening scene of at most two paragraphs that leads to it (long template).
     Never hold a result back for suspense: say it where it belongs.
   - Make only this section's claim. State only what `facts.md` holds or the
     author has said. If a fact you need is missing, write
     `TODO(author): <what's needed>` instead of inventing it, and add the
     question to `facts.md`. That will fail the check on purpose.
   - Match the exemplars' voice. Stay within the word budget.
3. **Deterministic loop**: run
   `python3 scripts/check.py pieces/<slug> --section <section-id>`.
   Fix errors with minimal edits, then re-run. Stop after 3 rounds even if
   errors remain. Warnings: fix the cheap ones and leave the rest.
4. **Trace**: list each number, name, date and quoted phrase in the section
   beside the line of `facts.md` that backs it. A value with no line gets a
   `TODO(author)` in the text. This is a trace of sources and no judgement of
   the writing: do not grade the section.
5. **Report** to the author: the check verdict, the trace, and any
   `TODO(author)` items. Stop.

No reviewer runs here. The piece is judged once, as a whole, by
`/review <slug>` when every section is drafted: a fresh reviewer on each
section finds different faults each time and the sections never settle. If
the author wants one section judged now, they run `/review <slug> <section-id>`.
