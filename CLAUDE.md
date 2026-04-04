# Competitive Intelligence Toolkit

B2B competitive intelligence scraper powered by Crawl4AI. You (Claude) are the AI brain — Python scripts handle scraping, you handle analysis.

## Setup

```bash
pip install -r requirements.txt && crawl4ai-setup
mkdir -p data/companies
```

## Available Scraping Tools

Run these via bash. Each takes a company name + URL and saves results to `data/companies/<company>_data.json`.

| Command | Purpose |
|---------|---------|
| `python -m scrapers.homepage_scraper "<company>" "<url>"` | Scrape homepage content |
| `python -m scrapers.sitemap_analyzer "<company>" "<sitemap_url>" "<keywords>" "<category>"` | Discover and scrape pages from sitemap. Keywords: comma-separated (e.g. `features,pricing`). Category: `all`, `features`, `products`, `pricing`, `customers`, `faq`, `api` |
| `python -m scrapers.price_stock_scraper "<company>" "<url>"` | Extract pricing tiers, plans, billing info |
| `python -m scrapers.meta_seo_scraper "<company>" "<url>"` | Analyze meta tags, OG tags, SEO score |

Scraping can take 30-120 seconds per page. Use timeout of 300000ms for scraper bash commands.

## Data Files

- **Company data**: `data/companies/<company_name>_data.json` — all scraped content in one JSON
- **Analysis reports**: Save your analysis as markdown in `data/companies/<company_name>/`

## Workflow

1. User names a competitor and gives URLs
2. You run the appropriate scraper(s) via bash
3. You read the resulting JSON file directly
4. You analyze the content using your own intelligence — no external API needed
5. You save analysis results as markdown reports

## Analysis Approach

When analyzing scraped data:
- Read the JSON file and examine the `homepage.content`, `features`, `pricing_data`, and `seo_data` sections
- For comprehensive analysis, look at ALL available data sections
- Produce structured reports with clear headings, specific quotes from the content, and actionable insights
- Reference `prompts/prompt_library.md` for analysis prompt templates across 12 categories

## Custom Slash Commands

- `/add-company` — Add a competitor and scrape their homepage
- `/scrape-pricing` — Scrape pricing page for a company
- `/analyze-seo` — Run SEO analysis on a URL
- `/full-report` — Generate comprehensive competitive intelligence report
- `/compare` — Compare two or more competitors side by side

## Important

- Never install packages without asking the user
- Scrapers use async Python (crawl4ai) — this is handled internally
- All company names are sanitized for file safety (alphanumeric, underscore, hyphen only)
- URLs are validated against private IP ranges (SSRF protection)
