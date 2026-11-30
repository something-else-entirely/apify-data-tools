"""Domain authority and popularity for a list of domains, from open data."""
from _common import run

rows = run("domain-rank-checker", {"domains": ["stripe.com", "https://www.svt.se/nyheter", "a-small-local-shop.se"]})
for row in rows:
    print(f"{row['domain']:30} overall {row['overallScore']!s:>4}  links #{row['linkRank']!s:>8}  {row['popularityTier']}")
