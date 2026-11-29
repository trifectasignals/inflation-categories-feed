// Read the Trifecta Inflation Categories feed and print the headline
// index and the eight major CPI categories.
//
// Each category carries its BLS index level, its 1-month and 12-month
// percent changes, and its December 2025 relative-importance weight.
// The feed is free to read and display with attribution — see the
// repository README for terms.
//
// Feed: https://trifectasignals.com/inflation-categories.json
// Page: https://trifectasignals.com/inflation-rate
//
// Run with Node 18+:  node inflation_categories.mjs

const FEED_URL = "https://trifectasignals.com/inflation-categories.json";

const res = await fetch(FEED_URL);
if (!res.ok) throw new Error(`Feed request failed: ${res.status}`);
const feed = await res.json();

// Format a 12-month change, falling back to the latest computable
// month when the change itself is null (the October 2025 CPI gap).
function twelveMonth(change) {
  if (change.percent !== null) return `${change.percent >= 0 ? "+" : ""}${change.percent.toFixed(2)}% (${change.as_of})`;
  const latest = change.latest_computable;
  return `${latest.percent >= 0 ? "+" : ""}${latest.percent.toFixed(2)}% (${latest.as_of}, latest computable)`;
}
const signed = (v) => `${v >= 0 ? "+" : ""}${v.toFixed(2)}%`;

const head = feed.headline;
console.log(`${feed.feed} — generated ${feed.generated_at}`);
console.log(
  `Headline (all items): index ${head.index.value} (${head.index.month}), ` +
    `1-month ${signed(head.one_month.percent)}, 12-month ${twelveMonth(head.twelve_month)}`
);
console.log("Categories (weight, 1-month, 12-month):");
for (const c of feed.categories) {
  console.log(
    `  ${c.name}: ${c.weight_percent.toFixed(3)}%, ${signed(c.one_month.percent)}, ${twelveMonth(c.twelve_month)}`
  );
}
