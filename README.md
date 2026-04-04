# Competitive Intelligence CLI for Claude Code / Cursor / Codex / OpenClaw / Hermes

I got tired of bloated competitive intel tools. So I built this.

`cintel` is a competitive intelligence harness for your terminal agent. Tell it "do competitive intelligence on Stripe" and it scrapes the homepage, sitemap, docs, pricing, SEO — then your agent cross-references marketing claims against documentation to find the real stuff. Battlecard-ready output. Everything local.

Your agent is the brain. `cintel` is the hands.

## Install

```bash
pip install competitive-intel-cli
cintel init
cintel skill --install    # auto-detects Claude Code / Cursor / Codex
```

Scraping needs [Crawl4AI](https://github.com/unclecode/crawl4ai) (optional, separate install — **read the security section first**):

```bash
pip install 'competitive-intel-cli[scraping]'
```

## Usage

Just talk to your agent:

> "Do competitive intelligence on Stripe. Their website is https://stripe.com"

> "Compare Stripe vs Adyen — build me a battlecard"

> "Scrape Acme's docs, find their product limitations"

Or run directly:

```bash
cintel scrape homepage "Stripe" "https://stripe.com"
cintel scrape sitemap "Stripe" "https://stripe.com/sitemap.xml" -k "features,pricing,docs,api"
cintel scrape pricing "Stripe" "https://stripe.com/pricing"
cintel scrape seo "Stripe" "https://stripe.com"
cintel list
cintel view "Stripe"
cintel view "Stripe" -s homepage
```

## What makes this different

Most tools scrape the homepage and summarize it. That's surface-level.

The real intel comes from **cross-referencing marketing pages vs docs and help center**:
- Features marketed as GA that docs show are still beta
- Rate limits and restrictions buried in technical docs
- Deprecated features still on the marketing site
- "Easy to use" claims vs actual implementation complexity

Your agent analyzes through these lenses: marketing vs docs gap, feature status mapping, positioning deconstruction, anomaly detection, pricing model breakdown, and sales enablement output (talking points, objection handling, trap questions).

The prompt library (`cintel init` copies it) has structured prompts for each of these.

## Security

**Supply chain attacks are real.** `crawl4ai` depends on `litellm`, which was compromised on PyPI in March 2026. That's why it's an **optional** dependency.

**Base install** (`pip install competitive-intel-cli`) pulls in only established packages — beautifulsoup4, lxml, requests and their deps. All verified maintainers.

**Scraping install** adds crawl4ai + transitive deps. **Audit the dependency chain before installing.** Don't trust blindly — verify.

Other security: path traversal protection, SSRF blocking (private IPs, cloud metadata), sitemap size limits, URL validation on every fetch, zero eval/exec/subprocess in the codebase.

## Contributing

Fork it, build on it. Security issues → open an issue or DM me on [LinkedIn](https://www.linkedin.com/in/harshitjain7/) or [X](https://x.com/harshitqback).

---

Built by [Harshit Jain](https://www.qback.ai/) | [Newsletter](https://newsletter.qback.ai/) | [LinkedIn](https://www.linkedin.com/in/harshitjain7/) | [X](https://x.com/harshitqback)
