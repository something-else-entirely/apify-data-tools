"""Football stadiums in the UK, and where major sports events are held."""
from _common import run

venues = run("sports-venues", {"countries": ["GB"], "sports": ["football"], "minCapacity": 40000, "maxItems": 20})
for v in venues:
    print(f"{v.get('capacity')!s:>7}  {v.get('name')} ({v.get('city')})")
events = run("sports-event-host-calendar", {"sports": ["athletics"], "maxItems": 10})
for e in events:
    print(e.get("name"), "|", e.get("startDate"), "|", e.get("hosts") or e.get("country"))
