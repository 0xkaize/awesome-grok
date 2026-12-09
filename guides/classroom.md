[Awesome Grok](../README.md) / Field guides

# Teach the difference between a total and an average

**Audience:** a teacher or tutor working with beginners. **Time:** about 15 minutes. Use the [fictional observing log](../examples/observatory.csv) in a Grok chat. This lesson can run entirely from pasted text.

## Prepare the question

Ask Grok to play a tutor: “Ask me which site had the most completed minutes and which had the longest average completed session. Ask one question at a time. Wait for my calculation before giving a hint. Use only the rows I paste.”

Predict whether the same site can win both comparisons. Work through Harbor first, then Valley. If the tutor jumps to the answer, ask it to show only the eligible session IDs and let you do the division.

## Check the answer key

- Harbor has **95 minutes across three sessions**, or about **31.7 minutes per session**.
- Ridge has **65 across two**, or **32.5**.
- Valley has **55 across one**, or **55**.

Harbor leads on total time. Valley leads on average duration. Valley’s average describes one session, so this log gives limited evidence about its typical night.

## Test transfer

Change the question: “Suppose Valley now records a second completed session of 15 minutes. Which site leads on the average?” Ask the learner to show the denominator. Valley’s new mean is 35, still above Ridge and Harbor. A correct explanation should name both Valley sessions.

**Language variation.** Ask for a Spanish explanation using *total de minutos* and *promedio por sesión*. Have the learner explain the distinction back in English and verify that all numbers still match. [Reusable prompts](../prompts/README.md)
