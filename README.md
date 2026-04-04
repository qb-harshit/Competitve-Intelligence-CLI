# Competitive Intelligence CLI for Claude Code/ Cursor / Codex / OpenClaw / Hermes

I got tired of paying for bloated competitive intel tools that cost $40k/year and give you the same recycled data everyone else has. So I built this.

`cintel` is a competitive intelligence harness that plugs into your terminal agent — Claude Code, Cursor, Codex, whatever you're running. You tell your agent "do competitive intelligence on Stripe" and it does the whole thing: scrapes the homepage, finds the sitemap, extracts pricing, runs SEO analysis, and produces a full report. No API keys. No dashboards. No monthly subscriptions.

Your agent is the brain. `cintel` is the hands.

## Newsletter

I write about building tools like this for product marketing: [newsletter.qback.ai](https://newsletter.qback.ai/)

## Disclaimer

This is a starting point. Make it yours — edit the scrapers, customize the prompts, build on top of it. Always respect robots.txt and terms of service when scraping.

## Install

```bash
pip install competitive-intel-cli
cintel init
cintel skill --install
```

That last command auto-detects whether you're running Claude Code, Cursor, or Codex and installs the skill file so your agent knows how to use `cintel`.

From source:
```bash
git clone https://github.com/qb-harshit/Competitve-Intelligence-CLI.git
cd Competitve-Intelligence-CLI
pip install -e .
cintel init
cintel skill --install
```

### Scraping setup (optional, read this first)

The scraping features need [Crawl4AI](https://github.com/unclecode/crawl4ai). It's a separate install because it pulls in ~30 transitive dependencies including `litellm`. **Read the dependency audit section below before installing.**

```bash
pip install 'competitive-intel-cli[scraping]'
```

If you don't install the scraping extra, `cintel init`, `cintel skill`, `cintel list`, and `cintel view` all still work. You just can't scrape.

## How it works

```
You: "do competitive intelligence on Stripe"
        |
        v
Your terminal agent reads the skill file
        |
        v
Runs: cintel scrape homepage "Stripe" "https://stripe.com"
Runs: cintel scrape pricing "Stripe" "https://stripe.com/pricing"
Runs: cintel scrape seo "Stripe" "https://stripe.com"
        |
        v
Reads: data/companies/stripe_data.json
        |
        v
Agent analyzes everything and produces the report
```

The agent does the thinking. `cintel` does the fetching. Everything stays local on your machine.

## Usage

### Talk to your agent

After `cintel skill --install`, open your terminal agent and just say what you need:

> "Do competitive intelligence on Stripe. Their website is https://stripe.com"

> "Compare Stripe vs Adyen"

> "Check the pricing for Acme Corp at https://acme.com/pricing"

The skill file teaches your agent the full workflow — it'll run all the scrapers, read the data, and produce a structured report automatically.

### Or run commands directly

```bash
cintel scrape homepage "Stripe" "https://stripe.com"
cintel scrape sitemap "Stripe" "https://stripe.com/sitemap.xml" --keywords "features,pricing"
cintel scrape pricing "Stripe" "https://stripe.com/pricing"
cintel scrape seo "Stripe" "https://stripe.com"
cintel list
cintel view "Stripe"
cintel view "Stripe" --section homepage
```

## Commands

| Command | What it does |
|---------|-------------|
| `cintel init` | Set up workspace, copy prompt library |
| `cintel scrape homepage <company> <url>` | Scrape and clean homepage content |
| `cintel scrape sitemap <company> <url>` | Parse sitemap, categorize URLs, scrape pages (5 concurrent) |
| `cintel scrape pricing <company> <url>` | Extract pricing tiers, plans, billing, discounts |
| `cintel scrape seo <company> <url>` | Meta tags, OG tags, schema markup, B2B SEO score |
| `cintel list` | List all tracked companies |
| `cintel view <company>` | View company data summary |
| `cintel view <company> -s <section>` | View specific section (homepage, features, pricing_data, seo_data) |
| `cintel skill` | Print the skill file (pipe it wherever you want) |
| `cintel skill --install` | Auto-detect your terminal agent and install |
| `cintel skill --install claude-code` | Install for Claude Code (writes CLAUDE.md) |
| `cintel skill --install cursor` | Install for Cursor (writes .cursor/rules/) |
| `cintel skill --install codex` | Install for Codex (writes AGENTS.md) |

## What gets scraped

- **Homepage** — Strips navigation, ads, cookie banners. Keeps the real content.
- **Sitemap pages** — Auto-categorizes URLs into features, products, pricing, customers, FAQ, API, docs. Scrapes 5 pages at once.
- **Pricing** — Detects prices in 10 currencies, plan names, billing periods, discounts, free trials, "contact sales" indicators.
- **SEO** — Meta tags, Open Graph, Twitter Cards, JSON-LD schema, B2B SEO score (0-100), trust signals (SOC2, ISO, GDPR, HIPAA).

## Data

Everything stays local:

```
data/companies/
├── stripe_data.json        # All scraped content in one JSON
├── stripe/
│   └── full_report.md      # Analysis reports your agent produces
└── adyen_data.json
```

## Prompt library

`cintel init` copies 80+ B2B analysis prompt templates to `prompts/prompt_library.md`:

Feature Analysis, Pricing Analysis, Competitive Analysis, Technical Analysis, Business Analysis, Customer Analysis, FAQ Analysis, Sales & Marketing, Security & Compliance, Integration & API.

Your agent can reference these for deeper analysis angles.

## Security

### What we lock down

- **Path traversal protection** — company names are sanitized to `[a-zA-Z0-9_-]` only, with resolve() boundary checks
- **SSRF protection** — all URLs validated against private IP ranges (localhost, RFC 1918, link-local, cloud metadata endpoints like 169.254.169.254)
- **Sitemap safety** — 50MB download limit, recursive depth limit of 3, cycle detection, max 5000 URLs
- **URL validation on every fetch** — including nested sitemap URLs discovered inside sitemap index files
- **No secrets stored or transmitted** — `.env` is gitignored, no telemetry, no phone-home
- **Zero eval/exec/subprocess** in the entire codebase

### Dependency audit — read this before installing

**Supply chain attacks are real.** In March 2026, `litellm` was compromised on PyPI (versions 1.82.7-1.82.8) with credential stealers and C2 backdoors. `crawl4ai` depends on `litellm`. That's why we made crawl4ai an **optional** dependency — it does not install unless you explicitly opt in.

**Base install** (`pip install competitive-intel-cli`) pulls in exactly **9 packages**, all well-established:

```
competitive-intel-cli
├── beautifulsoup4  (Leonard Richardson, maintained since 2004)
│   ├── soupsieve
│   └── typing-extensions  (CPython core team)
├── lxml  (Stefan Behnel, maintained since 2007, BSD)
└── requests  (Python Software Foundation, 30M downloads/week)
    ├── charset-normalizer
    ├── idna
    ├── urllib3
    └── certifi
```

Zero unknown maintainers. Zero active CVEs on current versions. Two levels deep. That's it.

**Scraping install** (`pip install 'competitive-intel-cli[scraping]'`) adds `crawl4ai` which pulls in ~30 additional packages including `litellm`. Audit the dependency chain before installing. Check the [crawl4ai repo](https://github.com/unclecode/crawl4ai) and its current dependency list. Don't trust blindly — verify.

If you're in an environment where supply chain security matters (and tbh it should matter everywhere), stick with the base install and review the scraping deps separately.

## File structure

```
competitive-intel-cli/
├── competitive_intel/
│   ├── cli.py                   # The cintel CLI
│   ├── scrapers/
│   │   ├── homepage_scraper.py
│   │   ├── sitemap_analyzer.py
│   │   ├── price_stock_scraper.py
│   │   └── meta_seo_scraper.py
│   ├── utils/
│   │   └── sanitize.py          # Path/URL security
│   └── data/
│       ├── skill.md             # Agent skill file
│       └── prompt_library.md    # 80+ analysis prompts
├── pyproject.toml
└── README.md
```

## Contributing

Fork it, build on it, make it better. If you find a security issue, open an issue or DM me on [LinkedIn](https://www.linkedin.com/in/harshitjain7/) or [X](https://x.com/harshitqback).

---

Built by [Harshit Jain](https://www.qback.ai/) | [LinkedIn](https://www.linkedin.com/in/harshitjain7/) | [X](https://x.com/harshitqback) | [Newsletter](https://newsletter.qback.ai/)
