"""Lighthouse scores and Core Web Vitals for a page, emulating a phone."""
from _common import run

rows = run("lighthouse-audit", {"urls": ["https://www.wikipedia.org/"], "formFactor": "mobile"})
for row in rows:
    print({k: v for k, v in row.items() if k in ("url", "scores", "coreWebVitals", "metrics")})
