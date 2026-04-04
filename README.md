# Competitive Intelligence CLI for Claude Code / Cursor / Codex / OpenClaw / Hermes

I got tired of paying for bloated competitive intel tools that cost $40k/year and give you the same recycled data everyone else has. So I built this.

`cintel` is a competitive intelligence harness that plugs into your terminal agent — Claude Code, Cursor, Codex, whatever you're running. You tell your agent "do competitive intelligence on Stripe" and it does the whole thing. Scrapes the homepage. Finds the sitemap. Digs through docs and help center pages to find the stuff they don't put on the marketing site. Extracts pricing. Runs SEO analysis. Produces a full report with battlecard-ready output.

No API keys. No dashboards. No monthly subscriptions. Everything stays local on your machine.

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

### Scraping setup (optional — read this before installing)

The scraping features need [Crawl4AI](https://github.com/unclecode/crawl4ai). It's a separate install because it pulls in a bunch of transitive dependencies including `litellm`. **Read the dependency audit section below before installing.** Supply chain attacks are real and happening right now.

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
Runs: cintel scrape sitemap "Stripe" "https://stripe.com/sitemap.xml"
Runs: cintel scrape pricing "Stripe" "https://stripe.com/pricing"
Runs: cintel scrape seo "Stripe" "https://stripe.com"
        |
        v
Reads the scraped data, cross-references marketing vs docs
        |
        v
Produces a full competitive report with sales-ready output
```

The agent does the thinking. `cintel` does the fetching. No external APIs, no data leaks. All local.

## What actually happens when you run this

Here's the thing — most competitive intel tools just scrape the homepage and summarize it. That's surface-level stuff.

This goes deeper. The real intel comes from **cross-referencing what the marketing site says vs what the docs and help center reveal**. That's where you find:

- Features marketed as available that are actually still in beta
- "Easy to use" claims contradicted by 47-step implementation guides
- Rate limits and restrictions buried in technical docs
- Deprecated features still sitting on the marketing site
- Known issues and workarounds hiding in the help center

The tool scrapes everything — homepage, sitemap pages (features, docs, API, customers, FAQ, changelog), pricing, SEO — and your agent analyzes it through multiple lenses:

- **Marketing vs docs gap** — the single highest-value analysis you can do
- **Feature status mapping** — GA, beta, coming soon, deprecated, hidden in docs
- **Positioning deconstruction** — their exact words, their CTA, who they're selling to
- **Anomaly detection** — missing pages, hiring signals, changelog velocity, site structure ratios
- **Pricing model breakdown** — tiers, gating, hidden costs, PLG vs sales-led signals
- **Sales enablement** — talking points, objection handling, trap questions for discovery calls

## Usage

### Talk to your agent

After `cintel skill --install`, open your terminal agent and just say what you need:

> "Do competitive intelligence on Stripe. Their website is https://stripe.com"

> "Compare Stripe vs Adyen — build me a battlecard"

> "Scrape Acme's docs and help center, find their product limitations"

> "What's weak about this competitor? https://competitor.com"

The skill file teaches your agent the full workflow. It'll scrape, cross-reference, analyze, and produce structured output automatically.

### Or run commands directly

```bash
cintel scrape homepage "Stripe" "https://stripe.com"
cintel scrape sitemap "Stripe" "https://stripe.com/sitemap.xml" --keywords "features,pricing,docs,api,customers,faq,help"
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
| `cintel scrape sitemap <company> <url>` | Parse sitemap, categorize URLs, scrape pages concurrently |
| `cintel scrape pricing <company> <url>` | Extract pricing tiers, plans, billing, discounts |
| `cintel scrape seo <company> <url>` | Meta tags, OG tags, schema markup, B2B SEO score |
| `cintel list` | List all tracked companies |
| `cintel view <company>` | View company data summary |
| `cintel view <company> -s <section>` | View specific section (homepage, features, pricing_data, seo_data) |
| `cintel skill` | Print the skill file (pipe it wherever) |
| `cintel skill --install` | Auto-detect your terminal agent and install |
| `cintel skill --install claude-code` | Install for Claude Code (writes CLAUDE.md) |
| `cintel skill --install cursor` | Install for Cursor (writes .cursor/rules/) |
| `cintel skill --install codex` | Install for Codex (writes AGENTS.md) |

## What gets scraped

- **Homepage** — Strips navigation, ads, cookie banners. Keeps the real content with heading structure preserved.
- **Sitemap pages** — Auto-categorizes URLs into features, products, pricing, customers, FAQ, API, docs. Scrapes concurrently.
- **Pricing** — Detects prices in multiple currencies, plan names, billing periods, discounts, free trials, "contact sales" indicators.
- **SEO** — Meta tags, Open Graph, Twitter Cards, JSON-LD schema, B2B SEO score (0-100), trust signals like SOC2, ISO, GDPR, HIPAA.

## Prompt library

`cintel init` copies the prompt library to `prompts/prompt_library.md`. Structured analysis prompts across these categories:

- **Feature Analysis** — map features to status, find limitations, API capabilities
- **Pricing Analysis** — full deconstruction, hidden costs, discount signals
- **Positioning & Messaging** — CTA analysis, target audience, messaging gaps
- **Documentation Mining** — product limitations from docs, implementation complexity, FAQ as objection map
- **Anomaly Detection** — marketing vs reality gaps, missing content, hiring signals, changelog velocity
- **Competitive Comparison** — feature matrices, positioning clash, pricing arbitrage
- **Sales Enablement** — battlecards, objection handling, trap questions, win/loss mapping

## Data

Everything stays local:

```
data/companies/
├── stripe_data.json        # All scraped content in one JSON
├── stripe/
│   └── full_report.md      # Reports your agent produces
└── adyen_data.json
```

## Security

### What we lock down

- **Path traversal protection** — company names sanitized to alphanumeric, underscore, hyphen only, with resolve() boundary checks
- **SSRF protection** — all URLs validated against private IP ranges (localhost, RFC 1918, link-local, cloud metadata endpoints)
- **Sitemap safety** — 50MB download limit, recursive depth limit of 3, cycle detection
- **URL validation on every fetch** — including nested sitemap URLs discovered inside sitemap index files
- **No secrets stored or transmitted** — `.env` is gitignored, zero telemetry, zero phone-home
- **No eval/exec/subprocess** in the entire codebase

### Dependency audit — read this before installing

**Supply chain attacks are real.** In March 2026, `litellm` was compromised on PyPI with credential stealers and C2 backdoors. `crawl4ai` depends on `litellm`. That's why we made crawl4ai an **optional** dependency — it does not install unless you explicitly opt in.

**Base install** (`pip install competitive-intel-cli`) pulls in only well-established packages:

```
competitive-intel-cli
├── beautifulsoup4  (Leonard Richardson, maintained since 2004)
│   ├── soupsieve
│   └── typing-extensions  (CPython core team)
├── lxml  (Stefan Behnel, maintained since 2007, BSD)
└── requests  (Python Software Foundation)
    ├── charset-normalizer
    ├── idna
    ├── urllib3
    └── certifi
```

All verified maintainers. All well-known. That's your base.

**Scraping install** (`pip install 'competitive-intel-cli[scraping]'`) adds `crawl4ai` which pulls in additional packages including `litellm`. **Audit the dependency chain before installing.** Check the [crawl4ai repo](https://github.com/unclecode/crawl4ai) and its current dependency list. Don't trust blindly — verify.

If supply chain security matters to you (and tbh it should matter to everyone), stick with the base install and review the scraping deps separately before opting in.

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
│       └── prompt_library.md    # Analysis prompts
├── pyproject.toml
└── README.md
```

## Contributing

Fork it, build on it, make it better. If you find a security issue, open an issue or DM me on [LinkedIn](https://www.linkedin.com/in/harshitjain7/) or [X](https://x.com/harshitqback).

---

Built by [Harshit Jain](https://www.qback.ai/) | [LinkedIn](https://www.linkedin.com/in/harshitjain7/) | [X](https://x.com/harshitqback) | [Newsletter](https://newsletter.qback.ai/)
