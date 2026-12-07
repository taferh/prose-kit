# Brief: Harness your LLM writing

<!-- Requirements, owned by the author. Drafted by Claude and confirmed by the author on 2026-12-07. -->

## Reader
A practitioner: an engineer, data scientist or technical lead who already writes with an AI assistant (Claude Code, ChatGPT, Cursor), for documentation, proposals or posts. Works in a team that uses version control, tests and continuous integration for code. Believes AI drafts are fast but sound machine-written, and fixes them by hand or gives up on them. Sees the post in the LinkedIn feed, or on taferh.github.io from a link.

## Business problem
AI drafts carry the same tells every time ("not X, but Y", a colon before the point, words like "crucial"). Writing the corrections into an instructions file (AGENTS.md, CLAUDE.md, a style guide) fixes most of them, but the model still breaks a written rule now and then, and nothing shows it. An AI reviewer helps, but run after every edit it finds new faults each time and the text never settles. The cost is time, and text that readers skip because it sounds generated.

## Outcome
After reading, the reader moves their corrections into an instructions file, adds a check for the rule that keeps slipping and a rule for when to stop, and then tries the kit from GitHub or sends the author a rule of their own.

## Main claim
An instructions file fixes the sentences; what took my posts from a week to a day was a harness that fixes the order of the work and when to stop.

## Takeaways
1. Write each correction into an instructions file first: in my case that file did most of the work.
2. A written rule still slips now and then, so a check should make every slip fail, the way a test does.
3. Fix the order of the work and when to stop: review the whole piece once, fix once, and check only the fixes.

## Proof
- The session logs of the company kit: in 24 first drafts, the written rules held in 16; 8 broke at least one rule the writer had in front of it.
- Five sentences the author corrected each trigger their own lint rule today; the rules log holds 16 dated corrections.
- The time to a finished post, by the author's own estimate: about a week, then two to three days, then about one day.
- The second post's review loop: a reviewer after every edit, one section revised six times, full reviews finding four, four and two faults; it became the rule "judge once".
- clearance: the author may write publicly about prose-kit and show parts of it (author, 2026-12-07). The content of the company posts and anything about their client stays out.

## Call to action
The kit is on GitHub (link). Take one rule, run it on your next AI draft, and tell me in the comments which correction you keep making that should become a rule.

## Non-goals
- A comparison of AI writing tools or models.
- A tutorial on Vale or on Claude Code commands.
- Any claim that the posts got more readers: that was not measured.
- The content of the company posts, and anything about a client.

## Constraints
length_words: 1000
register: first person, peer to peer, honest about what went wrong; the author's mistakes are part of the story
format: blog post
channel: taferh.github.io blog, cross-posted to LinkedIn

## Sources
- `style.md` of the kit, its rules log above all (personal copy, taferh/prose-kit).
- `styles/House/*.yml`, `scripts/check.py`, `tests/rubric.md`, `CLAUDE.md` of the kit.
- The git history of the company kit (Semantic-partners/prose-kit), read only for counts and dates: 60 commits from 2026-11-25 to 2026-12-07.
- The author.
