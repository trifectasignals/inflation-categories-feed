#!/usr/bin/env python3
"""Read the Trifecta Inflation Categories feed and print the headline
index and the eight major CPI categories.

Each category carries its BLS index level, its 1-month and 12-month
percent changes, and its December 2025 relative-importance weight.
The feed is free to read and display with attribution — see the
repository README for terms.

Feed: https://trifectasignals.com/inflation-categories.json
Page: https://trifectasignals.com/inflation-rate

Standard library only. Run:  python3 inflation_categories.py
"""

import http.client
import json
import urllib.request

FEED_URL = "https://trifectasignals.com/inflation-categories.json"


def fetch_feed(url: str, attempts: int = 3) -> dict:
    """Fetch and parse the feed JSON, retrying truncated transfers."""
    last_error = None
    for _ in range(attempts):
        req = urllib.request.Request(
            url,
            headers={"User-Agent": "inflation-categories-example", "Accept-Encoding": "identity"},
        )
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except (http.client.IncompleteRead, json.JSONDecodeError) as e:
            last_error = e
    raise RuntimeError(f"Could not read the feed after {attempts} attempts") from last_error


def twelve_month(change: dict) -> str:
    """Format a 12-month change, falling back to the latest computable
    month when the change itself is null (the October 2025 CPI gap)."""
    if change["percent"] is not None:
        return f"{change['percent']:+.2f}% ({change['as_of']})"
    latest = change["latest_computable"]
    return f"{latest['percent']:+.2f}% ({latest['as_of']}, latest computable)"


def main() -> None:
    feed = fetch_feed(FEED_URL)
    head = feed["headline"]

    print(f"{feed['feed']} — generated {feed['generated_at']}")
    print(
        f"Headline (all items): index {head['index']['value']} "
        f"({head['index']['month']}), "
        f"1-month {head['one_month']['percent']:+.2f}%, "
        f"12-month {twelve_month(head['twelve_month'])}"
    )
    print("Categories (weight, 1-month, 12-month):")
    for c in feed["categories"]:
        print(
            f"  {c['name']}: {c['weight_percent']:.3f}%, "
            f"{c['one_month']['percent']:+.2f}%, "
            f"{twelve_month(c['twelve_month'])}"
        )


if __name__ == "__main__":
    main()
