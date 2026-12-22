import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const input = {
    "domains": [
        "stripe.com",
        "hubspot.com",
        "plausible.io"
    ]
};
const run = await client.actor('datagleaner/company-enrichment-by-domain').call(input);

const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const item of items) {
    console.log(item.domain, item.status, item.companyName, item.phones);
}
