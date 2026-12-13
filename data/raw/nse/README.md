# NSE index data (manual download)

NSE does not offer a stable free API, so this file is downloaded by hand.

1. Go to niftyindices.com → Reports → Historical Data → **Total Returns Index**.
2. Index: **NIFTY 50**. Pick the widest date range it allows (do it in chunks if needed, then paste together).
3. Save as `data/raw/nse/nifty50_tri.csv`. The file name must contain `tri` or `total`; it needs a `Date`
   column and a `Total Returns Index` (or `Close`) column. Dates in DD-MM-YYYY are fine.

Until this file exists, A3 builds a **derived** Nifty 50 TRI from the HDFC Nifty 50 index fund (direct)
NAV with its TER added back, and says so in `a3_market_data.thinking.md` and in the report.
