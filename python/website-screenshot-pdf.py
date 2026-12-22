"""A PNG, JPEG or PDF of a web page: Data Gleaner's Website Screenshot and PDF.

Store: https://apify.com/datagleaner/website-screenshot-pdf
Price: US$0.003 per captured page on the Free plan; higher Apify plans pay less.
This run captures 1 page, so it costs at most US$0.003.

Run: pip install apify-client && APIFY_TOKEN=... python website-screenshot-pdf.py
"""
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run_input = {
    "urls": [
        {
            "url": "https://example.com"
        }
    ],
    "format": "png"
}
run = client.actor("datagleaner/website-screenshot-pdf").call(run_input=run_input)
if run is None:
    raise SystemExit("The run did not return.")

for item in client.dataset(run.default_dataset_id).iterate_items():
    print(item.get("url"), item.get("status"), item.get("fileUrl"))
