"""Treasury par yields from official yearly XML."""
import datetime as dt
import xml.etree.ElementTree as ET
from functools import lru_cache
from urllib.request import urlopen

BASE = ("https://home.treasury.gov/resource-center/data-chart-center/"
        "interest-rates/daily-treasury-rate-archives/par-yield-curve-rates-{}.xml")
NS = "{http://schemas.microsoft.com/ado/2007/08/dataservices}"
PROPS = "{http://schemas.microsoft.com/ado/2007/08/dataservices/metadata}properties"

@lru_cache(maxsize=2)
def _year(year):
    with urlopen(BASE.format(year), timeout=20) as response:
        root = ET.fromstring(response.read())
    rows = []
    for p in root.iter(PROPS):
        date = p.findtext(NS + "NEW_DATE", "")[:10]
        try:
            day = dt.date.fromisoformat(date)
        except ValueError:
            continue
        for code, field in (("DGS2", "BC_2YEAR"), ("DGS10", "BC_10YEAR")):
            try:
                value = float(p.findtext(NS + field, ""))
            except (TypeError, ValueError):
                continue
            rows.append((code, day, value))
    if not rows:
        raise ValueError("No valid Treasury observations returned")
    return rows

def fetch_treasury(code):
    year = dt.date.today().year
    rows = list(_year(year))
    current = [(day, value) for key, day, value in rows if key == code]
    if current and not any(day <= max(d for d, _ in current) - dt.timedelta(days=30) for day, _ in current):
        try:
            rows += _year(year - 1)
        except Exception:
            pass
    return sorted((day, value) for key, day, value in rows if key == code)

