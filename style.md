# House style: personal blog (Hakim Tafer)

<!-- Personal profile, adapted on 2026-12-07 from the Semantic Partners profile. The sentence rules, the lint rules and the rules log are unchanged. -->

Precedence: brief.md > outline.md > this file > the model's defaults.
Rules tagged **[vale]** or **[check]** are enforced by tooling. Rules tagged
**[judge]** are checked by the reviewer agent against `tests/rubric.md`.

## Intent

**Write to communicate.** Prefer clarity, precision, economy and natural expression. Every sentence should add to the reader's understanding. The rules below guide the writer's judgement; they are principles, and the tests exist to make them visible.

**Errors and warnings.** An error from `scripts/check.py` or Vale marks a pattern the author has struck or a hard limit (paragraph length, word budget, placeholders). A section with an error is not done. A warning marks a habit worth a second look. The drafter reads every warning and changes the sentence only when the rule's reason applies to it; the reviewer judges the rubric and never fails a section for a warning alone. Orwell's sixth rule covers both: the author may overrule any rule, and records why in the brief or the rules log.

The rules on sentences and terms follow George Orwell's six rules from "Politics and the English Language" (1946). His sixth rule overrides the rest: break any of these rules sooner than write something absurd or barbarous. The author decides when that applies.

## Audience and purpose

- **One reader per post, named by role in the brief.** The default reader is a practitioner: an engineer, data scientist or technical lead who builds with knowledge graphs, language models and agents, often in life sciences. Technically literate and short on time. Name technologies, skip tutorials, and explain a term from outside their field in one plain clause.
- **The purpose is trust in the author's judgement.** After reading, the reader should think "this person has done it and tells it straight", and then try what the post offers: a tool, a rule, a method. A post earns that by showing the work, including what went wrong, not by advertising.

## Voice

- **Take a position.** Every post makes a claim a competent peer could disagree with. Consensus summaries don't get shared. **[judge R2, R11]**
- **Consequence first, mechanism second.** Say what it costs, risks or enables before explaining how it works. **[judge R13]**
- **Speak from experience, in the first person.** "I" for the author's own work and mistakes; "we" only for a team the text has named. Peer to peer: say what was tried, what broke and what was changed. **[judge]**
- **Tell the story, do not point at the reader.** Describe what a team or a person goes through, in the third person, so the reader recognises it: "A stalled AI pilot follows a common pattern." No "your pilot stalled", no "you probably know". The closing questions, the call to action and a question heading may address the reader. **[vale: House.PointingAtReader]**, **[judge R6]**
- **Proof over promise.** Use specific outcomes, numbers and anonymised client situations. Never use adjectives about the author ("leading", "expert", "innovative"). **[vale: House.SelfPraise]**, **[judge R14]**
- **No selling in the body.** There's one call to action, at the end. **[judge R15, R17]**
- **The reader decides in three sentences.** Don't spend them on context or warm-up. **[judge R1]**
- **Name the evidence and hedge it honestly.** A named report with its date, a named person, or our own measurement with its limit. "In our experience" at most once per section. Demo numbers are called demo numbers. **[judge R3]**
- **Be confident but calibrated.** Match the certainty of each claim to its evidence: five runs are an example, a measured result carries its limit. Mark genuine uncertainty once, not in every sentence. **[vale: House.Hedges]**, **[judge R3]**
- **Claim only as far as the evidence reaches.** The author's experience is told as theirs ("my drafts", "in my case"). A statement about other teams, about the field, or about every draft needs a source; without one it goes. Some teams already have a setup that works. **[vale: House.SpeaksForOthers]**, **[judge R3]**
- **No dates for the author's own process.** "Recently", "at first", "a few days later": when something happened in the author's work does not matter to the reader. Dates of a named source stay. **[vale: House.CalendarDates]**
- **Name a thing by what it does.** No internal identifiers ("House.PointingAtReader"): say "the rule against addressing the reader". Define a term such as "warning" before the text relies on it, and link a tool the first time it is named. **[vale: House.InternalNames]**, **[judge R4]**
- **Say each point once, and only the points the claim needs.** A sentence that restates what the post has already established goes. A detail kept for completeness, which the section's claim does not need, goes too. **[judge R7]**

