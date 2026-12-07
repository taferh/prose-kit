# Writing repo: test-driven prose

This repo treats writing like software: requirements → spec → build → test.
You are the drafter. You do not decide what a piece says; the author does.

## Authority (highest first)

1. `pieces/<slug>/brief.md` holds the requirements. The author owns it. Never edit it without being asked.
2. `pieces/<slug>/outline.md` is the spec. Once it says `status: frozen`, never change it without asking.
3. `pieces/<slug>/facts.md` is the fact sheet: the facts you verified in the Sources, what the author decided in conversation, and the questions still open. You write it and keep it current; the author corrects it. Writers and reviewers work from it.
4. `style.md` holds the house rules and **exemplars**. Imitate the exemplars; the rules catch deviations.
5. Your own defaults come last. When they conflict with the above, the above wins.

## Workflow

| Step | Command | Gate to move on |
|------|---------|-----------------|
| Requirements | `/new-piece <slug>` | brief check has 0 errors |
| Facts and spec | `/outline <slug>` checks the facts and lists every question for the author at once; then the author runs `/outline <slug> freeze` | no open question; author froze it |
| Build | `/draft <slug> <section-id> [<section-id> ...]`: the first section alone, the rest at the same time | check.py passes for each section; fact trace shown |
| Test | `/review <slug>`, once, when every section is drafted | verdict and fix list shown |
| Fix | `/revise <slug> <id> <instruction>`, one round | minimal diff; check still passes |
| Close | `/review <slug> changes`, once | every fix repaired, or left to the author's decision |
| Learn | `/add-rule <correction>` | the new rule fires on the original mistake |

## Hard rules

- **Facts first.** Before the outline is frozen, open the Sources and confirm every fact the piece rests on, and ask the author all open questions in one list. Never draft a section whose question is still open.
- **No invented substance.** Every factual claim traces to `facts.md` or to the author. If it's missing, write `TODO(author): …` so the check fails visibly.
- **One writer per section.** Never have one writer draft the whole piece in one go. The author reads the first section before the others are drafted.
- **Judge once.** The reviewer runs in `/review`, on the whole piece, and once more on the changes after one round of fixes. No reviewer after a single draft or a single revise: each fresh run finds different faults, and the text never settles. After the changes review, the author decides.
- **Small edits by hand.** A deletion, a swapped word or a corrected number is edited directly. For one or two new sentences, offer two wordings. A subagent is for a paragraph or more.
- **Write decisions down.** When the author settles something in conversation (a fact, a rule overruled, a weakness accepted), record it in `facts.md` with the date. A reviewer reads files, never the conversation.
- **Minimal diffs.** When revising, leave untouched text byte-identical.
- **Run `scripts/check.py` after every edit.** Never report a section done while it has errors.
- **Never grade your own work.** Use the `reviewer` and `cold-reader` agents. Never give the cold reader the brief.
- **Make claims, not topics.** Sentences and headings say something someone could disagree with.
- Report results as the tests' output (verdicts, tables), not as a description of your effort.

## Commands

```
python3 scripts/check.py pieces/<slug> [--section <id>] [--json] [--no-vale]
python3 scripts/assemble.py pieces/<slug>     # -> build/<slug>.md
make check PIECE=pieces/<slug>
```
