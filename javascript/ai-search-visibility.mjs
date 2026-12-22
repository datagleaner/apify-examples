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
