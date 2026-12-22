// Public tenders from TED and UK Contracts Finder: Data Gleaner's Tender Alerts.
//
// Store: https://apify.com/datagleaner/tender-alerts
// Price: US$0.003 per notice plus US$0.005 per run.
// This run returns at most 5 notices, so it costs at most US$0.02.
//
// Run: npm install apify-client && APIFY_TOKEN=... node tender-alerts.mjs
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const input = {
    "sources": [
        "ted",
        "contractsFinder"
    ],
    "keywords": [
        "software"
    ],
    "daysBack": 7,
    "maxItems": 5,
    "sinceLastRun": false
};
const run = await client.actor('datagleaner/tender-alerts').call(input);

const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const item of items) {
    console.log(item.publishedDate, item.buyerName, '|', item.title, item.noticeUrl);
}
