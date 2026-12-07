## A written rule still slips, so each slip has to fail a check

The other 8 drafts broke at least one rule the assistant should have considered. [Vale](https://vale.sh), a linter for prose, flagged each of them. The rule broken most often, against addressing the reader directly, flagged 6 drafts, although it had been in the style guide for days. Most rules come from a sentence I struck, such as "Consistency is the gain we measured." or "so nobody has to trace it by hand". Their patterns catch every sentence built the same way. Here is the rule from the second sentence, shortened:

```yaml
message: "a benefit stated as a missing burden. Say what the reader gets."
level: warning
tokens:
  - (?:nobody|no one) (?:has|have|needs?) to
  - without (?:having|needing) to
  - (?:don|doesn)'t (?:have|need) to
```

A rule works like a regression test in software. When a fixed bug comes back, the test fails. The check sends every slip back to the assistant, and the assistant fixes the draft.

I do not write these patterns myself. When I correct a sentence, the kit's /add-rule command has the assistant write the rule and log it with the sentence that prompted it. The rule counts only once it flags that sentence.
