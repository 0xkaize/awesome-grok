[Awesome Grok](../README.md) / Field guides

# Get a result you can check in ten minutes

A small observatory wants to know which site logged the most completed observing time. You have eight session records, including two sessions that ended early. Work out the answer in Grok, then check it using the original rows.

**You need** a Grok chat and the [eight-row CSV](../examples/observatory.csv). The data is fictional and contains no personal information. Use the raw CSV view to copy the text if uploads are unavailable.

1. Open [Grok](https://grok.com/) and start a chat. Attach the CSV or paste its contents below the prompt.
2. Ask the question below. Keep the original response so you can compare revisions.
3. Trace the winning site's total to its session IDs. Calculate it yourself.
4. Ask a follow-up: “How would the ranking change if aborted sessions counted too?” Write down the new totals before you open the answer key.

~~~text
Which site logged the most completed observing time?
Include only rows whose status is complete. Return one row per site,
the session IDs you counted, and total minutes. Sort highest first.
Give me one sentence I can put in the observatory's weekly report.
~~~

<details>
<summary>Open the answer key after trying it</summary>

Harbor leads with **95 minutes** from S02, S05 and S08 (30 + 45 + 20). Ridge has 65 from S01 and S06. Valley has 55 from S04. The six completed sessions total 215 minutes.

Including aborted sessions gives Harbor 95, Ridge 75 and Valley 70. The ranking stays the same. Checking only the order would miss a filtering error.

![Completed observing minutes by site. Harbor 95, Ridge 65, Valley 55.](../assets/observing-time.svg)

</details>

**If the answer is off**, ask for the included IDs before asking for a new total. A wrong ID points to the filter. Correct IDs with a wrong total point to arithmetic. You can also run the independent [Python check](api.md).

**Go further.** Draft one plain-English sentence for a school newsletter. Keep the unit, the inclusion rule and the site name. The reader should be able to trace every number back to the file. [CSV to Answers cookbook](https://docs.grok.com/cookbook/examples/csv-to-answers)
