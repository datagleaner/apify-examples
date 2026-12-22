import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const input = {
    "companies": [
        "Stripe",
        "Plausible Analytics",
        "Gogoro, Taiwan"
    ]
};
const run = await client.actor('datagleaner/company-domain-finder').call(input);

const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const item of items) {
    console.log(item.input, '->', item.domain, item.confidence);
}
