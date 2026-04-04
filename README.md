# Competitive Intelligence CLI

A B2B competitive intelligence harness that works with **any AI-powered terminal** — Claude Code, Cursor, Codex, or plain CLI. Built on [Crawl4AI](https://github.com/unclecode/crawl4ai).

**No API keys needed.** Your AI terminal is the brain. `cintel` handles the scraping.

## Install

```bash
pip install competitive-intel-cli
cintel init
cintel skill --install   # auto-detects Claude Code / Cursor / Codex
```

Or install from source:
```bash
git clone https://github.com/qb-harshit/Competitve-Intelligence-CLI.git
cd Competitve-Intelligence-CLI
pip install -e .
cintel init
cintel skill --install
```

## Usage

### Just Talk to Your AI Terminal

After installing the skill, open your AI terminal and say:

> "Do competitive intelligence on Stripe. Their website is https://stripe.com"

The AI will automatically:
1. Scrape the homepage
2. Find and scrape the sitemap
3. Extract pricing data
4. Run SEO analysis
5. Produce a full competitive report

### Or Use Commands Directly

```bash
cintel scrape homepage "Stripe" "https://stripe.com"
cintel scrape sitemap "Stripe" "https://stripe.com/sitemap.xml" --keywords "features,pricing"
cintel scrape pricing "Stripe" "https://stripe.com/pricing"
cintel scrape seo "Stripe" "https://stripe.com"
cintel list
cintel view "Stripe"
cintel view "Stripe" --section homepage
```

## How It Works

```
┌─────────────────────────────────────────────────┐
│  Your AI Terminal (Claude Code / Cursor / Codex) │
│                                                   │
│  "analyze Stripe as a competitor"                 │
│         │                                         │
│         ▼                                         │
│  Reads skill.md → knows about cintel commands     │
│         │                                         │
│         ▼                                         │
│  Runs: cintel scrape homepage "Stripe" "url"      │
│  Runs: cintel scrape pricing "Stripe" "url"       │
│  Runs: cintel scrape seo "Stripe" "url"           │
│         │                                         │
│         ▼                                         │
│  Reads: data/companies/stripe_data.json           │
│         │                                         │
│         ▼                                         │
│  AI analyzes the data and produces a report       │
└─────────────────────────────────────────────────┘
```

The AI terminal is the brain. `cintel` is the hands.

## Commands

| Command | Description |
|---------|-------------|
| `cintel init` | Initialize workspace and copy prompt library |
| `cintel scrape homepage <company> <url>` | Scrape homepage content |
| `cintel scrape sitemap <company> <url>` | Discover and scrape pages from sitemap |
| `cintel scrape pricing <company> <url>` | Extract pricing data |
| `cintel scrape seo <company> <url>` | Analyze SEO and meta tags |
| `cintel list` | List all tracked companies |
| `cintel view <company>` | View company data summary |
| `cintel view <company> -s <section>` | View specific section (homepage, features, pricing_data, seo_data) |
| `cintel skill` | Print the AI skill file |
| `cintel skill --install` | Auto-detect terminal and install skill |
| `cintel skill --install claude-code` | Install for Claude Code (CLAUDE.md) |
| `cintel skill --install cursor` | Install for Cursor (.cursor/rules/) |
| `cintel skill --install codex` | Install for Codex (AGENTS.md) |

## What Gets Scraped

- **Homepage** — Clean text content, navigation stripped, structure preserved
- **Sitemap Pages** — Auto-categorized into features, products, pricing, customers, FAQ, API, docs. Concurrent scraping (5 pages at once)
- **Pricing** — Prices in 10 currencies, plan names, billing periods, discounts, free trials, enterprise/contact-sales indicators
- **SEO** — Meta tags, Open Graph, Twitter Cards, schema markup, B2B SEO score (0-100), trust signals (SOC2, ISO, GDPR, HIPAA)

## Data

```
data/companies/
├── stripe_data.json              # All scraped data
├── stripe/
│   └── full_report.md            # Analysis reports
└── adyen_data.json
```

## Security

- Path traversal protection on all file operations
- SSRF protection — blocks localhost, private IPs, cloud metadata endpoints
- Recursive sitemap depth limits (max 3) with cycle detection
- URL validation on all inputs
- No secrets stored or transmitted

## Prompt Library

`cintel init` copies `prompts/prompt_library.md` with 80+ B2B analysis templates:

Feature Analysis, Pricing Analysis, Competitive Analysis, Technical Analysis, Business Analysis, Customer Analysis, FAQ Analysis, Sales & Marketing, Security & Compliance, Integration & API

## Newsletter

Subscribe as I build tools like these: [newsletter.qback.ai](https://newsletter.qback.ai/)

---

Built with [Crawl4AI](https://github.com/unclecode/crawl4ai)
