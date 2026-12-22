// Emails and phones of a list of websites: Data Gleaner's Cheap Website Email Extractor.
//
// Store: https://apify.com/datagleaner/cheap-website-email-extractor
// Price: US$0.90 per 1,000 websites with an email on the Free plan (US$0.0009 each); higher Apify plans pay less.
// This run reads 3 sites, so it costs at most about US$0.003.
//
// Run: npm install apify-client && APIFY_TOKEN=... node cheap-website-email-extractor.mjs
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
