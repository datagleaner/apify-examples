import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run_input = {
    "brand": "Notion",
    "competitors": [
        "Evernote",
        "Obsidian"
    ],
    "prompts": [
        "What is the best note taking app for small teams?",
        "Which tools do startups use to manage a company wiki?"
    ],
    "runsPerPrompt": 1
}
if os.environ.get("GEMINI_API_KEY"):
    run_input["geminiApiKey"] = os.environ["GEMINI_API_KEY"]
run = client.actor("datagleaner/ai-search-visibility").call(run_input=run_input)
if run is None:
    raise SystemExit("The run did not return.")

for item in client.dataset(run.default_dataset_id).iterate_items():
    print(item.get("rowType"), item.get("prompt"), item.get("brandMentioned"), item.get("brandPosition"))
