## How I wrote this post with the kit

First I wrote a brief with `/new-piece`: the reader, the one claim and three takeaways. With `/outline`, the assistant looked up every fact I wanted to use, such as the 16 of 24 drafts, and wrote it into a list. The assistants that drafted the sections could only use facts from that list. I froze the outline with `/outline freeze` once its questions had answers.

With `/draft`, one AI assistant drafted the first section alone, and I read it for the voice. Separate assistants then drafted the other four sections at the same time. After that I edited each section by hand.

Five of my corrections on this post became new rules through `/add-rule`. One sentence in section two read "As in software development, a bug fixed once gets a regression test, so it cannot return unseen." It gave two rules, one against a comparison before the point and one against a vague consequence at the end. Both now flag that sentence.

The last step is the single review from the previous section, with `/review`, `/revise` and `/review changes`. On this post, the review found eight faults that blocked publication. The largest was that two simulated readers, who saw only the post, came away with only half of its main point. I cut the part they could not follow.

The kit runs in Claude Code and needs Vale and Python. It is on [GitHub](https://github.com/taferh/prose-kit). Take one rule, run it on your next AI draft, and tell me in the comments which correction you keep making that should become a rule.
