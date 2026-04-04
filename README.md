# Competitive Intelligence CLI

A B2B competitive intelligence toolkit built on [Crawl4AI](https://github.com/unclecode/crawl4ai). Scrape competitor websites, extract pricing data, analyze SEO, and generate competitive reports.

**Works natively with Claude Code** — no API keys needed. Claude acts as the AI analysis layer while Python scripts handle the scraping.

## Newsletter

Subscribe to my newsletter as I build tools like these for product marketing: [newsletter.qback.ai](https://newsletter.qback.ai/)

## Disclaimer

This is a starting point for competitive intelligence. Customize the scrapers, prompts, and analysis for your specific use case. Always respect robots.txt and terms of service.

## Quick Start (Claude Code)

```bash
git clone https://github.com/qb-harshit/Competitve-Intelligence-CLI.git
cd Competitve-Intelligence-CLI
bash setup.sh
```

Then open the directory in Claude Code and start talking:

> "Add Stripe as a competitor. Their website is https://stripe.com"

Or use slash commands:
```
/add-company Stripe https://stripe.com
/scrape-pricing Stripe https://stripe.com/pricing
/analyze-seo Stripe https://stripe.com
/full-report Stripe
/compare Stripe Adyen
```

## Quick Start (Standalone)

```bash
pip install -r requirements.txt
pip install openai  # only needed for standalone mode
crawl4ai-setup
export OPENAI_API_KEY=sk-your-key
python main.py
```

## What It Does

### Scraping Tools
- **Homepage Scraper** — Extracts clean text content from any webpage, strips navigation/ads/clutter
- **Sitemap Analyzer** — Parses XML sitemaps, categorizes URLs by type (features, pricing, docs, customers, FAQ), scrapes selected pages concurrently (5x faster)
- **Pricing Scraper** — Detects prices in 10 currencies, finds plan names, billing periods, discounts, free trials, and "contact sales" indicators
- **SEO Analyzer** — Extracts meta tags, Open Graph, Twitter Cards, schema markup. Produces a B2B-focused SEO score (0-100) with specific recommendations

### Analysis (Claude Code Mode)
When used with Claude Code, analysis is done by Claude directly — no API calls:
- Claude reads the scraped JSON data
- Produces structured competitive intelligence reports
- Generates side-by-side competitor comparisons and battlecards
- Uses the prompt library (`prompts/prompt_library.md`) with 80+ B2B-focused analysis prompts

### Analysis (Standalone Mode)
When used standalone, analysis is powered by OpenAI:
- Configure model via `OPENAI_MODEL` env var (default: gpt-4o-mini)
- Supports any OpenAI-compatible model
- See `.env.example` for configuration options

## Available Commands

### Scraper CLI

Each scraper can be run directly from the command line:

```bash
# Scrape a homepage
python -m scrapers.homepage_scraper "Stripe" "https://stripe.com"

# Analyze a sitemap and scrape feature pages
python -m scrapers.sitemap_analyzer "Stripe" "https://stripe.com/sitemap.xml" "features,pricing" "all"

# Scrape pricing data
python -m scrapers.price_stock_scraper "Stripe" "https://stripe.com/pricing"

# Analyze SEO and meta tags
python -m scrapers.meta_seo_scraper "Stripe" "https://stripe.com"
```

### Claude Code Slash Commands

| Command | Description |
|---------|-------------|
| `/add-company <name> <url>` | Add a competitor and scrape their homepage |
| `/scrape-pricing <name> <url>` | Extract pricing data from a pricing page |
| `/analyze-seo <name> <url>` | Run SEO analysis on a URL |
| `/full-report <name>` | Generate comprehensive competitive intelligence report |
| `/compare <name1> <name2>` | Compare competitors side by side |

### Standalone Menu

```bash
python main.py
```

Interactive menu with options 1-9 for all operations.

## File Structure

```
competitive-intelligence-cli/
├── CLAUDE.md                    # Claude Code integration instructions
├── .claude/commands/            # Slash commands for Claude Code
│   ├── add-company.md
│   ├── scrape-pricing.md
│   ├── analyze-seo.md
│   ├── full-report.md
│   └── compare.md
├── scrapers/
│   ├── homepage_scraper.py      # Homepage content extraction
│   ├── sitemap_analyzer.py      # Sitemap parsing + concurrent page scraping
│   ├── price_stock_scraper.py   # Pricing and availability extraction
│   └── meta_seo_scraper.py      # SEO scoring and meta tag analysis
├── utils/
│   ├── sanitize.py              # Path/URL sanitization (security)
│   └── prompt_executor.py       # OpenAI integration (standalone mode only)
├── prompts/
│   └── prompt_library.md        # 80+ B2B analysis prompt templates
├── data/companies/              # Scraped data (gitignored)
├── main.py                      # Standalone interactive CLI
├── setup.sh                     # One-command setup
└── requirements.txt
```

## Data Storage

- **Company JSON**: `data/companies/<company>_data.json` — all scraped content
- **Reports**: `data/companies/<company>/<analysis>.md` — analysis results

## Security

- **Path traversal protection** — company names are sanitized (alphanumeric, underscore, hyphen only)
- **SSRF protection** — URLs are validated against private IP ranges (localhost, RFC 1918, cloud metadata)
- **Recursive sitemap limits** — depth limit of 3, max 5000 URLs, cycle detection
- **No secrets in repo** — `.env` is gitignored, `.env.example` provided

## Example Workflow

1. **Add competitor**: `/add-company Stripe https://stripe.com`
2. **Scrape sitemap**: Ask Claude to "scrape Stripe's sitemap at https://stripe.com/sitemap.xml for features and pricing pages"
3. **Get pricing**: `/scrape-pricing Stripe https://stripe.com/pricing`
4. **SEO check**: `/analyze-seo Stripe https://stripe.com`
5. **Full report**: `/full-report Stripe`
6. **Compare**: `/compare Stripe Adyen`
7. **Review**: Check reports in `data/companies/stripe/`

## Prompt Library

See `prompts/prompt_library.md` for 80+ copy-paste-ready B2B analysis prompts across 12 categories:
- Feature Analysis, Pricing Analysis, Competitive Analysis
- Technical Analysis, Business Analysis, Customer Analysis
- FAQ Analysis, Sales & Marketing, Security & Compliance
- Integration & API Analysis

---

Built with [Crawl4AI](https://github.com/unclecode/crawl4ai) | [Newsletter](https://newsletter.qback.ai/)
