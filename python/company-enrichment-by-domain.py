"""Company name, address, phones and socials from a domain: Data Gleaner's Company Enrichment by Domain.

Store: https://apify.com/datagleaner/company-enrichment-by-domain
Price: US$0.002 per enriched company until 3 January 2027, US$0.004 from 4 January 2027.
This run looks up 3 domains, so it costs at most US$0.006 (US$0.012 from 4 January 2027).

Run: pip install apify-client && APIFY_TOKEN=... python company-enrichment-by-domain.py
"""
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run_input = {
    "domains": [
        "stripe.com",
        "hubspot.com",
        "plausible.io"
    ]
}
run = client.actor("datagleaner/company-enrichment-by-domain").call(run_input=run_input)
if run is None:
    raise SystemExit("The run did not return.")

for item in client.dataset(run.default_dataset_id).iterate_items():
    print(item.get("domain"), item.get("status"), item.get("companyName"), item.get("phones"))
