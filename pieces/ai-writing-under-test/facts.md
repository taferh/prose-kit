# Facts

## Verified facts

- The rules log in `style.md` has 16 dated entries, from 2026-11-24 to 2026-12-02. Each records a correction by the author and the rule or test it became. Limit: an entry can add more than one rule; say "16 entries", never "16 rules". (source: style.md, rules log)
- The kit has 24 lint rule files for Vale (`styles/House/*.yml`). (source: the kit, counted 2026-12-07)
- Five sentences the author corrected each trigger their rule, tested on 2026-12-07 with `vale`:
  "Hallucinations aren't quirks, they're a foundational feature of generative AI." (House.NegationFirst);
  "Two runs are an example, not a rate." (House.NotYTail);
  "The question was plain: what are the warning signs?" (House.ColonReveal);
  "…so nobody has to trace it by hand." (House.NegativeBenefit);
  "Consistency is the gain we measured." (House.AbstractSummary). (source: test run, 2026-12-07; corrections in the rules log, 2026-11-24 and 2026-11-25)
- The first drafts averaged about 11 words a sentence, against about 18 in the posts the author named as the model; the kit now asks for 17 to 19. (source: rules log, 2026-11-25)
- A reader of the first post needed about a minute to see what it was about, because the takeaways used terms the body explained later. Now a check flags a number in the takeaways, and the reviewer tests them. (source: rules log, 2026-12-02)
- On the second post a fresh reviewer ran after every section draft and every revision; each run took three to eight minutes; section 04 needed six revisions; three passes on the whole piece found four, four and two faults, the last two in text added after the pass before; the one fault that mattered, a contradiction between two sections, showed only on the whole piece. Limit: the author's record of that week, not a timed measurement. (source: rules log, 2026-12-01; the review record of 2026-12-01 confirms a third pass with two blocking sentences)
- The fix is in the kit's rules: one review of the whole piece, one round of fixes, one review of the changes, then the author decides. (source: CLAUDE.md, "Judge once")
- The kit was built and used over 60 commits, from 2026-11-25 to 2026-12-07. (source: git history of the company repository, read only)

- In the session logs of the company kit (2026-11-30 to 2026-12-04, main sessions and sub-agents), a writer drafted a section and then ran the check 24 times. The writer had `style.md` with the rules in front of it. 16 of those 24 first checks found nothing; 8 found at least one rule broken, all warnings, no error. The most frequent was House.PointingAtReader (6 times), a rule written into `style.md` on 2026-11-25. Over the same days the check ran 270 times on sections. Limit: one writer setup and one week of logs; first drafts of post 1 (2026-11-25) are not in these logs. The 24 counts every time a writer wrote a section file and ran the check straight after; some sections were written from scratch more than once, so say "24 drafts" or "24 written drafts", never "24 first drafts", and never a rate for models in general. (source: ~/.claude/projects/…prose-kit session logs, counted 2026-12-07 with a script)

- Time per post, as active hours in Claude Code sessions (gaps under 15 minutes counted, events assigned to a post by the files they touch), core writing days only, with later fixes apart. Limit: session time, not the author's attention; work on the company site or in Google Docs is not counted; the assignment is approximate where a session touched two posts. Give the hours as "about". (source: session logs, counted 2026-12-07)
  - "Why AI pilots stall after the demo…" (post 1): 24 to 26 November (3 days), about 7.2 hours, later about 3.7. The kit was built during this post. About 2,100 words.
  - "Your AI assistant cites its sources…" (post 2): 30 November to 4 December (5 days), about 19.7 hours. A reviewer ran after every edit. About 2,350 words.
  - "Your AI did the work once…" (post 3): 4 and 5 December (2 days), about 3.6 hours. One full review, one round of fixes, one changes review, and one restructure. About 2,550 words.
- The author's own estimate of the time to a finished post: about a week for "Why AI pilots stall", two to three days for "Cites its sources", about one day for "Did the work once". The author is sure the first was the longest. (source: the author, 2026-12-07)
- Post 1 also drew on experiments run in three other projects (about 2 more session hours, 23 to 26 November), which brings it to about 13 session hours. Session time still puts post 2 first: it misses the work outside the sessions (choosing the tests, edits on the company site, agreeing the content) and mixes in the building of the kit. (source: session logs, counted 2026-12-07)

