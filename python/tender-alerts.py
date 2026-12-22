"""Public tenders from TED and UK Contracts Finder: Data Gleaner's Tender Alerts.

Store: https://apify.com/datagleaner/tender-alerts
Price: US$0.003 per notice plus US$0.005 per run.
This run returns at most 5 notices, so it costs at most US$0.02.

Run: pip install apify-client && APIFY_TOKEN=... python tender-alerts.py
"""
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run_input = {
    "sources": [
        "ted",
        "contractsFinder"
    ],
    "keywords": [
        "software"
    ],
    "daysBack": 7,
    "maxItems": 5,
    "sinceLastRun": False
}
run = client.actor("datagleaner/tender-alerts").call(run_input=run_input)
if run is None:
    raise SystemExit("The run did not return.")

for item in client.dataset(run.default_dataset_id).iterate_items():
    print(item.get("publishedDate"), item.get("buyerName"), "|", item.get("title"), item.get("noticeUrl"))
