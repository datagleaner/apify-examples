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
