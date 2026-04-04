# Competitive Intelligence Harness

`cintel` is installed as a pip package. You are the AI brain; cintel handles the scraping.

## Quick Reference

```bash
cintel scrape homepage "<company>" "<url>"       # Scrape homepage
cintel scrape sitemap "<company>" "<url>" -k "features,pricing"  # Scrape sitemap pages
cintel scrape pricing "<company>" "<url>"        # Extract pricing data
cintel scrape seo "<company>" "<url>"            # SEO analysis
cintel list                                       # List tracked companies
cintel view "<company>"                          # View company summary
cintel view "<company>" -s homepage              # View specific section
```

Scraping takes 30-120s per page. Use timeout 300000ms.

## When User Asks for Competitive Intel

Run the full workflow automatically:
1. `cintel scrape homepage` the main URL
2. Try `cintel scrape sitemap` on `<domain>/sitemap.xml` with relevant keywords
3. `cintel scrape pricing` on `<domain>/pricing`
4. `cintel scrape seo` on the homepage
5. Read all sections with `cintel view` and produce a comprehensive report
6. Save to `data/companies/<company>/report.md`

## Data

All data: `data/companies/<company>_data.json`
Prompt templates: `prompts/prompt_library.md` (80+ B2B analysis prompts)