- The full titles of the three posts, as on the company platform: "Why AI pilots stall after the demo, and the one-question test that shows it"; "Your AI assistant cites its sources, but can you trace every claim?"; "Your AI did the work once. Can it do it again?". (source: the author's screenshot, 2026-12-07)
- Since 2026-12-07 the rules log holds a 17th entry, the SpeaksForOthers rule from this piece. "16 entries by 2 December" stays true. (source: style.md)

- A lint rule is a YAML file for Vale: a message, a level (warning or error) and a list of patterns that generalise the struck sentence; the rule from "so nobody has to trace it by hand" also matches "no one needs to", "without having to", "don't have to". The rules are written by the assistant through the /add-rule command, from the author's correction: it picks where to enforce it (Vale, check.py or the reviewer's rubric), logs it with the sentence that prompted it, and must show that the rule fires on that sentence. (source: styles/House/NegativeBenefit.yml, .claude/commands/add-rule.md)

## Decisions

- 2026-12-07: title "Harness your LLM writing" (author).
- 2026-12-07: the voice comes from the author's own paragraphs, exemplars G to J in `style.md` (the author's edits to the company posts, and the GPT-2 post). The outside passages A to F stay for rhythm only. The author's corrections to section 01 become rules.
- 2026-12-07: the author may write publicly about prose-kit and show parts of it. The personal copy is github.com/taferh/prose-kit (private for now).
- 2026-12-07: the content of the company posts and anything about their client stay out.

- 2026-12-07: the author confirmed the brief's Outcome, Main claim, Takeaways, Proof and Call to action as proposed.
- 2026-12-07: the figures of the second post stand as recorded on 2026-12-01 (six revisions of one section; three to eight minutes a run; four, four and two faults).
- 2026-12-07: the post may say that the kit wrote the Semantic Partners posts.
- 2026-12-07: taferh/prose-kit will be public when the post goes out. Before that, the outside passages A to F leave `style.md`.

- 2026-12-07: the Hallucination post stays out of the time series. The author worked on it for a long time outside the sessions, so the logs undercount it.

- 2026-12-07: the time series in the post uses the author's own estimates, as estimates. Session hours are not used to compare the posts; the post-2 review loop (rules log, 2026-12-01) stays as the record of that week.

- 2026-12-07: new Main claim and outline approved by the author, after the correction that the first version read as a problem an instructions file solves alone.

- 2026-12-07: the author's two reasons for a structured way of writing with an LLM, stated by the author for section 03: (1) good, engaging posts that more than one writer can produce, because the style is part of the kit's configuration; (2) less time to publish.

- 2026-12-07: the author waived the 1,000-word target for the piece. The check's piece-budget error is accepted and is not a reason to add words; the reviewer should not ask for length either.

- 2026-12-07: at the author's request, section 05 describes the workflow on the example of this post. Facts: sections 02 to 05 were drafted together after section 01 (git log); five rules came from the author's corrections on this post: SpeaksForOthers, CalendarDates, InternalNames, FramedOpener, VagueTail (style.md Rules log). The review has not run yet; its result is a TODO until it has.

- 2026-12-07 (review fixes): the author confirmed the chat anecdote in section 01 (the assistant obeyed a correction for the rest of the session; the next session started without it). The time figures are marked the author's way: "I did not time the posts. My feeling is …", with "around a week", "two to three days", "roughly one day". The review of 2026-12-07 found 8 blocking faults (10 FAIL in all); the largest was C1, the order of the work not coming across. The author chose fixes 1, 2, 3, 7, 8 and 4; items 5 and 6 of the list shown in the conversation, which are fixes 8 and 9 in the review file (cost of an unseen slip; no baseline for the times), are not applied.

## Open questions



- [03-week-to-a-day] (closed 2026-12-07) Which Semantic Partners post to link. The author decided: no link.

- The kit runs in Claude Code and needs Vale and Python: `scripts/check.py` is Python and runs Vale; the commands are Claude Code slash commands in `.claude/commands/`. (source: the repository, checked 2026-12-07)

- 2026-12-07: the author dropped the claim "The order of the steps saved the most time" from section 05; the reader could not follow it. Section 05 is the walkthrough of this post, heading "How I wrote this post with the kit". The author accepts that C1 (the order of the work) may not come across.

- 2026-12-07: the outside passages A to F are removed from `style.md`, and the Rules log no longer names their author or company. The voice exemplars are G to J only.

- 2026-12-07: exemplars G to I, the author's paragraphs from published Semantic Partners posts, stay in `style.md` when the repository is public (the author's decision).
