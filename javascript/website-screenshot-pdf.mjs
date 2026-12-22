// A PNG, JPEG or PDF of a web page: Data Gleaner's Website Screenshot and PDF.
//
// Store: https://apify.com/datagleaner/website-screenshot-pdf
// Price: US$0.003 per captured page on the Free plan; higher Apify plans pay less.
// This run captures 1 page, so it costs at most US$0.003.
//
// Run: npm install apify-client && APIFY_TOKEN=... node website-screenshot-pdf.mjs
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const input = {
    "urls": [
        {
            "url": "https://example.com"
        }
    ],
    "format": "png"
};
const run = await client.actor('datagleaner/website-screenshot-pdf').call(input);

const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const item of items) {
    console.log(item.url, item.status, item.fileUrl);
}
