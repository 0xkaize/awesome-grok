![Grok Bot. A pale rounded head with two tilted black eyes beside the title on a dark star field.](assets/awesome-grok.jpg)

<h1 align="center">Awesome Grok</h1>

<p align="center">A field guide to <strong>Grok Bot</strong> and the wider Grok ecosystem.<br>Give your Bot a job, open the file it makes, and check the result yourself.</p>

<p align="center">
  🤖 <a href="guides/bot.md"><strong>Give your Bot a job</strong></a> &nbsp;·&nbsp;
  🧪 <a href="kits/support-desk/README.md"><strong>Try the challenge</strong></a> &nbsp;·&nbsp;
  🎨 <a href="guides/studio.md"><strong>Enter the studio</strong></a> &nbsp;·&nbsp;
  📚 <a href="resources/README.md"><strong>Browse 63 resources</strong></a>
</p>

<p align="center">Curated by <a href="https://x.com/0x_kaize"><strong>@0x_kaize</strong></a>. Follow on X for more Grok finds. Star the repo to keep the guides handy.</p>

---

## Can your Bot spot five minutes?

A workshop allows booking transfers with **at least 48 hours’ notice**. Both bookings are confirmed. All times are UTC. Which request can the support desk approve under its standard rule?

| Ticket | Request received | Workshop starts |
| :--- | :--- | :--- |
| **T01** | Dec 9 · 09:00 | Dec 11 · 09:00 |
| **T02** | Dec 9 · 10:05 | Dec 11 · 10:00 |

<details>
<summary><strong>Reveal the decision</strong></summary>

**T01 qualifies.** Exactly 48 hours remain, and the rule includes the cutoff. **T02 needs human review.** The customer gave 47 hours and 55 minutes’ notice. A draft that automatically rejects the second customer also misses the policy: a shift lead can consider an exception.

</details>

**Give Grok Bot the whole shift.** Attach the fictional inbox and handbook, ask for six draft decisions, then score them against the answer key. [Run the challenge →](kits/support-desk/README.md) · [Open the inbox](kits/support-desk/inbox.txt) · [Read the handbook](kits/support-desk/desk-policy.txt)

## What do you want to do?

| Pick a job | What you’ll make |
| :--- | :--- |
| [Compare two supplier quotes](guides/quote-comparison.md) | A Page that shows which supplier wins once the missing delivery fee arrives. |
| [Turn meeting notes into a handoff](guides/bot.md) | A file of decisions, owners and deadlines, with each item tied to a note. |
| [Brief a team every week](guides/weekly-digest.md) | Two editions of a bulletin, with a late correction carried into the second. |
| [Check a claim from X](guides/research.md) | A source note someone else can use to reproduce your verdict. |
| [Teach with an observing log](guides/classroom.md) | A short lesson where different sites win on total and average observing time. |
| [Direct an image](guides/studio.md) | Two shots of one subject with a lighting change you can judge by eye. |
| [Make a first API call](guides/api.md) | A small Python program that scores Grok’s answer against known totals. |

**New to Grok?** Start with the [ten-minute chat exercise](guides/first-ten-minutes.md). Already have a project? [Pick a learning path](guides/paths.md) or [copy a prompt](prompts/README.md).

## Your first Grok Bot task

