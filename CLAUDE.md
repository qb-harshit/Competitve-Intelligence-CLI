# Competitive Intelligence Harness

`cintel` is installed as a pip package. You are the brain. cintel handles the scraping. Everything stays local.

## Commands

```bash
cintel scrape homepage "<company>" "<url>"
cintel scrape sitemap "<company>" "<url>" -k "features,pricing,docs,api,customers,faq,help,changelog"
cintel scrape pricing "<company>" "<url>"
cintel scrape seo "<company>" "<url>"
cintel list
cintel view "<company>"
cintel view "<company>" -s homepage|features|pricing_data|seo_data
```

Scraping takes 30-120s per page. Use timeout 300000ms.

## When user asks for competitive intel

Go deep. Don't just scrape the homepage and summarize — run the full workflow:

1. `cintel scrape homepage` the main URL
2. `cintel scrape sitemap` on `<domain>/sitemap.xml` with broad keywords: features, pricing, docs, documentation, api, customers, case-study, help, faq, integrations, security, changelog, release-notes
3. `cintel scrape pricing` on `<domain>/pricing`
4. `cintel scrape seo` on the homepage
5. Read ALL sections with `cintel view`
6. Cross-reference: compare what marketing pages claim vs what docs/help center pages reveal (this is where the real intel is)
7. Look for anomalies: missing pages, beta features marketed as GA, deprecated features still promoted, pricing signals, hiring patterns
8. Produce a structured report and save to `data/companies/<company>/report.md`

## Key analysis lenses

- **Marketing vs docs gap**: What does the homepage claim that the documentation contradicts?
- **Feature status mapping**: GA / beta / coming soon / deprecated / hidden in docs
- **Positioning deconstruction**: Their exact words, their CTA, their target audience
- **Anomaly detection**: What's missing, what changed, what doesn't fit
- **Sales enablement**: Talking points, objection handling, trap questions

## Data

All data: `data/companies/<company>_data.json`
Prompt templates: `prompts/prompt_library.md`
