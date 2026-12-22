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
