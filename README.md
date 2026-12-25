# Data Gleaner Apify examples: Python and JavaScript

Runnable code for [Data Gleaner](https://apify.com/datagleaner)'s Actors on the Apify Store: website contact details and emails, team pages, company domains and enrichment, website screenshots, public tenders and AI search visibility.

Each Actor is pay-per-event with no subscription; the table below gives each price. Each example uses a small input, so a run costs cents. Higher Apify plans pay less for some of them; each Actor's Store page has the current prices and any start fee. Prices read on 2026-12-25.

## Quick start

Get an API token from [Apify Console > Settings > API & Integrations](https://console.apify.com/settings/integrations), then run either version.

**Python:**

```bash
pip install -r requirements.txt
export APIFY_TOKEN=your_token
python python/website-contact-details-scraper.py
```

**JavaScript (Node.js 18+):**

```bash
npm install
export APIFY_TOKEN=your_token
node javascript/website-contact-details-scraper.mjs
```

The Python examples use apify-client 3.x, where `call()` returns a run object, so the dataset ID is `run.default_dataset_id` (the old `run["defaultDatasetId"]` raises a TypeError). The JavaScript examples use `run.defaultDatasetId`.

## Examples

| Scraper | What it returns | Price | Python | JavaScript |
|---|---|---|---|---|
| [Website Contact Details Scraper](https://apify.com/datagleaner/website-contact-details-scraper) | Emails, phones, own social accounts and contact pages of company websites | US$0.005 per website with an email (Free and Starter plans) | [python](python/website-contact-details-scraper.py) | [js](javascript/website-contact-details-scraper.mjs) |
| [Company Leadership & Team Page Scraper](https://apify.com/datagleaner/team-page-contacts) | Named people, titles and LinkedIn links from company team pages (never for German, Austrian, Swiss or Liechtenstein sites) | US$0.004 per named person | [python](python/team-page-contacts.py) | [js](javascript/team-page-contacts.mjs) |
| [Cheap Website Email Extractor](https://apify.com/datagleaner/cheap-website-email-extractor) | Emails and phones of a list of websites | US$0.0009 per website with an email (Free plan; US$0.0008 on Starter) | [python](python/cheap-website-email-extractor.py) | [js](javascript/cheap-website-email-extractor.mjs) |
| [Company Domain Finder](https://apify.com/datagleaner/company-domain-finder) | The official website of a company from its name | US$0.001 per company found | [python](python/company-domain-finder.py) | [js](javascript/company-domain-finder.mjs) |
| [Company Enrichment by Domain](https://apify.com/datagleaner/company-enrichment-by-domain) | Company name, address, phones and socials from a domain | US$0.002 per enriched company (US$0.004 from 4 January 2027) | [python](python/company-enrichment-by-domain.py) | [js](javascript/company-enrichment-by-domain.mjs) |
| [Website Screenshot and PDF](https://apify.com/datagleaner/website-screenshot-pdf) | A PNG, JPEG or PDF of a web page | US$0.003 per captured page (Free and Starter plans) | [python](python/website-screenshot-pdf.py) | [js](javascript/website-screenshot-pdf.mjs) |
| [Tender Alerts](https://apify.com/datagleaner/tender-alerts) | Public tenders from TED and UK Contracts Finder | US$0.003 per notice plus US$0.005 per run | [python](python/tender-alerts.py) | [js](javascript/tender-alerts.mjs) |
| [AI Search Visibility](https://apify.com/datagleaner/ai-search-visibility) | Whether Gemini answers mention your brand and competitors | US$0.005 per answer (Free and Starter plans); your own Gemini key, or a sample row without one | [python](python/ai-search-visibility.py) | [js](javascript/ai-search-visibility.mjs) |

Examples for Actors that are no longer offered are in [retired/](retired/).

## Use with AI agents (MCP)

Any MCP client (Claude, Cursor, VS Code and others) can call these scrapers through Apify's hosted MCP server. Add it to Claude Code with one Actor preloaded as a tool:

```bash
claude mcp add --transport http apify "https://mcp.apify.com?tools=datagleaner/website-contact-details-scraper"
```

Then ask, for example: "Find the contact emails for stripe.com and plausible.io." Without `?tools=`, the agent can still find our Actors with the server's `search-actors` tool and run them with `call-actor`.

## Guides

Step-by-step guides, with code that works without our tools too, are at [datagleaner.github.io](https://datagleaner.github.io).

## License

MIT. Use the code however you like.
