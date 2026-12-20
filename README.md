# Fixed Income Investment Opportunity

A local research watchlist for exploring Treasury, municipal and corporate debt opportunities. It does not place trades or generate buy/sell recommendations.

## Run
Requires Python 3 and an internet connection; no third-party packages.
1. In this folder, run `python3 tracker.py`.
2. Open `report.html` in a browser.
3. Edit the local inputs below and rerun the script to refresh. The report is replaced; input files are preserved.

## Inputs and indicators
- U.S. Treasury 2- and 10-year par yields: the script reads the official annual XML. It reports the latest observation and change in basis points versus the last observation on or before 30 calendar days earlier. If history is missing, the change is unavailable.
- Investment-grade corporate OAS: the script attempts FRED series BAMLC0A0CM. This is an index spread, not an individual bond yield. The request timed out in testing on December 20, 2026; the report shows an error instead of inventing data.
- `credit.csv`: manually enter `date,description,spread_pct,source,notes`. Identify the bond or index and quote the spread in percent. Verify source and date.
- `muni.csv`: manually enter `date,description,yield_pct,source,notes`. MSRB EMMA is one possible source; verify maturity, tax status and call terms.
- `views.txt`: record your own thesis, evidence, risks and what could change your view. No observations or views are supplied by default.

## Sources and limitations
Treasury: https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView
FRED: https://fred.stlouisfed.org/series/BAMLC0A0CM
MSRB EMMA: https://emma.msrb.org/
Treasury retrieval was tested on December 20, 2026. Subsequent availability depends on the source and network. Data can be delayed or revised and are not live quotes. The ICE BofA index data are copyrighted by ICE Data Indices; check its series notes before sharing.

This is a research aid, not a trading signal. Consider credit, duration, liquidity, tax and call risks. A wider spread alone is not a buy signal. `report.html`, the manual CSVs and `views.txt` are excluded by `.gitignore`.

