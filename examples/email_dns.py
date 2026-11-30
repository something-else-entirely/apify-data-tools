"""Mail provider, SPF, DMARC and DKIM for a list of domains."""
from _common import run

rows = run("domain-email-dns-checker", {"domains": ["github.com", "stripe.com", "example.com"]})
for row in rows:
    spf, dmarc = row.get("spf") or {}, row.get("dmarc") or {}
    print(f"{row['domain']:15} score {row.get('securityScore')!s:>4}  mail {row.get('mailProviders')}  "
          f"SPF {spf.get('all')} ({spf.get('lookups')} lookups)  DMARC {dmarc.get('policy')}  senders {spf.get('senders')}")
