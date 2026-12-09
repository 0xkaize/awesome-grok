[Awesome Grok](../README.md) / Field guides

# Build a weekly digest that notices a correction

A useful recurring Bot has to handle the same item twice. This lab models a small observatory desk receiving updates from different shifts. The first run produces a digest. The second changes a published detail. You can judge both runs with the records below.

**You need** Grok Bot access and a place to keep two output files. Start by pasting the records into the Bot. You can add a connected source after the editorial rules work on this sample. [Set up Grok Bot](https://docs.grok.com/grok-bot/get-started)

## Run one edition by hand

~~~text
Prepare an internal observing bulletin using only the records below.
Make one entry per event ID. Use the latest update time for current details.
Keep tentative events separate. Cite the record ID after every entry.
Return a Markdown file for review. Do not send or publish it.

R1 | 2026-12-01 09:00 UTC | E7 | Confirmed | Harbor viewing, Saturday 18:00 UTC.
R2 | 2026-12-01 10:00 UTC | E8 | Tentative | Valley telescope workshop, Sunday.
R3 | 2026-12-01 11:00 UTC | E7 | Confirmed | Harbor volunteers have the keys.
~~~

Open the file. It should contain **two events**. E7 has a confirmed venue and time from R1 and a logistics update from R3. E8 stays tentative. A newer update replaces older details only where the two conflict. R3 supplies no new time. [Working with Bot files](https://docs.grok.com/grok-bot/files-and-results)

## Introduce a late correction

Add the line below to the **original** input, keep the same brief, and request a second file. Ask for a one-line change note.

~~~text
R4 | 2026-12-02 08:00 UTC | E7 | Confirmed | Harbor start moved to Saturday 19:00 UTC.
~~~

The revised E7 entry should say **19:00 UTC**, cite R4 for the time, and retain the keys detail from R3. The change note should name the move from 18:00 to 19:00. E8 should stay tentative. If the Bot drops the venue or duplicates E7, ask it to group records by event and compare individual fields.

## Turn the exercise into a routine

Save the editorial instructions so they can be reused. Choose a routine trigger that matches the real arrival of your inputs. Make the first scheduled output an internal draft, then inspect a run that includes both an update and a quiet period. Decide what an empty edition should say before connecting a team destination. [Skills and routines](https://docs.grok.com/grok-bot/skills-routines-and-automations) · [Routine trigger reference](https://docs.grok.com/grok-bot/routine-triggers)

When another editor can reproduce both outcomes, use the sharing guide to choose the audience for the final page. Review its contents and access settings before sharing. [Make and share a page](https://docs.grok.com/grok-bot/make-and-share-a-page)
