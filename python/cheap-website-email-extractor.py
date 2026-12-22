"""Emails and phones of a list of websites: Data Gleaner's Cheap Website Email Extractor.

Store: https://apify.com/datagleaner/cheap-website-email-extractor
Price: US$0.90 per 1,000 websites with an email on the Free plan (US$0.0009 each); higher Apify plans pay less.
This run reads 3 sites, so it costs at most about US$0.003.

Run: pip install apify-client && APIFY_TOKEN=... python cheap-website-email-extractor.py
"""
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run_input = {
    "websites": [
        "apify.com",
        "www.eff.org",
        "www.debian.org"
    ]
}
run = client.actor("datagleaner/cheap-website-email-extractor").call(run_input=run_input)
if run is None:
    raise SystemExit("The run did not return.")

for item in client.dataset(run.default_dataset_id).iterate_items():
    print(item.get("domain"), item.get("status"), item.get("emails") or [])
