[Awesome Grok](../README.md) / Field guides

# Give Grok Bot a job with a clear finish line

Build a meeting-recap Bot that turns rough notes into a reviewable handoff. The final artifact is a short Markdown file. The exercise works with a single pasted input and requires no calendar, inbox or project-management connection.

**Start here.** Follow the official setup guide, check the eligible plans and supported platforms, sign in and open your Bot. A chat-only reader can practice the text transformation by pasting the same exercise into Grok. [Grok Bot setup](https://docs.grok.com/grok-bot/get-started)

## Brief the Bot

~~~text
Prepare a file called handoff.md for the next shift. Include Decisions,
Assigned work and Open questions. Give each action an owner and due date
only when the notes state one. Mark missing values “Unassigned” or “Unscheduled”.
Attach the exact note number to each item. Return the file for review.

1. We chose Harbor for Saturday's public viewing.
2. Mira will check the projector by Friday.
3. Someone should confirm wheelchair access.
4. A second telescope might help if attendance exceeds 30.
~~~

## Review the artifact

Open the resulting file and follow its references back to the notes. Harbor is the only settled venue. Mira owns one action with a Friday deadline. The access check has no named owner or deadline. The second telescope is conditional. If the Bot assigns it to Mira or treats it as approved, revise the brief and run the same input again.

~~~mermaid
flowchart LR
    A[Meeting notes] --> B[Bot drafts handoff]
    B --> C{Owner and date supported?}
    C -->|Yes| D[Reviewer accepts file]
    C -->|No| E[Flag missing evidence]
    E --> B
~~~

## Make it useful to a team

Try a second input: “Ravi proposed Friday. No date was agreed.” The output should preserve the disagreement. Once both examples pass, turn the instructions into a reusable template. If you later connect Linear or another shared workspace, inspect the proposed changes before granting write access. [Templates](https://grok.com/guides/bot/templates-for-grok-bot) · [Approvals](https://docs.grok.com/grok-bot/approvals-security-and-privacy) · [Linear workflow](https://grok.com/guides/bot/grok-bot-for-linear)

**Starting on X?** Grok on X can answer questions about a post. Eligible users can tag `@bot` to hand an X task to their connected Grok Bot and follow the work in the Bot app. Read the current regional and account conditions before trying the handoff. [Grok on X](https://help.x.com/en/using-x/about-grok) · [Tag @bot on X](https://docs.grok.com/grok-bot/tag-on-x)
