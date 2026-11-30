"""Which CMS, analytics and frameworks a list of websites runs."""
from _common import run

rows = run("tech-stack-detector", {"urls": ["https://www.wikipedia.org/", "wordpress.org"]})
for row in rows:
    names = [t.get("name") for t in row.get("technologies") or []]
    print(f"{row['url']}: {', '.join(names[:12])}")
