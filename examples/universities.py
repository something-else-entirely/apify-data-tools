"""Every university in Germany with its student numbers."""
from _common import run

rows = run("european-universities", {"countries": ["DE"], "sortBy": "students", "maxItems": 20})
for row in rows:
    print(f"{row.get('students')!s:>8}  {row.get('name')} ({row.get('city')})")
