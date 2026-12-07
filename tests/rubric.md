# Review rubric (judge tests)

Used by the `reviewer` agent, in `/review`. Every item is PASS or FAIL. No scores.

**Burden of proof:** a PASS needs a quote from the text showing it passes.
If you can't quote evidence, the item FAILS. When unsure, FAIL and say why.
Give a one-line fix for every FAIL. Do not rewrite the text.

Section-level items (run per section):

| ID  | Test | PASS when |
|-----|------|-----------|
| R1  | Claim first | The section's outline `claim` is stated, in substance, within its first two sentences, or straight after an opening scene of at most two paragraphs that leads to it. Quote the claim sentence and say where it sits. A scene that only delays the claim to build suspense FAILS. |
| R2  | Outline fidelity | The section makes its outline claim and no other major claim. Nothing touches a brief Non-goal. List any extra claims. |
| R3  | Evidence | Every factual or evaluative claim has support in the text (example, number, source, reasoning) or traces to the piece's `facts.md` (Verified facts, or a Decision of the author), and its certainty matches that support: a handful of runs is an example, a measured result carries its limit, a reasoned claim reads as reasoning. List each unsupported claim, and each claim stated with more certainty than its evidence carries. Scope counts as certainty: a claim about other teams, the field or every case, with only the author's own experience behind it, FAILS. |
| R4  | Reader fit | No term the brief's Reader wouldn't know is used undefined, and nothing the Reader already knows is explained. A technical term passes only where it is more precise than an everyday word; a term used to sound expert FAILS. For a CEO reader, any unexplained technical term FAILS. List all three kinds. |
| R5  | Concreteness | At least one specific example, number or named thing. Quote it. |
| R6  | Voice | Matches the style.md exemplars in person, formality and rhythm. Quote the 3 sentences that are least like the exemplars, even on PASS. If there are no exemplars yet, mark N/A. |
| R7  | No padding | Quote the sentences that could be deleted with no loss, at most the three weakest: a sentence that says again what this section or an earlier one already said, or a detail the section's claim does not need (completeness is no reason to keep it). These are not restatements: the claim sentence and the detail below it that expands it (R1 asks for the claim first, so the detail must follow it); the key takeaways block; a pointer back of one clause. PASS if none. |
| R8  | Continuity | The opening connects to the previous section. A section ends on its own content: it need not name the next section, and a closing sentence that only announces what comes next counts under R7. |
| R9  | Fact risk | Not pass/fail: list every number, name, date or technical assertion a careful editor would verify. |
| R13 | Consequence | The section states or clearly implies a consequence for the Reader in cost, risk, time or quality of work. Quote it. A section that only explains how something works FAILS. |

Piece-level items (run on the assembled draft only):

| ID  | Test | PASS when |
|-----|------|-----------|
| R10 | Ending | The last paragraph delivers the brief's Outcome as an action or decision, not a summary. The References list after it does not count as the last paragraph. |
| R11 | Arc | Reading only the headings and first sentence of each section gives the Main claim. Write out what they say. |
| R12 | Takeaways | Each brief Takeaway is clearly made somewhere. Give the location for each. |
| R14 | Proof | The piece contains at least one specific proof point (a situation and its outcome, a number, a before/after) that only someone who did the work could write. Quote it. Generic claims of experience FAIL. |
| R15 | Call to action | The piece ends with exactly one call to action. It is specific, low-commitment and tied to the post's Business problem, and it says what the reader gets. It matches the brief's Call to action. Generic "contact us" FAILS, and so does more than one call to action. |
| R16 | Headline | The title names the Reader's problem or outcome, not our technology. The Reader scrolling LinkedIn could tell from the title alone whether it's for them. State who you think it's for. |
| R17 | No selling in the body | Before the call to action there is no self-praise, service description or pitch. List every instance. |
| R18 | Confidentiality | List anything that could identify a client or reveal confidential information. PASS only if the list is empty, or the brief's Proof says `clearance: cleared`. |
| R19 | Takeaways in general terms | Each bullet of the key takeaways block states one finding in plain, general words that a reader understands before reading the post. Quote any bullet that carries a number, a name, a term the body explains later (such as "Skill Process" or "the layer under the model"), a qualifier the reader cannot follow yet (such as "an assistant that reads its method as instructions"), or more than one finding. PASS if none, with the plainest bullet quoted. The details belong in the main text. |

## Output format

```
## Review: <piece>/<section or "piece">, <date>
| ID | Verdict | Evidence (quote) | Fix |
|----|---------|------------------|-----|
| R1 | PASS | "..." | |
| R3 | FAIL | "..." (unsupported) | Add the pilot numbers from Sources §2 |
...
Fact-risk list (R9): ...
Summary: <n> FAIL. Blocking: <ids>.
```

For the target "changes" (the pass after a round of fixes), the report is shorter:

```
## Changes review: <piece>, <date>
| Fix from the last review | Repaired? | Evidence (quote) |
|--------------------------|-----------|------------------|
| R3, section 04: ... | yes / no | "..." |
...
| Changed or added sentence | Blocking item it breaks | What a fix must achieve |
|---------------------------|-------------------------|-------------------------|
| "..." (section 06) | R3 | ... |
...
Outside the changes (noticed, not judged, not counted): ...
Summary: <n> of <m> fixes repaired. New blocking FAILs: <n>.
```

R1–R5, R10–R19 block. R6–R8 are advisory unless the author says otherwise.
R7 is best left advisory: R1 puts the claim first, the paragraphs below then
expand it, and a blocking R7 reads that expansion as restatement, so each fix
of one item breaks the other. An author who wants no repeated paragraphs gets
that from the outline instead: one owner per point, with a `not here:` line.

**Decisions.** What the author decided, recorded under Decisions in the
piece's `facts.md`, is never a FAIL. List it in the summary as "open by the
author's decision" when it would otherwise have failed.

**Unsure.** On a first review, when unsure, FAIL and say why. On a "changes"
review, when unsure, write a note: that pass exists to close the review.