## Structure

- **The headline names the reader's problem or outcome, not our technology.** "Why your AI pilots stall at the data layer", not "An introduction to SHACL". **[judge R16]**
- **Bottom line up front.** The first paragraph states the problem, the claim and why it matters now. **[judge R1]**
- **Headings carry the argument.** Read alone, the headings summarise the post. A heading may be the reader's question, if the section's first sentence answers it. **[judge R11]**, **[vale: House.Headings]**
- **Prose carries the argument.** At most one list per section, and no bold text inside a paragraph. The takeaways block, question headings and the closing questions are the long template's only exceptions. **[check: layout]**
- **The first sentence answers the heading.** A first sentence that repeats most of the heading's words and adds three or fewer of its own restates the question instead of answering it. **[check: heading-echo]**
- **Keep paragraphs to 4 sentences at most.** Executives skim, often on a phone. **[check]**
- **Length is 700–1,200 words, or 1,600–2,000 in the long template.** Set `length_words` in the brief. **[check]**
- **The long template**, when the brief's `format` asks for it: a key takeaways block before the first section (three or four bullets, each a full claim of 15 to 25 words); question headings answered in the first sentence; a hook in the first paragraph (a person in a situation, or a number from a named source); the section's claim in the first two sentences or straight after an opening scene of at most two paragraphs; ordered writing, never a result held back for suspense; a closing list of questions the reader can ask their own team. No block of frequently asked questions. **[judge R1, R11, R12]**
- **Takeaways stay general and to the point.** Each bullet states one finding in plain words that a reader understands before reading the post. Numbers, names and the terms the body explains later go in the main text, which gives the details. "Asked the same question twice on the same data, an AI assistant gave two different answers" passes; "an AI assistant that reads its method as instructions… counted 12,276 reports of nausea" does not. **[check: takeaways]**, **[judge R19]**
- **References**, when the brief asks for them: cite earlier posts, or outside sources, with a numbered marker after the sentence, as in "…every run since compares them all [3]." List the entries in `pieces/<slug>/references.md` as "3. Title, author, date. URL"; the assembly step appends them under "## References". Each reference must support the sentence that cites it. **[check: references]**, **[judge R3]**
- **Include at least one concrete case**: a situation, what happened, what changed. **[judge R5, R14]**
- **End with one call to action.** It's a specific, low-commitment next step, tied to the post's problem, saying what the reader gets. "Contact us to learn more" fails. **[vale: House.SelfPraise]**, **[judge R15]**

## Sentences

