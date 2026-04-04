# Competitive Intelligence Harness

You have access to `cintel` — a competitive intelligence toolkit installed via pip. When the user asks about competitors, competitive analysis, competitor research, market intelligence, or anything related to analyzing a company's website, features, pricing, or positioning — you should use this tool.

## Trigger Phrases (fuzzy match)

Activate when the user says anything like:
- "do competitive intelligence on [company/url]"
- "analyze [company] as a competitor"
- "scrape [company]'s website"
- "what does [company] offer"
- "compare [company] vs [company]"
- "check [company]'s pricing"
- "SEO analysis for [url]"
- "competitive analysis", "competitor research", "market intelligence"
- "battlecard for [company]"

## Available Commands

```bash
cintel scrape homepage "<company>" "<url>"
cintel scrape sitemap "<company>" "<sitemap_url>" --keywords "features,pricing" --category all
cintel scrape pricing "<company>" "<url>"
cintel scrape seo "<company>" "<url>"
cintel list
cintel view "<company>"
cintel view "<company>" --section homepage
cintel view "<company>" --section features
cintel view "<company>" --section pricing_data
cintel view "<company>" --section seo_data
```

Scraping takes 30-120 seconds per page. Use appropriate timeout settings.

## Automatic Workflow

When the user asks you to do competitive intelligence on a company, run this full workflow automatically:

### Step 1: Scrape the homepage
```bash
cintel scrape homepage "<company>" "<url>"
```

### Step 2: Check for sitemap and scrape key pages
Try `<domain>/sitemap.xml`. If it exists:
```bash
cintel scrape sitemap "<company>" "<domain>/sitemap.xml" --keywords "features,pricing,api,customers" --category all
```

### Step 3: Scrape the pricing page
Look for `/pricing` on the domain:
```bash
cintel scrape pricing "<company>" "<domain>/pricing"
```

### Step 4: Run SEO analysis
```bash
cintel scrape seo "<company>" "<url>"
```

### Step 5: Read and analyze ALL the data
```bash
cintel view "<company>" --section homepage
cintel view "<company>" --section features
cintel view "<company>" --section pricing_data
cintel view "<company>" --section seo_data
```

Read the output from each section and produce a comprehensive analysis.

### Step 6: Produce the report
Generate a structured competitive intelligence report covering:

**Company Overview** — What they do, who they serve, market positioning
**Product & Features** — Key capabilities, technical differentiators, API/integrations
**Pricing Intelligence** — Pricing model, tiers, enterprise vs self-serve, free trial
**SEO & Digital Presence** — SEO score, trust signals, compliance certs, content strategy
**Strengths & Weaknesses** — What they do well, where they fall short
**Actionable Insights** — How to position against them, key talking points, feature gaps

Save the report to `data/companies/<company>/<report_name>.md`.

## Data Location

All data is stored in `data/companies/<company>_data.json`. Read these files directly for the full scraped content.

## Prompt Library

For specialized analysis angles, read `prompts/prompt_library.md` which contains 80+ B2B-focused analysis templates across: Feature Analysis, Pricing Analysis, Competitive Analysis, Technical Analysis, Business Analysis, Customer Analysis, FAQ Analysis, Sales & Marketing, Security & Compliance, Integration & API.

## Multi-Company Comparison

When comparing competitors:
1. Scrape each company using the workflow above
2. Read all company data files
3. Produce a side-by-side comparison with:
   - Feature matrix
   - Pricing comparison
   - Positioning differences
   - Competitive battlecard
