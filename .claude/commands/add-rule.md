---
description: Turn a correction into a permanent rule (bug -> regression test)
argument-hint: <description of the correction>
---

The author corrected something: $ARGUMENTS

1. Decide where the rule can be enforced most cheaply:
   - **Vale**, if it's matchable by pattern (a word, a phrase, a construction,
     a term swap). Add it to the right file in `styles/House/` (Banned, Hedges,
     Terms, …) or create a new rule file. Prefer `error` level for words the
     author struck, `warning` for habits.
   - **check.py**, if it's structural and countable (lengths, counts, required
     parts). Add a threshold to `prose.toml` and the check to the script.
   - **Rubric**, if it needs judgement. Add a numbered item to `tests/rubric.md`
     with a PASS criterion that needs a quote.
2. Add the rule to the matching section of `style.md`, with its enforcement tag.
3. Add a line to `style.md` → Rules log: date, the correction, the rule,
   where it's enforced.
4. Prove it: show that the rule fires on the text that prompted it, or on a
   one-line example written to `/tmp`, and that `make check` still passes on
   the example piece (only the new rule's expected findings may change).
5. Show the diff, then stop.
