# prose-kit: test-driven writing with Claude Code

Write prose the way you build software: requirements, spec, small builds,
tests that fail, and regressions that turn into rules.

| Software | Here | Who owns it |
|----------|------|-------------|
| Requirements | `pieces/<slug>/brief.md`: reader, outcome, main claim, takeaways, non-goals | Author |
| Spec / interface | `pieces/<slug>/outline.md`: one *claim* per section, evidence, word budget; frozen before drafting | Author approves |
| Fixtures | `pieces/<slug>/facts.md`: the facts confirmed in the Sources, the author's decisions, the open questions; writers and reviewers work from it | Drafter writes, author corrects |
| Coding standard + reference impl. | `style.md`: rules **and your exemplar paragraphs** | Author |
| Linter | Vale rules in `styles/House/` | Kit, grown by you |
| Unit tests | `scripts/check.py`: brief/outline completeness, coverage, budgets, paragraph length, placeholders, Vale | Deterministic |
| Code review | `reviewer` agent + `tests/rubric.md` (PASS needs a quote) | Fresh context |
| Acceptance tests | `cold-reader` agent + `tests/comprehension.md`: does a reader who never saw the brief recover the main claim? | Fresh context, no brief |
| Regression tests | `/add-rule`: every hand correction becomes a rule | You + Claude |
| CI | `.github/workflows/prose.yml` | — |

## Quick start

```bash
# 1. Vale (prose linter): https://vale.sh/docs/install  e.g. brew install vale
# 2. Python 3.11+ (no other dependencies)
make check          # runs on the example piece: section 03 has planted defects
```

You should see something like this:

```
ERROR   paragraph     sections/03-pipeline.md:3   6 sentences (max 5)
ERROR   House.Banned  sections/03-pipeline.md:3   Banned phrase: 'It's worth noting'...
ERROR   House.Banned  sections/03-pipeline.md:3   Banned phrase: 'seamlessly'...
WARNING House.EmDash  ...
FAIL: 3 error(s), ...
```

Then open the repo in Claude Code and try:

```
/revise example-shacl-ci 03-pipeline fix the check failures
/review example-shacl-ci
```

## Before your first real piece

1. **Paste 2–3 of your own paragraphs into `style.md` → Exemplars**, then
   delete the placeholder line. This is the biggest single lever on voice,
   far stronger than any rule. Anti-exemplars go into the corresponding section.
2. Edit `styles/House/Terms.yml` with your house terms (one concept, one term).
3. Edit the `exceptions` list in `styles/House/Acronyms.yml` for your audience.
4. Skim `styles/House/Banned.yml` and add the phrases you always strike.
5. Delete `styles/House/EmDash.yml` if you like em dashes.

## Workflow

```
/new-piece my-post            # interview -> brief.md (you supply claim/outcome)
/outline my-post              # checks the facts -> facts.md; proposes claims; asks all open questions at once
/outline my-post freeze       # spec locked; drafting unblocked (needs every question answered or deferred)
/draft my-post 01-intro       # the first section alone: draft -> check loop -> fact trace; you correct the voice
/draft my-post 02-why 03-how  # the rest at the same time, one writer per section
/review my-post               # once: check + rubric + cold readers -> SHIP/FIX/RETHINK and a fix list
/revise my-post 01-intro "cut the second example"   # one round of fixes, minimal diffs
/review my-post changes       # once: judges only the fixes and the changed sentences; then you decide
/add-rule "never say 'leverage'"                    # correction -> permanent rule
```

The principle behind all of it is **you own the meaning** (main claim, outline
claims, ending) while **the model eases the typing**. The tests check both.

## How the tests are layered

1. **Deterministic** (`check.py` + Vale). These are cheap, exact and run after every edit.
   They catch the mechanical, rule-based checks so the judge doesn't waste attention on it.
2. **Rubric judge** (`reviewer`). Binary items, quote-or-fail, run in a fresh
   context. It checks claim-first, outline fidelity, evidence, reader fit and padding.
   It runs once on the whole piece and once on the changes after the fixes;
   a fresh judge on the same text finds new faults every time, so it is not
   run after each section.
3. **Comprehension** (`cold-reader` × personas). The reader never sees the
   brief. If they can't state your main claim, the piece fails, independently of how
   good the sentences are. A C1/C2 failure is fixed by rethinking the
   outline.

## From sections to a published draft

These steps follow the review, once the author is content with the text.

**Preview.** `python3 scripts/preview.py pieces/<slug> --serve 8765` serves the
piece as an editable page. Double-click a block to change its markdown: the change
goes back into its section file and `check.py` runs on it. Without `--serve` it
writes a read-only `build/<slug>.html`.

**Figures.** Each figure is a PNG in `pieces/<slug>/img/`, with the script that drew
it next to it, so it can be redrawn when the text changes.

**Google Doc for reviewers.** `python3 scripts/assemble.py pieces/<slug>`, then
`pandoc build/<slug>.md --resource-path=pieces/<slug> -o <name>.docx`. Upload the
file to Drive and open it with Google Docs. Google Docs cannot overwrite a document
from a file, so each export is a new document.

**Other agents.** `.pi/` runs the same commands with the pi coding agent, for
example on a local open model: `.pi/APPEND_SYSTEM.md` tells the agent to do the
work with its tools, and `.pi/agents/` holds the same reviewer and cold reader.
The reviewer and cold reader run as sub-agents, so pi needs a sub-agent extension: add its path under `"extensions"` in `.pi/settings.json`.

## Layout

```
CLAUDE.md                  workflow + hard rules Claude follows
style.md                   house style, exemplars, anti-exemplar, rules log
prose.toml                 thresholds for check.py
.vale.ini, styles/         Vale config, House rules, vocabulary
scripts/check.py           deterministic checks (exit 1 on error)
scripts/assemble.py        sections -> build/<slug>.md in outline order
scripts/preview.py         HTML preview of a piece; --serve makes it editable
.pi/                       the same commands for the pi agent
tests/rubric.md            judge rubric R1-R12
tests/comprehension.md     cold-reader protocol, personas, scoring C1-C8 (main session only)
tests/reader-questions.md  the ten questions, the only test file the cold reader reads
pieces/<slug>/references.md  optional numbered references, appended by assemble.py
pieces/<slug>/.ci-skip      optional: make all (and so CI) skips this piece; the example piece has one
pieces/<slug>/facts.md     fact sheet: verified facts, the author's decisions, open questions (an open one blocks its section)
templates/                 brief, outline and facts templates
.claude/agents/            reviewer, cold-reader
.claude/commands/          new-piece, outline, draft, revise, review, add-rule
pieces/example-shacl-ci/   worked example (section 03 deliberately broken)
```

## Known limits

- The judge and comprehension tests are model judgements, so they're probabilistic.
  Quote-or-fail and binary items keep them strict, but rerun them if a verdict surprises you.
- Vale lints each section file on its own, so an acronym defined in one
  section is flagged in the next. List the piece's core acronyms in
  `Acronyms.yml` exceptions, or lint the assembled `build/<slug>.md`.
- `check.py` splits sentences with a regex. Unusual abbreviations can throw
  off paragraph counts; add them to `ABBREV` in the script.
