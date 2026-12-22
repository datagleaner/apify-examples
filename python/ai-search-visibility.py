"""Whether Gemini answers mention your brand and competitors: Data Gleaner's AI Search Visibility.

Store: https://apify.com/datagleaner/ai-search-visibility
Price: US$0.005 per answer on the Free plan; higher Apify plans pay less. You also pay Google for your own Gemini API key.
This run asks 2 prompts once, so it costs at most US$0.01 on Apify.
Without GEMINI_API_KEY the Actor returns a labelled sample row, free of the per-answer charge.

Run: pip install apify-client && APIFY_TOKEN=... python ai-search-visibility.py
"""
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
