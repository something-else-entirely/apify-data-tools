"""Open IT tenders in Europe, and who won IT contracts in the last 30 days, from TED."""
from _common import run

tenders = run("eu-tenders", {"keywords": ["software"], "publishedWithinDays": 7, "maxItems": 20})
for t in tenders[:10]:
    print("TENDER", t.get("title"), "|", t.get("buyer"), "|", t.get("deadline"))
awards = run("eu-contract-awards", {"cpvCodes": ["72000000"], "publishedWithinDays": 30, "maxItems": 20})
for a in awards[:10]:
    print("AWARD ", a.get("title"), "|", a.get("winners"), "|", a.get("value"))
