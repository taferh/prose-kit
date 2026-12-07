---
description: Make a targeted, minimal-diff change to one section, then re-run the check
argument-hint: <slug> <section-id> <what to change>
---

Arguments: $ARGUMENTS (slug, section id, then a free-text instruction).

1. Read the section, its outline entry, `facts.md` and `style.md`.
2. **Size the change first, and use the cheapest way that fits:**
   - A deletion, a swapped word, a corrected number or a moved sentence:
     make the edit directly.
   - Up to two new sentences: offer the author two wordings, one line each,
     and apply the one they choose. If they have told you to proceed, apply
     your first choice and show the other.
   - A paragraph or more: rewrite it. Only a change of this size is worth a
     subagent, and it then needs only the section, its outline entry,
     `facts.md` and the exemplars.
3. Change **only** what the instruction requires. Leave every other sentence
   byte-identical. Don't "improve" nearby text. If the instruction can't be
   met without changing the section's claim, stop: that's an outline change,
   so ask the author.
4. If the change rests on a new fact or on a decision of the author, record
   it in `facts.md` first (Verified facts or Decisions).
5. Show the change as a diff (`git diff --no-index` or `git diff` if the repo is
   tracked).
6. Re-run `python3 scripts/check.py pieces/<slug> --section <section-id>`. If the
   edit introduced a new error, fix it with another minimal edit.
7. **Regression capture.** If the instruction corrects something general
   (a word, a construction, a habit) rather than something specific to this
   section, propose turning it into a rule with `/add-rule`. Ask first; don't
   add it yourself.

No reviewer runs after a revise. The changes made after a review are judged
together, once, by `/review <slug> changes`.