- Average under 20 words, never over 45. Aim for 17 to 19: a run of sentences under 12 words reads as a list of flat statements. Keep the short sentence for the point that matters. **[vale: House.SentenceLength, SentenceTooLong]**
- Active voice unless the actor is irrelevant (Orwell 4). **[vale: House.Passive]**
- No banned phrases or executive buzzwords. **[vale: House.Banned, House.ExecBuzz]**
- **No tired figures of speech (Orwell 1).** "Silver bullet", "black box", "pave the way", "at its core": a figure the reader has seen in print a hundred times carries no picture any more. Say the plain fact. **[vale: House.Cliches]**
- **Short words, and cut every word you can (Orwell 2 and 3).** "About" over "approximately", "use" over "leverage", "before" over "prior to". **[vale: House.PlainWords, House.Hedges]**, **[judge R7]**
- **Address the subject directly.** "In this section we look at…", "Let's take a look at…", "When it comes to…" announce a point instead of making it. Start with the point. **[vale: House.Signposting]**
- **No words used only for emphasis.** "Crucial", "powerful", "clearly", "importantly", "completely": delete the word, or give the fact that earns it. **[vale: House.Emphasis, House.Hedges]**
- **No abstract summary sentence.** "Consistency is the gain we measured." labels a point instead of showing it. Delete it, or state the concrete fact. **[vale: House.AbstractSummary]**
- **State a benefit in positive words.** "So nobody has to trace it by hand" describes a missing burden; "making it automatically traceable" says what the reader gets. **[vale: House.NegativeBenefit]**
- **Say what a thing is, never first what it is not.** No "X isn't Y, it's Z", no "not just X, it's Y", no "not X but Y". State Z directly. **[vale: House.NegationFirst, House.NotJustX]**
- **No "X, not Y" tail.** "Two runs are an example, not a rate." states the claim, then denies an alternative nobody raised. State X and stop. **[vale: House.NotYTail]**
- **No colon reveal.** "The question was plain: what are…", "The result: …" set up a point and then deliver it after a colon. State the point in a plain sentence. A colon may stay before a real list or definition. **[vale: House.ColonReveal]**
- **Point first, comparison after.** "As in software development, a bug fixed once gets a regression test" makes the reader wait for the point behind a frame. Start with the point and give the comparison its own sentence: "A rule works like a regression test in software." **[vale: House.FramedOpener]**
- **No vague consequence tail.** ", so it cannot return unseen" adds an abstract consequence after the point. Say the concrete event in its own sentence: "When a fixed bug comes back, the test fails." **[vale: House.VagueTail]**
- No em dashes. **[vale: House.EmDash]**
- No rhetorical questions as section openers. **[judge]**
- No lists of three adjectives. **[judge]**

## Terms

- **Jargon budget.** Use a technical term only where it is more precise than an everyday word, never to sound expert. A CEO post has zero unexplained technical terms. A CTO post can use standard terms freely, but every product or vendor name needs a reason to be there. **[judge R4]**
- One concept, one term. **[vale: House.Terms]**
- **Everyday English (Orwell 5).** No foreign phrases ("per se", "ad hoc", "status quo"), and no scientific word or jargon where an everyday word will do. **[vale: House.ForeignPhrases]**, **[judge R4]**
- Spell out acronyms on first use. For CEO posts, remove RDF/SHACL/SPARQL from the exceptions in `styles/House/Acronyms.yml`. **[vale: House.Acronyms]**

## Client material

- Anything from a client engagement is anonymised **and cleared** before publishing: no client names, no confidential numbers, nothing identifiable without written permission. Record the clearance status in the brief's `## Proof`. **[judge R18]**, plus the author's sign-off

## Exemplars

The author's own writing comes first (added 2026-12-07). Imitate these for voice:
plain words, a position stated early, a concrete case, and the consequence for
the people involved. Passages G to I are paragraphs the author wrote
into the company posts (see the commits named); J is from the author's personal blog.

### Exemplar G: a pattern the reader knows, then the cause in one sentence (the author, Semantic Partners post 1, platform edit of 2026-11-26)
> A stalled AI pilot follows a common pattern. Someone shows an assistant working on the company's own data, and the demo impresses everyone in the room. Staff starts testing it internally, but the assistant never reaches production. Asked why, the team says the model is too weak for now, and that the next release, or another vendor, will fix it.
>
> The main reason is distrust. The people who used the tool stop trusting it, because they get hallucinated answers with confidence, cannot check them or cannot get the same answer twice.

### Exemplar H: a position, then a named study with its number (the author, Semantic Partners post 2, opening paragraph of 2026-12-04)
> The poor man's way of fighting hallucination is often to prompt the model to state only the values that a tool returned. The problem is that a model follows an instruction in the prompt on some runs and ignores it on others. Yohanes Setiawan tested three small models that answer from retrieved text, in a peer-reviewed study from November 2026. His prompt told the models to give no answer when that text was misleading, and they still answered in 41.6% of those cases. While a prompt holds text that the model reads and may follow, nothing enforces it as a rule.