Open your Bot, paste this brief, and inspect the Page it returns. New users can check device support and account setup in the [official quickstart](https://docs.grok.com/grok-bot/get-started).

```text
Compare two offers for 12 chairs delivered by Thursday.
Alder: $8 per chair. Thursday delivery available; fee pending.
North Hall: $9 per chair plus $10 delivery. Arrives Wednesday.
Return a comparison page with item subtotal, delivery, delivered total
and arrival day. Tell me what we still need to know before choosing.
```

**Try the revision.** Tell the Bot that Alder has confirmed $15 delivery. Open the same Page again. Alder should now total **$111**, saving **$7** against North Hall. [Full brief and answer key →](guides/quote-comparison.md)

## Give your Bot a repeatable job

A shift handoff makes a good first workflow. Start with a few meeting notes and ask for a file listing the decision, owner and deadline. Introduce one ambiguous sentence on the second run. Does the Bot flag the missing owner or silently assign the work to someone? [Try the meeting-recap exercise](guides/bot.md)

<details>
<summary><strong>File, Page, Skill or Routine?</strong> Choose what your Bot should produce or remember.</summary>

- **File** · Ask for a format the recipient can open, such as a CSV or a Markdown handoff. Check one row against the original notes. [Files and results](https://docs.grok.com/grok-bot/files-and-results)
- **Page** · Keep a comparison at one link as the figures change. Reopen the link after a correction and inspect the changed value. [Pages and sharing](https://docs.grok.com/grok-bot/make-and-share-a-page)
- **Skill** · Save a method that already worked. Try it on a new example with a missing owner or deadline. [Skills and routines](https://docs.grok.com/grok-bot/skills-routines-and-automations)
- **Routine** · Choose what starts the next run. Test the trigger with one matching event and one near miss. [Trigger reference](https://docs.grok.com/grok-bot/routine-triggers)
- **On your phone** · Open the same conversation to review a result or respond to an approval away from your desk. [Mobile guide](https://docs.grok.com/grok-bot/mobile)

</details>

**Practice the whole loop.** Run a weekly bulletin with two events, add a late correction, and check whether the revised edition preserves the facts that still apply. The exercise includes both inputs and the expected changes. [Weekly digest lab](guides/weekly-digest.md)

## How teams use Grok Bot

**Design — from an idea to a reviewable interaction.** A designer on the Grok Bot team describes trying several ways to summon a Bot, including an exploration built around the Mac display notch. Read the account for the design question and the iterations. Then inspect the Proto Bot template to see how a draft pull request, screenshots and a short recording can support a design review. **Try it:** choose one interaction in your product and write down what a reviewer should be able to see in a five-second clip. [Designer’s account](https://grok.com/guides/bot/designing-grok-bot-with-grok-bot) · [Proto Bot template](https://grok.com/marketplace/bots/proto-bot)

**Operations — reconcile an exception.** The accounting team describes five Bots with distinct jobs. The cash applications example is worth reading for what happens when a payment and an invoice disagree. **Try it:** give your Bot a fictional $120 invoice and a $115 receipt. Ask for the discrepancy, both record IDs and a question for the reviewer. The $5 gap is evidence; its cause still needs investigation. [Accounting team’s walkthrough](https://grok.com/news/grok-bot-accounting)

**Meetings — recover a decision and its owner.** On eligible plans, a Bot can join a supported meeting after approval and admission, then return notes and action items. Use the pasted-notes exercise first to decide what a good recap looks like. For a live trial, compare one assignment with the words that actually assigned it. [Meeting setup and plan requirements](https://docs.grok.com/grok-bot/meetings) · [Practice with sample notes](guides/bot.md)

**Looking for a starting template?** The official directory groups Bots by job, including sales, recruiting, engineering and everyday work. Open one close to your own job, inspect its inputs, and try a completed task whose outcome you already know. [Browse Bot templates](https://grok.com/guides/bot/templates)

## Research, learning and data

- **Check a claim from X.** Save the original wording, ask for the underlying record, then read the passage that supports the verdict. The Apollo 11 exercise turns on one verb: all three astronauts *flew* on the mission, but only two *walked* on the Moon. [Work through the claim](guides/research.md)
- **Teach with eight rows of data.** Use the same observing log to ask two different questions: which site had the most observing time, and which had the longest average session? A different site wins each comparison. [Lesson and answer key](guides/classroom.md) · [Download the CSV](examples/observatory.csv)
- **Build a research tool.** Use X Search to locate posts and Web Search to look for the underlying records. Save the post URL and the record URL separately so a reader can trace the claim in both directions. These references cover the developer API. [X Search](https://docs.grok.com/developers/tools/x-search) · [Web Search](https://docs.grok.com/developers/tools/web-search)

[![Among 317 Grok replies studied during the 2026 World Cup, 190 were classified as correct, 85 incorrect and 42 partially correct.](assets/world-cup-checks.svg)](guides/research.md)

Maldita.es counted individual replies and also averaged results by claim, because a single viral claim could attract multiple answers. The choice changes the headline figure. [Read the study and its methodology](https://maldita.es/investigaciones/20261027/grok-artificial-intelligence-chatbts-world-cup/)

## Inside the studio

[![Two views of an orange enamel cup. Soft window light on the left becomes hard sunlight on the right. Open the lighting lesson.](assets/lighting-study.jpg)](guides/studio.md)

**Can you tell which instruction changed?** Look at the shadow inside the handle. The [lighting lesson](guides/studio.md) gives you both briefs and a way to judge your own pair. The image above is an editorial illustration for the exercise.

**Take the same shot into motion.** Use the first image as a starting frame, keep the camera locked and ask for one movement, such as steam rising. Check the handle at the beginning, middle and end. For a separate audio exercise, transcribe a spoken line containing a time and a place, then check both against the recording. [Image-to-video API](https://docs.grok.com/developers/model-capabilities/video/image-to-video) · [Speech-to-text API](https://docs.grok.com/developers/model-capabilities/audio/speech-to-text)

## Build with the API

Start with an input that has a known answer. This repository includes an eight-row CSV and a Python script that calculates the reference locally. From the repository root, run:

```sh
python3 examples/field_report.py
```

Expected totals in minutes: **Harbor 95 · Ridge 65 · Valley 55**. The script can also make one paid Grok request and compare the response to those totals. The guide covers credentials, model selection and failure cases. [Run the API lab](guides/api.md) · [Read the script](examples/field_report.py)

**Three useful extensions**

- **Validate the response shape.** Use the Responses API’s JSON Schema option to require typed fields, then check the numbers against the independent reference. A valid integer can still be the wrong total. [Structured outputs](https://docs.grok.com/developers/model-capabilities/text/structured-outputs)
- **Use an existing framework.** TypeScript teams can use the Vercel AI SDK provider. Python teams using Pydantic AI can inspect its xAI model setup. Choose the one that fits the application you already have. [Vercel AI SDK](https://ai-sdk.dev/providers/ai-sdk-providers/xai) · [Pydantic AI](https://pydantic.dev/docs/ai/models/xai/)
- **Estimate the next run.** Record the model, tool calls and usage for a single request. Use the current rates before scaling to a folder of files. [API pricing](https://docs.grok.com/developers/pricing) · [Cost tracking](https://docs.grok.com/developers/cost-tracking)

## Which Grok do I need?

- **Grok chat** is a good first stop for writing, explaining, comparing and exploring a file. [Open Grok](https://grok.com/) · [Website and app FAQ](https://docs.grok.com/grok/faq)
- **Grok on X** is where to start with a post or public discussion. Eligible accounts can also use **`@bot`** to hand a thread to their connected Grok Bot. [Grok on X](https://help.x.com/en/using-x/about-grok) · [How the Bot handoff works](https://docs.grok.com/grok-bot/tag-on-x)
- **Grok Bot** is for delegated work with files, apps and reusable instructions. Start with a task you can review yourself. [Bot quickstart](https://docs.grok.com/grok-bot/get-started)
- **Grok Imagine** is the creator surface for visual work. Check the access offered to your account before starting a generation. [Open Imagine](https://grok.com/imagine) · [Consumer plans](https://grok.com/pricing)
- **Grok Build** works alongside a codebase. Use it to trace a function, understand a project or review a diff. [Terminal UI guide](https://docs.grok.com/build/overview)
- **The xAI API** is for software you write. Choose the model, control the inputs and evaluate outputs inside your application. [First request](https://docs.grok.com/developers/quickstart)

## Browse the library

📚 **[Open the full catalog](resources/README.md)** · 🗺️ **[Follow a learning path](guides/paths.md)** · ✍️ **[Browse the prompt collection](prompts/README.md)**

- [Chat, X and everyday work](resources/everyday.md) — product help, privacy settings, plans and workshops.
- [Grok Bot and team workflows](resources/bots.md) — Bot setup, templates, support queues, Linear and editing workflows.
- [Research, documents and data](resources/research.md) — fact-checking studies, cited answers, receipts, feedback and morning briefings.
- [Images, video and voice](resources/studio.md) — image direction, live interpretation and dubbing.
- [Coding, the API and integrations](resources/build.md) — project rules, SDK examples, function calling, LangChain, Vercel and n8n.
- [Models, cost and reliability](resources/operations.md) — model changes, usage, evaluations and incident status.

**Have a minute?** Pick a [website with a one-minute exercise](guides/sites.md) and try it in a new tab.

## When something goes wrong

<details>
<summary>I tagged @bot on X. Where is the result?</summary>

On an eligible account, the public reply confirms the handoff. Open the main Bot’s conversation for the actual work. If there was no confirmation, check account linking, regional availability and the post’s attachments. The official guide lists cases where a tag gets no reply. [X handoff troubleshooting](https://docs.grok.com/grok-bot/tag-on-x)

</details>

<details>
<summary>Why did my new routine miss an existing item?</summary>

Event triggers listen for activity after setup. Create a fresh matching event, then inspect the run in the Bot chat. For a watched page, the initial check establishes what was already there. [Routine trigger behavior](https://docs.grok.com/grok-bot/routine-triggers)

</details>

<details>
<summary>How can a teammate see the Page I made?</summary>

A new Page starts private. Open Share on the Page, choose an audience available to your account and copy its link. Ask one intended reader to open it. The same guide explains how to export a PDF when someone needs a snapshot. [Page access and export](https://docs.grok.com/grok-bot/make-and-share-a-page)

</details>

## Help edit the next edition

A particularly good submission is a small example other people can reproduce. Include a direct link, something to try, and one way to tell whether it worked. [Contribute a resource or correction](CONTRIBUTING.md) · [Find the curator on X](https://x.com/0x_kaize)

Independent community project by Kaize. Resource selection and checks are documented in the [library notes](resources/README.md). [Artwork and figure sources](assets/credits.md)
