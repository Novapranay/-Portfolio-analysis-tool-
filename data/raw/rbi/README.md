# RBI CPI (manual download)

1. Go to RBI DBIE (data.rbi.org.in) → Prices → **Consumer Price Index (Combined), all-India, General**.
2. Export the monthly series.
3. Save as `data/raw/rbi/cpi.csv` with two columns: `date,index` (first column a date, second the index level).

Until this file exists, A3 uses the World Bank's yearly India CPI inflation (cached in `data/cache/`), spread
evenly over the months, with 2026 filled at 3.5% (labelled **synthetic**).
