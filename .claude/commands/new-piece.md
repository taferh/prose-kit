---
description: Start a new piece from the templates and fill in its brief with the author
argument-hint: <slug>
---

Create `pieces/$ARGUMENTS/` by copying `templates/brief.md`,
`templates/outline.md` and `templates/facts.md` into it, plus an empty
`sections/` directory. `/outline` fills in `facts.md`.

Then fill in the brief **with** the author:
- Ask about Reader (one role: make them pick one), Business problem,
  Outcome, Main claim, Takeaways, Proof (and its clearance status), Call to
  action and Non-goals, at most 2–3 questions at a time. Offer options if the author is stuck, but the
  author chooses. Never write a Main claim, Outcome, Takeaway, Proof or
  Call to action they
  haven't confirmed.
- Ask what Sources exist (notes, docs, links) and list them.
- Fill in Constraints, proposing sensible defaults for anything they skip.

Finish by running `python3 scripts/check.py pieces/$ARGUMENTS --no-vale`.
Only brief errors should remain, and they should be zero. Show the finished
brief and stop.
