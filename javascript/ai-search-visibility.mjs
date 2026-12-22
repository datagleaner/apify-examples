// Whether Gemini answers mention your brand and competitors: Data Gleaner's AI Search Visibility.
//
// Store: https://apify.com/datagleaner/ai-search-visibility
// Price: US$0.005 per answer on the Free plan; higher Apify plans pay less. You also pay Google for your own Gemini API key.
// This run asks 2 prompts once, so it costs at most US$0.01 on Apify.
// Without GEMINI_API_KEY the Actor returns a labelled sample row, free of the per-answer charge.
//
// Run: npm install apify-client && APIFY_TOKEN=... node ai-search-visibility.mjs
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const input = {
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
};
if (process.env.GEMINI_API_KEY) input.geminiApiKey = process.env.GEMINI_API_KEY;
const run = await client.actor('datagleaner/ai-search-visibility').call(input);

const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const item of items) {
    console.log(item.rowType, item.prompt, item.brandMentioned, item.brandPosition);
}
