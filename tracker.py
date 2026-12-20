"""Small fixed-income watchlist framework. Run locally with Python 3."""
import csv
import datetime as dt
import html
import io
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent
SERIES = {"DGS2": "2-year Treasury par yield", "DGS10": "10-year Treasury par yield", "BAMLC0A0CM": "Investment-grade corporate OAS"}

def fetch_series(code):
    if code in ("DGS2", "DGS10"):
        from treasury import fetch_treasury
        return fetch_treasury(code)
    url = f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={code}"
    request = Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urlopen(request, timeout=20) as response:
        rows = list(csv.DictReader(io.TextIOWrapper(response, encoding="utf-8-sig")))
    values = []
    for row in rows:
        try:
            day = dt.date.fromisoformat(row.get("observation_date", row.get("DATE", "")))
            value = float(row[code])
            values.append((day, value))
        except (ValueError, KeyError, TypeError):
            continue
    if not values:
        raise ValueError("No valid observations returned")
    return sorted(values)

def market_rows():
    result = []
    for code, label in SERIES.items():
        link = "https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView" if code in ("DGS2", "DGS10") else f"https://fred.stlouisfed.org/series/{code}"
        try:
            values = fetch_series(code)
            day, value = values[-1]
            cutoff = day - dt.timedelta(days=30)
            prior = next((x for x in reversed(values) if x[0] <= cutoff), None)
            change = f"{(value - prior[1]) * 100:+.0f} bp vs {prior[0]}" if prior else "Not available"
            result.append(f"<tr><td><a href='{link}'>{html.escape(label)}</a></td><td>{day}</td><td>{value:.2f}%</td><td>{change}</td></tr>")
        except Exception as exc:
            result.append(f"<tr><td><a href='{link}'>{html.escape(label)}</a></td><td colspan='3'>Unavailable: {html.escape(str(exc))}</td></tr>")
    return "".join(result)

def municipal_rows():
    path = ROOT / "muni.csv"
    if not path.exists():
        path.write_text("date,description,yield_pct,source,notes\n", encoding="utf-8")
    with path.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    result = []
    for row in rows:
        cells = [html.escape(row.get(k) or "") for k in ("date", "description", "yield_pct", "source", "notes")]
        result.append("<tr>" + "".join(f"<td>{cell}</td>" for cell in cells) + "</tr>")
    return "".join(result) or "<tr><td colspan='5'>No municipal observations yet. Add verified data to muni.csv.</td></tr>"

def credit_rows():
    path = ROOT / "credit.csv"
    if not path.exists():
        path.write_text("date,description,spread_pct,source,notes\n", encoding="utf-8")
    with path.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    result = []
    for row in rows:
        cells = [html.escape(row.get(k) or "") for k in ("date", "description", "spread_pct", "source", "notes")]
        result.append("<tr>" + "".join(f"<td>{cell}</td>" for cell in cells) + "</tr>")
    return "".join(result) or "<tr><td colspan='5'>No credit observations yet. Add verified data to credit.csv.</td></tr>"

views = ROOT / "views.txt"
if not views.exists():
    views.write_text("Date:\nMy view:\nEvidence and source:\nRisks / what would change my view:\n", encoding="utf-8")
page = """<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Fixed Income Watchlist</title><style>body{font:16px system-ui;max-width:1000px;margin:40px auto;padding:0 20px;background:#f5f7fa;color:#172436}h1{margin-bottom:5px}h2{margin-top:32px}table{border-collapse:collapse;width:100%;background:white}th,td{border:1px solid #d7e0e8;padding:10px;text-align:left}th{background:#e9f0f5}pre{white-space:pre-wrap;background:white;padding:16px;border:1px solid #d7e0e8}a{color:#075a86}.muted{color:#526372}</style>
<h1>Fixed Income Watchlist</h1><p class="muted">Personal research framework · Refresh by running tracker.py</p>
<h2>Market indicators</h2><p>Daily observations, not live quotes. Changes compare the latest value with the last observation on or before 30 calendar days earlier, in basis points.</p>
<table><tr><th>Indicator and source</th><th>Observation date</th><th>Value (percent)</th><th>30-day change</th></tr>""" + market_rows() + """</table>
<p>Corporate OAS is the ICE BofA investment-grade index spread, not a specific bond yield. It is published by ICE Data Indices via FRED and is copyrighted; review its series notes before sharing.</p>
<h2>Corporate credit observations</h2><p>Manual entries from credit.csv. Record spread in percent with date and source; identify the bond or index and review credit, maturity, liquidity and call risk. These are not live quotes.</p><table><tr><th>Date</th><th>Bond or index</th><th>Spread %</th><th>Source</th><th>Notes / risks</th></tr>""" + credit_rows() + """</table><h2>Municipal bond observations</h2><p>Manual entries from muni.csv; verify date, maturity, tax status, call terms and source. The framework does not fetch municipal data automatically. Source example: <a href="https://emma.msrb.org/">MSRB EMMA</a>.</p>
<table><tr><th>Date</th><th>Bond or benchmark</th><th>Yield %</th><th>Source</th><th>Notes / risks</th></tr>""" + municipal_rows() + """</table>
<h2>My view</h2><p>Edit views.txt to record your own thesis, evidence, risks and what might change it.</p><pre>""" + html.escape(views.read_text(encoding="utf-8")) + """</pre>
<p class="muted">Research framework only. Values can be delayed or revised, dates can differ, and indicators alone are not trading signals. Review credit, duration, liquidity, tax and call risks before drawing conclusions.</p></html>"""
(ROOT / "report.html").write_text(page, encoding="utf-8")
print(f"Report: {ROOT / 'report.html'}")
print("Edit muni.csv, credit.csv and views.txt; rerun to refresh. Data may be delayed.")
