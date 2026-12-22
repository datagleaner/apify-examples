// The official website of a company from its name: Data Gleaner's Company Domain Finder.
//
// Store: https://apify.com/datagleaner/company-domain-finder
// Price: US$0.001 per company found; a company with no domain found is free.
// This run looks up 3 names, so it costs at most US$0.003.
//
// Run: npm install apify-client && APIFY_TOKEN=... node company-domain-finder.mjs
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