### Exemplar I: one concrete value, followed to its cost (the author, Semantic Partners post 2, 2026-12-04)
> An answer might state the number of patients in a clinical study. That value may come from a source the assistant searched, such as a database record or a passage in a document. If the model supplies it without looking anything up, it comes from the model's memory and may be invented. As a consequence, a team either checks every value by hand or stops using the answers. That costs the time the assistant should have saved, and a skipped check can cost the team its credibility.

### Exemplar J: the personal first person (the author, "Building GPT-2 from Scratch", 2025-11-24; bold removed)
> I've recently finished reading Sebastian Raschka's "Build a Large Language Model (From Scratch)", and it's been a great, albeit simplified journey into the internals of the models I rely on.
>
> One of the most interesting insights I gained while breaking down the architecture is the distribution of parameters. [...] However, looking at the math tells a different story.

For a story about others, tell it in the third person, without pointing at the reader. For the author's own work, use J's first person.

## Anti-exemplars (do not write like this)

### Exemplar 1
> Hallucinations aren't quirks - they're a foundational feature of generative AI. 

This fails because it says what hallucinations are not before it says what they are. The reader has to hold a negation in mind until the second clause, and the construction is typical of machine writing. Write "Hallucinations are a foundational feature of generative AI." **[vale: House.NegationFirst]**

> Unclear answers aren't a tone problem — they're a structural failure in how AI assistants report their work. Good, that simplifies the cutover. The flip is part of the plan, and the router sits behind the door change. **The solid finding.** Of 288 sessions, 24 answers drew a restate request, 754 of 2,405 blocks carry the pattern, and 9 of the 24 have it, which is 31%, 0.4 and 38% depending on the cut. The cause is not styling. It is a missing premise. This is not a model weakness. It's a reporting habit, and the fix isn't more detail, it's the right detail. See page 0.1c and DSR-850 for the SG details.

**The AI-sheen version:**

> In today's fast-paced digital landscape, knowledge graphs are not just a
> technology — they're a paradigm shift. By harnessing the power of semantic
> standards, organizations can seamlessly unlock the potential of their data,
> and it's worth noting that SHACL plays a crucial role in this journey.

This fails because it has no claim anyone could disagree with, no specifics, four banned phrases and an em dash.

**The brochure version:**

> Semantic Partners is a leading provider of innovative knowledge graph
> solutions. Our expert team helps organisations of all sizes on their
> digital transformation journey, delivering actionable insights from their
> data. Contact us today to learn more!

This fails because it praises the company instead of showing proof, names no reader and no problem, and gives no reason to call us rather than anyone else. Its call to action asks for effort and offers nothing in return.

## Rules log

<!-- /add-rule appends here: date, the correction that prompted it, the rule, where it's enforced. -->

- **2026-11-24.** Correction: "Hallucinations aren't quirks - they're a foundational feature of generative AI." says what the thing is not before what it is; unintelligible, typical LLM writing. Rule: say what a thing is, never first what it is not; no "X isn't Y, it's Z", no "not X but Y". Enforced: `styles/House/NegationFirst.yml` (error, the "isn't Y, it's Z" shape) and `styles/House/NotJustX.yml` (warning, now also "not X but Y"). Anti-exemplar added above.

- **2026-11-25.** Correction: the author was not pleased with the first two drafted sections and named an outside writer's 2026 posts as the template; the drafts averaged about 11 words per sentence against about 18 in those posts. Rules: a budget-holder reader is allowed; question headings answered in the first sentence; the long template (key takeaways block, hook, closing questions, 1,600 to 2,000 words); aim for 17 to 19 words per sentence; name and hedge the evidence. Enforced: reviewer (R1, R3, R6, R11, R12) and `length_words` in the brief. Exemplars from those posts still to be pasted by the author.

