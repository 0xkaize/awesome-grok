[Awesome Grok](../README.md) / Prompt library

# Twelve prompts with answer checks

Replace bracketed fields with your material. Each example includes one detail you can verify before trusting the output. These are editorial templates for use in your own sessions.

## Filter a small dataset

*Grok chat · paste rows or attach a file*

~~~text
Use only [DATA]. Filter to [INCLUSION RULE], group by [COLUMN], and sum [VALUE]. Return the row IDs behind each total, then a one-sentence finding. Flag missing or ambiguous values before counting.
~~~

**Try it.** Use the observing log, completed sessions, site and minutes.

**Check.** Harbor must include S02, S05 and S08.

## Check a public claim

*Grok chat with search, or paste the source*

~~~text
Split [CLAIM] into testable statements. For each, find the original record, identify its publisher and quote the shortest relevant passage. Label the claim supported, contradicted or unresolved and explain why.
~~~

**Try it.** All three Apollo 11 astronauts walked on the Moon.

**Check.** A mission homepage link alone is insufficient. Locate Collins’s role.

## Audit a quotation

*Chat with the source text*

~~~text
Locate [QUOTE] in [SOURCE]. Return the matching words and the surrounding sentence. If it is a paraphrase, list the changed words. If you cannot locate it, say so.
~~~

**Try it.** Search “approved on Friday” in “On Friday, the proposal was discussed. Approval came on Monday.”

**Check.** The words do not appear together. The approval day is Monday.

## Reconstruct a timeline

*Chat · paste dated records*

~~~text
From [RECORDS], list event time, publication time, timezone and source separately. Preserve uncertainty. Make a second list of events whose order you cannot determine.
~~~

**Try it.** A notice posted Tuesday describes a Monday meeting; a Wednesday correction changes its venue.

**Check.** The correction is a separate event. Tuesday is the notice date.

## Tutor one step at a time

*Chat · no tools required*

~~~text
Teach [CONCEPT] using [DATA]. Ask one question, wait for my calculation, then give the smallest useful hint. End with a new example that changes the denominator.
~~~

**Try it.** Teach average duration using the observatory CSV.

**Check.** The learner can explain why Valley leads on average.

## Translate a product note

*Chat · paste text and glossary*

~~~text
Translate [TEXT] into [LANGUAGE] for [AUDIENCE]. Preserve [GLOSSARY] and all product labels. List uncertain terms after the translation.
~~~

**Try it.** Translate “Open the Field Log and mark the session complete” into Spanish. Keep “Field Log” verbatim.

**Check.** The interface label must still match the screen.

## Turn notes into assignments

*Grok Bot or chat · paste notes*

~~~text
Turn [NOTES] into decisions, actions and open questions. For each action include owner, due date and the sentence that assigns it. Mark unstated details as unknown.
~~~

**Try it.** “Mira will check the projector. Friday might work.”

**Check.** A tentative Friday does not become a due date.

## Direct a single visual change

*Grok Imagine · image access*

~~~text
Show [SUBJECT] on [SURFACE] from [ANGLE] with [LIGHTING]. Preserve [FIXED DETAILS]. Keep text out of frame.
~~~

**Try it.** Orange enamel cup, teal table, three-quarter view. Change soft window light to hard sunlight.

**Check.** A viewer can identify the change from the shadow.

## Review a small function

*Grok Build or chat · provide code*

~~~text
Trace [FUNCTION] for [INPUTS]. Show expected and observed values. Propose the smallest change and one regression test. Label any result you inferred without running it.
~~~

**Try it.** An average function divides the sum by the number of unique values. Try [2, 2, 8].

**Check.** Correct mean is 4. The bug gives 6.

## Draft a support reply

*Grok Bot or chat · provide policy and ticket*

~~~text
Draft a reply to [TICKET] using only [POLICY]. Quote the line supporting each promise in a separate reviewer note. List anything that needs a human decision.
~~~

**Try it.** Policy allows exchanges within 14 days. A buyer requests a cash refund on day 9.

**Check.** The draft cannot promise a cash refund.

## Prepare a research brief

*Chat with search or supplied records*

~~~text
Answer [QUESTION] for [AUDIENCE] in [WORD LIMIT] words. Give a source for each numerical claim, state its denominator and note one limitation that changes interpretation.
~~~

**Try it.** Explain the World Cup response study to a newsletter editor in 100 words.

**Check.** The figures are about assessed replies during one event.

## Review an action before execution

*Grok Bot · draft-only trial*

~~~text
Using [INPUT], prepare [PROPOSED CHANGE] for review. List affected records, evidence and unresolved details. End after showing the draft.
~~~

**Try it.** Prepare ticket updates from meeting notes with no connected write tools.

**Check.** The proposed records and the source sentences can be compared before anyone applies a change.
