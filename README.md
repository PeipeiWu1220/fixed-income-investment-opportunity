# Fixed Income Investment Opportunity

A small Python research framework for monitoring Treasury yields, investment-grade credit spreads and manually entered municipal observations. It does not place trades or generate buy/sell recommendations.

## Run
Requires Python 3 and an internet connection; no third-party packages.
1. In this folder, run `python3 tracker.py`.
2. Open `report.html` in a browser.
3. To refresh, run the script again. It replaces the local report but preserves your notes and municipal entries.

## Intended output
The initial FRED requests timed out in testing, so live data retrieval has not yet been verified.

- FRED DGS2 and DGS10: 2- and 10-year constant-maturity Treasury yields.
- FRED BAMLC0A0CM: ICE BofA US Corporate Index option-adjusted spread for investment-grade corporate debt. This is an index spread, not an individual bond yield.
- Latest valid observation and the change in basis points from the last observation on or before 30 calendar days earlier. Each series has its own observation date.
- Municipal data are manual for now: add rows to `muni.csv` with date, description, yield_pct, source and notes. No municipal observations are supplied by default.
- Edit `views.txt` with your own thesis, evidence and risks. The script never invents a view.

## Sources and limitations
FRED: https://fred.stlouisfed.org/series/DGS2, https://fred.stlouisfed.org/series/DGS10 and https://fred.stlouisfed.org/series/BAMLC0A0CM. The corporate index data are copyrighted by ICE Data Indices; review the series notes before sharing.
MSRB EMMA is a possible municipal source: https://emma.msrb.org/. Verify each observation, date, maturity, tax status, call terms and source. Data may be delayed or revised; indicators and differing maturities are not directly comparable without further analysis.
If a feed is unavailable, the report shows the error rather than fabricating data. Research only; consider credit, interest-rate, liquidity and tax risks. Further data integration and testing remain to be done.
