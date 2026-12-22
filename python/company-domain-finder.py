"""The official website of a company from its name: Data Gleaner's Company Domain Finder.

Store: https://apify.com/datagleaner/company-domain-finder
Price: US$0.001 per company found; a company with no domain found is free.
This run looks up 3 names, so it costs at most US$0.003.

Run: pip install apify-client && APIFY_TOKEN=... python company-domain-finder.py
"""
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run_input = {
    "companies": [
        "Stripe",
        "Plausible Analytics",
        "Gogoro, Taiwan"
    ]
}
run = client.actor("datagleaner/company-domain-finder").call(run_input=run_input)
if run is None:
    raise SystemExit("The run did not return.")

for item in client.dataset(run.default_dataset_id).iterate_items():
    print(item.get("input"), "->", item.get("domain"), item.get("confidence"))
