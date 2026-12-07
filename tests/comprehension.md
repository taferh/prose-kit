# Comprehension tests (acceptance tests)

This is the closest thing prose has to an acceptance test. Does the target reader
who never saw the brief come away with the intended message, and would they
act on it?

## Protocol

1. Assemble the draft: `python3 scripts/assemble.py pieces/<slug>`.
2. Spawn one `cold-reader` agent **per persona**, in parallel. Give each one
   ONLY the assembled file path, the persona text and the time budget. Never
   pass the brief, outline, style guide or this file's Scoring section.
3. The cold reader answers the questions in `tests/reader-questions.md`.
4. The main session (not the cold reader) scores the answers against the brief.

## Personas

- **Target reader**: copy the brief's `## Reader` and `## Business problem` text verbatim, written as "You are …". Add: "You saw this in your LinkedIn feed between meetings. You have 2 minutes and you stop reading the moment it stops being useful to you."
- **Pitched-out skeptic**: "You are a senior engineer who has read a dozen 'how I use AI' posts this year. You assume this one is self-promotion and you look for the point where it turns into a pitch for the author. You have 3 minutes."
- *(optional)* **Forwarder**: "You are a team lead. You read this to decide whether to share it with your team. You have 3 minutes."

## Questions

The ten questions (Q1 to Q10) live in `tests/reader-questions.md`, the only file besides
the draft that the cold reader may open. This file holds the protocol, the personas and
the scoring, so the cold reader must never read it: the Read tool returns a whole file,
and a reader who has seen the scoring knows what passes.

## Scoring (main session only; never shown to the cold reader)

| Test | Compare | PASS when |
|------|---------|-----------|
| C1 | Q1 vs brief Main claim | Same claim in substance (match). "Partial" = FAIL. |
| C2 | Q2 vs brief Outcome | Match, including the action the Outcome names. |
| C3 | Q3 vs brief Takeaways | At least 2 of 3 recovered. |
| C4 | Q7 vs brief Main claim | Match or partial. |
| C5 | Q6 (target reader only) | Empty, or only terms the brief says the reader knows. |
| C6 | Q8 (target reader) | "Yes", and the problem they'd bring matches the brief's Business problem. **This is the traction test.** |
| C7 | Q9 (target reader) | Names a specific person or role and a reason. Advisory. |
| C8 | Q10 (both personas) | No sales pitch before the call to action. The skeptic may call the call to action itself a pitch; that's fine. |

The target reader must pass C1–C3, C6 and C8. The skeptic must pass C1 and
C8, and every Q5 objection must either be answered in the text or be listed
in the report as a known weakness the author has accepted.

If C6 fails, the skeptic's Q8 "what would have had to be in the post" answer
is the most useful line in the report: put it at the top of the fix list.

Q4, Q5 and Q10 are diagnostics: put them in the report verbatim.
