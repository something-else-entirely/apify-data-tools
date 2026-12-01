"""SEO audit and broken link checker: crawl a site and list each page's score and issues."""
from _common import run

rows = run("on-page-seo-audit", {"startUrls": ["https://www.python.org/"], "maxPagesPerSite": 10})
for row in rows:
    print(f"{row.get('score')!s:>4}  {row['url']}")
    for issue in row.get("issues") or []:
        print(f"      - {issue}")
