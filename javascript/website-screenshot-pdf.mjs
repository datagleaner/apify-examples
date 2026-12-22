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
