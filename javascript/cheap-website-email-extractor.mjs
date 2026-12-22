import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const input = {
    "websites": [
        "apify.com",
        "www.eff.org",
        "www.debian.org"
    ]
};
const run = await client.actor('datagleaner/cheap-website-email-extractor').call(input);

const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const item of items) {
    console.log(item.domain, item.status, item.emails || []);
}