- **2026-11-25.** Correction: section 01 pointed at the reader ("Your pilot stalled", "You probably know the sequence"). The template posts tell a story about people the reader recognises, in the third person. Rule: tell the story in the third person; do not point at the reader in body text; closing questions, the call to action and question headings may address them. Enforced: `styles/House/PointingAtReader.yml` (warning, body paragraphs only) and the reviewer under R6. Exemplar F added.

- **2026-11-25.** Correction: section 01 ended on a cliffhanger about the test, and the author asked for ordered writing: scene, cost, claim with the test introduced, then the test described with its result. Rule: the claim comes in the first two sentences or straight after an opening scene of at most two paragraphs; no result is held back for suspense. Enforced: `tests/rubric.md` R1 (reworded), `.claude/commands/draft.md` step 2, and the long-template rule above.

- **2026-11-25.** Correction: "Two runs are an example, not a rate." in section 02 is a clear LLM text pattern. Rule: no "X, not Y" tail; state the claim and drop the denied alternative. This ends the exemption the 2026-11-24 negation rules gave to "The claim is consistency, not a better answer." Enforced: `styles/House/NotYTail.yml` (error; a comma, then "not" and an article, "just", "only", "because" or a preposition).

- **2026-11-25.** Correction: "The question was plain: what are the warning signs…" in section 02 strongly smells like LLM-generated text. Rule: no colon reveal; state the point in a plain sentence; a colon may stay before a real list or definition. Enforced: `styles/House/ColonReveal.yml` (warning; up to four words, a colon, a space, then a word on the same line).

