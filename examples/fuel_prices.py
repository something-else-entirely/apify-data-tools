"""Diesel prices at every fuel station in Paris, from France's official feed."""
from _common import run

rows = run("eu-fuel-prices", {"countries": ["FR"], "fuels": ["diesel"], "cities": ["Paris"], "maxItems": 100})
rows.sort(key=lambda r: (r.get("prices") or {}).get("diesel", {}).get("price") or 99)
for row in rows[:10]:
    print(row.get("name") or row.get("address"), (row.get("prices") or {}).get("diesel"))
