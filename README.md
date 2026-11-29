# Trifecta Inflation Categories — Free JSON Feed

The **Trifecta Inflation Categories** feed publishes the eight major
categories of the U.S. Consumer Price Index — each with its BLS index
level, its 1-month and 12-month percent changes, and its share of the
average household's basket — as one JSON file. The categories are
presented as a heat map and table on the inflation page at
**https://trifectasignals.com/inflation-rate**. All Trifecta feeds are
documented together on the [API page](https://trifectasignals.com/api).

![Trifecta Inflation Categories — category weights and latest changes](preview.png)

## What the feed is

The all-items CPI says what inflation was; the categories say where
it was. Housing is nearly half the basket, so a month's headline
number is mostly a housing story unless the smaller categories move
hard. The feed carries the headline all-items index alongside the
eight major groups, weighted by the BLS relative importance of each
group (December 2025; the eight sum to 100):

| Category | Weight (%) | 1-month, Oct 2026 (%) | 12-month (%) |
| --- | ---: | ---: | ---: |
| Housing | 44.469 | +0.33 | +3.32 (Sep 2026) |
| Transportation | 16.316 | +0.33 | +7.77 (Sep 2026) |
| Food and Beverages | 14.539 | +0.45 | +2.39 (Sep 2026) |
| Medical Care | 8.423 | +0.34 | +1.50 (Sep 2026) |
| Education and Communication | 5.846 | +0.10 | +2.32 (Sep 2026) |
| Recreation | 5.137 | +0.82 | +2.82 (Sep 2026) |
| Other Goods and Services | 2.902 | +0.20 | +4.15 (Sep 2026) |
| Apparel | 2.368 | +0.08 | +3.37 (Sep 2026) |

Energy is not a separate category: the BLS treats it as a
cross-cutting index whose components already sit inside Housing and
Transportation, so a separate entry would double-count.

**The October 2025 gap.** The BLS published no CPI for October 2025
(federal funding lapse), so no 12-month change exists for October
2026 in any series. In the feed, `twelve_month.percent` is `null`
for that month, and `twelve_month.latest_computable` carries the
most recent computable 12-month change with its own as-of month —
the September 2026 figures in the table above.

## The feed

```
GET https://trifectasignals.com/inflation-categories.json
```

Plain JSON over HTTPS, no key, no signup. The data is the BLS
Consumer Price Index for All Urban Consumers (CPI-U), retrieved from
FRED (Federal Reserve Bank of St. Louis), and the file is rebuilt
when a new CPI release lands — monthly, a few days after the release.
Category indexes are seasonally adjusted; the headline all-items
index (CPIAUCNS) is not seasonally adjusted, as carried by the
inflation page pipeline. Percent changes are computed from the
published index levels and rounded to two decimals.

A snapshot of the feed is committed in this repository as
[`inflation-categories.json`](inflation-categories.json) and
refreshed by a scheduled workflow. The live endpoint above is the
source of truth.

### Fields

Top level:

| Field | Type | Description |
| --- | --- | --- |
| `feed` | string | Feed name: `"Trifecta Inflation Categories"`. |
| `url` | string | The inflation page URL. |
| `basis` | string | `"monthly"`. |
| `generated_at` | string | The date the file was generated (`YYYY-MM-DD`). |
| `source` | string | The data source: BLS CPI-U, retrieved from FRED. |
| `weights_as_of` | string | The month of the BLS relative-importance weights (`"2025-12"`). |
| `notes` | array | Notes on seasonal adjustment, the weights, the energy treatment and the October 2025 gap. |
| `headline` | object | The all-items index, in the category shape below. |
| `categories` | array | The eight major groups, in weight order. |

The `headline` object and each entry in `categories`:

| Field | Type | Description |
| --- | --- | --- |
| `name` | string | Category name, e.g. `"Housing"`; `"All items"` for the headline. |
| `series_id` | string | The FRED series id, e.g. `CPIHOSSL` (`CPIAUCNS` for the headline). |
| `seasonally_adjusted` | boolean | True for the eight categories; false for the headline. |
| `weight_percent` | number | BLS relative importance, percent of all items (categories only). |
| `index` | object | The latest index level: `{month, value}`. |
| `one_month` | object | The 1-month percent change: `{percent, as_of}`. |
| `twelve_month` | object | The 12-month percent change: `{percent, as_of}` — `percent` is `null` when no change exists for that month (see the October 2025 gap), in which case `latest_computable` carries `{percent, as_of}` for the most recent computable month. |

### Sample (live values, trimmed)

```json
{
  "feed": "Trifecta Inflation Categories",
  "url": "https://trifectasignals.com/inflation-rate",
  "basis": "monthly",
  "generated_at": "2026-11-29",
  "headline": {
    "name": "All items",
    "series_id": "CPIAUCNS",
    "seasonally_adjusted": false,
    "index": { "month": "2026-10", "value": 337.511 },
    "one_month": { "percent": 0.17, "as_of": "2026-10" },
    "twelve_month": {
      "percent": null,
      "as_of": "2026-10",
      "latest_computable": { "percent": 3.74, "as_of": "2026-09" }
    }
  },
  "categories": [
    {
      "name": "Housing",
      "series_id": "CPIHOSSL",
      "seasonally_adjusted": true,
      "weight_percent": 44.469,
      "index": { "month": "2026-10", "value": 362.242 },
      "one_month": { "percent": 0.33, "as_of": "2026-10" },
      "twelve_month": {
        "percent": null,
        "as_of": "2026-10",
        "latest_computable": { "percent": 3.32, "as_of": "2026-09" }
      }
    },
    "… seven more categories …"
  ]
}
```

## Use it

Ready-to-run examples live in this repository:

- **Python** (standard library only): [`examples/python/inflation_categories.py`](examples/python/inflation_categories.py)
- **JavaScript** (Node 18+, built-in `fetch`): [`examples/javascript/inflation_categories.mjs`](examples/javascript/inflation_categories.mjs)

Each fetches the feed and prints the headline index and every
category's weight, 1-month change and 12-month change — using the
latest computable month where the October 2025 gap leaves the
current 12-month change null.

## Ways people use it

- **Inflation breakdowns without the BLS wrangle.** The eight
  categories, their weights and both change windows in one small
  file — the shape a chart or a newsletter table actually needs.
- **Category heat maps and trackers.** Weight plus change is
  exactly the input a treemap or a category grid is built from;
  the inflation page's own heat map reads the same data.
- **Release-day scripts.** Poll the file after a CPI release and
  the new month's category moves are there in one request.

## FAQ

- **How often does it update?** Monthly, when the BLS publishes a
  new CPI release. The file is rebuilt a few days after the release.
- **Why is the 12-month change null?** The BLS published no CPI
  for October 2025 (federal funding lapse), so no 12-month change
  can be computed for October 2026. `latest_computable` carries the
  September 2026 change instead. This resolves on its own once the
  gap month leaves the 12-month window.
- **Why is there no Energy category?** Energy is a cross-cutting
  BLS index; its components already sit inside Housing and
  Transportation. A ninth entry would double-count, and the eight
  major groups would no longer sum to the full basket.
- **What does it cost?** Nothing. No key, no signup.
- **Can I display it on my site or in my app?** Yes — see Terms
  below. The underlying data is the BLS's published CPI.
- **Is this financial advice?** No. The feed republishes public
  price statistics for information. See Terms.

## Terms

The feed is free to read and display with a visible credit —
"Inflation Categories by Trifecta Signals" — linking back to
https://trifectasignals.com/inflation-rate. The data is the U.S.
Bureau of Labor Statistics' published CPI, provided as-is, without
warranty, and is not financial advice. The Trifecta Signals name
and logo are not licensed by this repository.

The example code in this repository is licensed under the MIT License —
see [LICENSE](LICENSE). The MIT License covers the code only, not the
feed data.

## More from Trifecta Signals

More free market tools, trackers, and research from Trifecta Signals
are collected on the [Resources page](https://trifectasignals.com/resources),
and every Trifecta feed is documented on the
[API page](https://trifectasignals.com/api). See also the companion
daily feeds, the
[Trifecta Fear Gauge](https://github.com/trifectasignals/fear-gauge-feed)
and the
[Trifecta Oscillator](https://github.com/trifectasignals/oscillator-feed).