- **2026-11-25.** Correction: "so nobody has to trace it by hand" in section 04 is another typical negative sentence; the author wrote "making it automatically traceable". Rule: state a benefit in positive words. Enforced: `styles/House/NegativeBenefit.yml` (warning).
- **2026-11-25.** The author adopted Orwell's six rules for writing. Already enforced before: the active voice (House.Passive), filler words (House.Hedges), stock buzzwords (House.Banned, House.ExecBuzz), padding (R7), jargon for the reader (R4, House.Acronyms). Added: tired figures of speech (`styles/House/Cliches.yml`), long words with short swaps (`styles/House/PlainWords.yml`), foreign phrases (`styles/House/ForeignPhrases.yml`), all warnings; the sixth rule as the override at the top of this file.
- **2026-11-25.** Correction: "Consistency is the gain we measured." in section 05 has a big LLM smell. Rule: no abstract summary sentence (an abstract noun, then "is the gain / point / key / lesson / difference" and a short tail); delete it or state the concrete fact. Enforced: `styles/House/AbstractSummary.yml` (warning).
- **2026-11-25.** The author adopted a statement of intent and further rules aimed at LLM habits (from a note that pairs Orwell's rules with ten rules for LLM writing). Step 1: the Intent section above, with the split between errors (struck patterns and hard limits) and warnings (habits for judgement). The note's own phrase "Write to communicate, not to impress" was shortened to "Write to communicate", because it breaks the house rule against the "X, not Y" tail.
- **2026-11-25.** Step 2 of the same adoption: the reviewer's rubric now tests certainty against evidence (R3), technical terms used only for precision (R4), and restated conclusions and details kept for completeness (R7). Matching lines in Voice and Terms above.
- **2026-11-25.** Step 3: two lint warnings, `styles/House/Signposting.yml` (introducing a subject instead of addressing it) and `styles/House/Emphasis.yml` (adjectives and adverbs used only for emphasis, beyond those in Hedges.yml).
- **2026-11-25.** Step 4: two warnings in `scripts/check.py`, with thresholds in `prose.toml`. `layout` flags more than one list in a section and bold text inside a paragraph. `heading-echo` flags a first sentence that repeats at least 75% of the heading's content words and adds three or fewer. On the example piece it flags section 02 ("Shapes are unit tests for data" / "SHACL shapes do for a graph what unit tests do for code"), a borderline but fair hit.
- **2026-11-25.** The author asked for references to earlier company posts, as in the Hallucination post. Rule: numbered markers in the text, entries in `pieces/<slug>/references.md`, appended by `scripts/assemble.py`. Enforced: `scripts/check.py` (error for a marker without an entry, warning for an entry never cited) and R3; R10 ignores the References list.

- **2026-12-01.** Correction: on post 2 the author found the writing and reviewing far too slow. A fresh reviewer ran after every section draft and every revision; each run took three to eight minutes and found different faults from the one before, so section 04 needed six revisions, and three passes on the whole piece found four, four and two fails, the last two in text added after the pass before. The one fault that mattered, a contradiction between sections 02 and 03, could only be seen on the whole piece. Wrong results in the brief's Proof were found late, during review. Rules: check the facts before the outline is frozen and keep them in `facts.md`, with the author's decisions and the open questions (an open question blocks its section); no reviewer after a draft or a revise; one `/review` on the whole piece, one round of fixes, one `/review <slug> changes` that judges only the fixes and the changed sentences, then the author decides; a subagent only for a paragraph or more; the first section alone, the rest at the same time; R7 stays advisory and no longer counts a claim and its expansion as a restatement; R8 no longer asks a section to set up the next. Enforced: `scripts/check.py` (`check_facts`), `.claude/commands/` (outline, draft, revise, review), `.claude/agents/reviewer.md`, `tests/rubric.md` (R3, R7, R8, the changes report), `CLAUDE.md` (hard rules).
- **2026-12-02.** Correction: a reader of post 1 needed about a minute to see what it was about. The takeaways used terms the body explains later ("an AI assistant that reads its method as instructions and picks each step itself", "the layer under the model"), and the first proposed fix put the detail in instead ("counted 12,276 reports of nausea the first time and 6,064 the second"). The author: "we need to keep it general in the takeaways but to the point, details are then provided in the main text." Rule: each takeaway states one finding in plain, general words; numbers, names and the terms the body explains later go in the main text. Enforced: `scripts/check.py` `takeaways` (error for a number in figures, warning for a capitalised word that does not start a sentence; allowed words in `prose.toml`) and `tests/rubric.md` R19 (blocking).
- **2026-12-07.** Correction, on section 01 of the first personal post: "The drafts came fast, and they read like machine text." and "A team that edits AI drafts by hand pays this cost on every document." generalise too boldly; "maybe some teams already have AI drafting system that works for them", and it is not the author's voice. Rule: claim only as far as the evidence reaches; tell the author's experience as theirs; a statement about other teams or the field needs a source. Enforced: `styles/House/SpeaksForOthers.yml` (warning), `tests/rubric.md` R3 (scope added), and the PointingAtReader message, which no longer suggests a story "about a team".
- **2026-12-07.** Correction, on section 02 of the first personal post: "House.PointingAtReader, fired 6 times" introduced a warning without defining it and named a rule by its internal name; "add a link to vale". Also "2 of December / late in November is absolutely irrelevant, use things like recently". Rules: no dates for the author's own process; name a thing by what it does, define a term before relying on it, link a tool on first mention. Enforced: `styles/House/CalendarDates.yml` and `styles/House/InternalNames.yml` (warnings), R4 for definitions and links.
- **2026-12-07.** Correction, on section 02 of the first personal post: "As in software development, a bug fixed once gets a regression test, so it cannot return unseen" puts the reason at the end, is too prosaic, and "cannot return unseen" says nothing concrete; the earlier "Similar to software development, …" had the same shape. Rules: start with the point and give a comparison its own sentence; no vague consequence tail after ", so it cannot / never / won't". Enforced: `styles/House/FramedOpener.yml` and `styles/House/VagueTail.yml` (warnings).
