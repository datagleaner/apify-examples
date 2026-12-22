// Company name, address, phones and socials from a domain: Data Gleaner's Company Enrichment by Domain.
//
// Store: https://apify.com/datagleaner/company-enrichment-by-domain
// Price: US$0.002 per enriched company until 3 January 2027, US$0.004 from 4 January 2027.
// This run looks up 3 domains, so it costs at most US$0.006 (US$0.012 from 4 January 2027).
//
// Run: npm install apify-client && APIFY_TOKEN=... node company-enrichment-by-domain.mjs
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
