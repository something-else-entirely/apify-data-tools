# Data tools on Apify: Python examples

Most data work starts with the same need: a clean table from a source you can trust, without first
building and hosting a scraper. This repository holds small, runnable Python examples for thirteen data
tools we publish on [Apify Store](https://apify.com/somethingelseenirely), from domain authority and SEO
audits to official EU fuel prices and public tenders.

Every tool runs on Apify's infrastructure and is priced per result, so there is nothing to host. Each one
reads official or openly licensed data rather than scraping sites that forbid it.

## Quick start

```bash
pip install -r requirements.txt
export APIFY_TOKEN=...        # from https://console.apify.com/settings/integrations
python examples/domain_rank.py
```

Each example runs one tool on a small sample input and prints the rows. Change the input in the script
to your own list; a free Apify account is enough to try them.

The examples call each tool by its permanent Apify ID (listed in [examples/_common.py](examples/_common.py)),
so a look-alike account name can never stand in for it, and every run is capped at $0.25 of charges.
For bigger inputs, raise the cap with `MAX_CHARGE_USD=2`.

## The tools

| Tool | What you get | Price | Example |
| --- | --- | --- | --- |
| [Domain Rank Checker](https://apify.com/somethingelseenirely/domain-rank-checker) | Link rank (Majestic Million), popularity tier (Chrome UX Report) and 1-100 scores for any list of domains | $0.002 per domain found; others free | [domain_rank.py](examples/domain_rank.py) |
| [SEO Audit & Broken Link Checker](https://apify.com/somethingelseenirely/on-page-seo-audit) | A 0-100 score and plain-words issues per page, and for a crawled site a report with broken links, duplicates, sitemap problems and AI crawler access; on request, JavaScript rendering with lab Core Web Vitals and the changes since the last run | $0.003 per page | [seo_audit.py](examples/seo_audit.py) |
| [Email & DNS Domain Checker](https://apify.com/somethingelseenirely/domain-email-dns-checker) | Mail provider, SPF with its true lookup count and sending services, DMARC, DKIM, DNS host and SSL certificate | $0.002 per domain | [email_dns.py](examples/email_dns.py) |
| [Website Technology Detector](https://apify.com/somethingelseenirely/tech-stack-detector) | CMS, ecommerce platform, analytics, CDN and frameworks from 7,700 fingerprints | $0.001 per site | [tech_stack.py](examples/tech_stack.py) |
| [Lighthouse Audit](https://apify.com/somethingelseenirely/lighthouse-audit) | Performance, accessibility, SEO and best-practice scores plus Core Web Vitals, in real Chrome | $0.004 per page | [lighthouse.py](examples/lighthouse.py) |
| [EU Fuel Prices](https://apify.com/somethingelseenirely/eu-fuel-prices) | Current pump prices at every station in France, Spain and Italy, from the governments' feeds | $0.0005 per station | [fuel_prices.py](examples/fuel_prices.py) |
| [EU Tenders](https://apify.com/somethingelseenirely/eu-tenders) | Open public tenders across Europe from TED, the EU's official journal | $0.002 per notice | [ted.py](examples/ted.py) |
| [EU Contract Awards](https://apify.com/somethingelseenirely/eu-contract-awards) | Who won which public contracts, and for how much, from TED award notices | $0.002 per award | [ted.py](examples/ted.py) |
| [European Universities](https://apify.com/somethingelseenirely/european-universities) | Every university in Europe with city, coordinates, students, networks and research IDs | $0.002 per institution | [universities.py](examples/universities.py) |
| [Sports Venues](https://apify.com/somethingelseenirely/sports-venues) | Stadiums and arenas with capacity, coordinates and home teams | $0.002 per venue | [sports.py](examples/sports.py) |
| [Sports Event Host Calendar](https://apify.com/somethingelseenirely/sports-event-host-calendar) | Where and when World Cups, Olympics and world championships are held | $0.001 per event | [sports.py](examples/sports.py) |
| [AI Visibility Tracker](https://apify.com/somethingelseenirely/ai-visibility-tracker) | Whether Claude, OpenAI and Perplexity mention your brand for the prompts your customers ask | $0.05 per check | n/a |
| [Google Sheets Export](https://apify.com/somethingelseenirely/google-sheets-export) | Any Apify dataset into your own Google Sheet, on your own quota | $0.00005 per row | n/a |

Prices are Apify's pay-per-event prices at the time of writing, and paid Apify plans get 10-30% off on
all but the AI visibility tracker. The Store pages have the current prices and every output field.

## Data sources and licences

Each tool credits its sources in its own README and, where a licence asks for it, in every row. The
sources are the governments' open-data feeds (France's Licence Ouverte, Spain's CC BY 4.0 and Italy's
IODL 2.0), TED's reuse notice, Wikidata (CC0), the Majestic Million (CC BY 3.0), the Chrome UX Report
(CC BY 4.0) and the webappanalyzer fingerprints (GPL-3.0, used on the platform and not distributed).

## Licence

The example code in this repository is MIT-licensed. The tools themselves run on Apify and are not part
of this repository.

Made by Something Else Entirely.
