"""Check the field-guide dataset or ask Grok to compute the same totals."""
import argparse
import csv
import json
import os
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

DATA = Path(__file__).with_name("observatory.csv")


def expected_totals():
    totals = {}
    with DATA.open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            if row["status"] == "complete":
                site = row["site"]
                totals[site] = totals.get(site, 0) + int(row["minutes"])
    return totals


def ask_grok(model, key):
    prompt = (
        "Sum minutes by site for rows with status complete. "
        "Return only a JSON object mapping site names to integer totals. "
        "Use no Markdown.\n\n" + DATA.read_text(encoding="utf-8")
    )
    request = Request(
        "https://api.x.ai/v1/responses",
        data=json.dumps({"model": model, "input": prompt}).encode(),
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
    )
    with urlopen(request, timeout=90) as response:
        envelope = json.load(response)
    if envelope.get("status") != "completed":
        raise ValueError("The API did not return a completed response.")
    chunks = [
        part["text"]
        for item in envelope.get("output", [])
        if item.get("type") == "message"
        for part in item.get("content", [])
        if part.get("type") == "output_text"
    ]
    if not chunks:
        raise ValueError("The response contained no text.")
    return json.loads("".join(chunks))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true", help="Make one billable API call")
    args = parser.parse_args()
    expected = expected_totals()
    if not args.live:
        print(json.dumps(expected, sort_keys=True))
        return
    key, model = os.getenv("XAI_API_KEY"), os.getenv("XAI_MODEL")
    if not key or not model:
        parser.exit(2, "Set XAI_API_KEY and XAI_MODEL for a live request.\n")
    try:
        actual = ask_grok(model, key)
    except HTTPError as exc:
        parser.exit(1, f"API returned HTTP {exc.code}. Check access, model and quota.\n")
    except (URLError, TimeoutError, ValueError, KeyError) as exc:
        parser.exit(1, f"Could not read a usable response: {exc}\n")
    if (not isinstance(actual, dict) or actual != expected
            or any(type(value) is not int for value in actual.values())):
        parser.exit(1, f"Answer mismatch. Expected {expected!r}, received {actual!r}.\n")
    print(f"Verified {model}: {json.dumps(actual, sort_keys=True)}")


if __name__ == "__main__":
    main()
