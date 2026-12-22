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
