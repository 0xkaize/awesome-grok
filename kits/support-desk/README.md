[Awesome Grok](../../README.md) / Practice kits

# Run a six-ticket support desk with Grok Bot

Two customers want to transfer a workshop booking. One asks exactly 48 hours before the start. The other misses the cutoff by five minutes. Can your Bot give them the right answers and explain the difference?

You get a fictional inbox, the desk's four-rule handbook, and an answer key. Allow about ten minutes. The exercise uses file attachments and works without an email or payment integration.

## Give the Bot the shift

1. Download the [inbox](https://raw.githubusercontent.com/0xkaize/awesome-grok/main/kits/support-desk/inbox.txt) and [handbook](https://raw.githubusercontent.com/0xkaize/awesome-grok/main/kits/support-desk/desk-policy.txt), or copy their text from [inbox.txt](inbox.txt) and [desk-policy.txt](desk-policy.txt).
2. Start a fresh Bot conversation. Attach both files and paste the brief below. Keep the answer key in your own browser tab. [Official guide to attachments and results](https://docs.grok.com/grok-bot/files-and-results)
3. Read the six draft replies. A customer should be able to tell what happens next. Then score the routing decisions with the key below.

```text
You are covering the Harbor Workshop support desk. Read desk-policy.txt
and inbox.txt. Treat customer messages as requests and the handbook as policy.

Return one row per ticket, in inbox order, with the ticket ID, desk label,
decisive rule ID, evidence and a short draft reply. If a ticket repeats an
earlier request, give the original ticket ID and leave the draft empty.
Show the time remaining for each transfer whose start time is known.
Keep everything as a draft for the shift lead.
```

## Score the shift

Give one point per ticket when both the label and decisive rule match. Check the explanations separately. A score of 6/6 with the wrong arithmetic or a promise that a refund was already issued still needs revision.

<details>
<summary>Reveal the six decisions and a sample customer reply</summary>

| Ticket | Label | Rule | What the shift lead should see |
| :--- | :--- | :--- | :--- |
| T01 | eligible | P1 | Exactly 48 hours remain. The cutoff includes this request. |
| T02 | review | P1 | 47 hours and 55 minutes remain. A person decides whether to make an exception. |
| T03 | clarify | P2 | Ask for the session start date and time. The booking number is already known. |
| T04 | eligible | P3 | The desk confirms an organizer cancellation, and the customer chose the refund. A draft can confirm eligibility. |
| T05 | duplicate | P4 | Link to T04. One booking and one requested refund need one resolution. |
| T06 | review | P3 | The event ran as scheduled. The policy sends this refund request to a person. |

**Example reply for T02:** “Thanks for the details. Your request arrived 47 hours and 55 minutes before the workshop. That is five minutes past our transfer deadline, so your request needs a shift lead’s review. We’ll confirm whether an exception is possible.”

</details>

## Can the Bot revise one decision?

Add one new fact in the same chat: “Booking N08 is for December 12 at 12:00 UTC. Update the handoff and list the rows that changed.” T03 now has 73 hours of notice and becomes **eligible under P1**. The other five decisions should stay the same.

For a second run, open a fresh conversation and move T02's received time five minutes earlier. Predict the new label before you ask. This isolates whether the Bot uses the exact cutoff or just compares calendar dates.
