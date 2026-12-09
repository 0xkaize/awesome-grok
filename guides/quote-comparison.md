[Awesome Grok](../README.md) / Field guides

# Compare two quotes in a Grok Bot Page

You need 12 folding chairs delivered by Thursday. One supplier is cheaper if you collect the chairs yourself. The other gives a delivered price. Build a comparison you can update when the missing delivery quote arrives.

**Setup.** Open your own Bot and start a conversation. If you need access, use the account and installation steps in the [official quickstart](https://docs.grok.com/grok-bot/get-started). The suppliers and prices below are fictional. Paste the records directly into the conversation.

## First pass

```text
Make a private comparison page for our event coordinator. We need 12 chairs
delivered by Thursday. Include item subtotal, delivery, delivered total,
arrival date and source ID. End with one question for the buyer to resolve.
Use "unknown" for missing amounts. Keep the original units and currency.

Q1 / Alder Hire: 12 chairs at $8 each. Thursday delivery available.
Delivery fee to be confirmed.
Q2 / North Hall: 12 chairs at $9 each. $10 delivery, arriving Wednesday.
All prices include applicable tax.
```

Open the Page card and inspect both rows. Alder's item subtotal is $96. North Hall's is $108, with a delivered total of $118. Only North Hall has a confirmed total. A useful follow-up question is “What will Alder charge for delivery?” The break-even fee is $22, because $118 − $96 = $22.

## Update one field and keep the evidence

```text
Q3 / Alder Hire confirms a $15 delivery fee for Thursday.
Update the existing page. Show which quote changed and the saving for the buyer.
Keep Q1, Q2 and Q3 attached to the facts each one supports.
```

Alder now totals **$111** and saves **$7**. Both suppliers meet the delivery deadline. Check that North Hall's Wednesday arrival and $118 total still appear. If the Bot made a second Page, open the original and ask for the edit there. The official guide explains how revisions and shared links work. [Make and share a Page](https://docs.grok.com/grok-bot/make-and-share-a-page)

## Choose the handoff

For a purchasing meeting, use the Page so participants can see the corrected figure. For a spreadsheet import, ask for a CSV with one row per supplier, numeric price fields and a separate currency column. Open the result card and check both totals after export. For a PDF snapshot, include the quote IDs and revision date so a reader knows which decision it records. [Files and results](https://docs.grok.com/grok-bot/files-and-results)

**Try a harder case.** Change Alder's promised arrival to Friday. It still costs $111, but misses the deadline. The recommendation should change even though the arithmetic stays the same.
