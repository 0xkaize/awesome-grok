[Awesome Grok](../README.md) / Field guides

# Make one API call with an answer key

Use the same observing log a reader can solve in chat. The script computes its own reference from the CSV, asks Grok for the result and compares the returned JSON against that reference. It works with Python 3.8+ and the standard library.

## Run the reference offline

From the repository root:

~~~sh
python3 examples/field_report.py
~~~

Expected output:

~~~json
{"Harbor": 95, "Ridge": 65, "Valley": 55}
~~~

Open the [script](../examples/field_report.py) and [input](../examples/observatory.csv) side by side. The inclusion rule is a single equality check on the status column.

## Ask Grok for the same result

1. Follow the official quickstart to set up an API account, credits and an API key. Set `XAI_API_KEY` in your environment. Keep the key out of the repository. [Account and key setup](https://docs.grok.com/developers/quickstart)
2. Set `XAI_MODEL` to a text model ID available to your team. The model directory and pricing page are the places to check before a live run. [Models](https://docs.grok.com/developers/models) · [Pricing](https://docs.grok.com/developers/pricing)
3. Run the command below. It makes one billable request with the eight sample rows. A successful run prints the model ID and the verified totals.

~~~sh
python3 examples/field_report.py --live
~~~

The live path posts to the Responses API, reads message text from its output items, parses JSON, and checks site names, integer values and totals. A perfectly formatted response with the wrong sum still fails. Asking for JSON in the prompt lets you observe formatting failures too.

## Diagnose a failed run

- **Missing configuration** — set both variables in the shell running Python.
- **401 or 403** — check the key and team permissions. **429** — inspect usage and rate limits before repeating a request.
- **Model unavailable** — select an accessible model ID and check retirement notices. [Release notes](https://docs.grok.com/developers/release-notes)
- **JSON or answer mismatch** — inspect whether the model included Markdown, counted an aborted row or returned a number as a string. Keep the local reference constant while testing a prompt revision.

The offline reference was executed for this edition. Live account access, billing and model output remain untested here. For a production extension, compare the provider’s structured-output option with this plain-text baseline and evaluate both on several inputs. [Developer resource shelf](../resources/build.md)
