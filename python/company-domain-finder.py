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
