Generate a comprehensive competitive intelligence report.

Parse the company name from: $ARGUMENTS

Steps:
1. Check if data exists: `cintel view "<company_name>"`
   - If no data, tell the user to run /add-company first
   - If data is sparse (only homepage), suggest running more scrapers before generating the report

2. Read ALL available data:
   - `cintel view "<company_name>" --section homepage`
   - `cintel view "<company_name>" --section features`
   - `cintel view "<company_name>" --section pricing_data`
   - `cintel view "<company_name>" --section seo_data`
   - Also read the full JSON at `data/companies/<company_name>_data.json` for anything the view command truncates

3. Produce the report with these sections:

### Company Overview
What they do, who they serve, how they position themselves. Use their exact words from the H1, meta description, and first paragraph. Note the primary CTA (Book Demo vs Try Free vs Contact Sales — this reveals their go-to-market motion).

### Product & Feature Map
All features found, organized by category. For each feature note:
- Status: GA / beta / coming soon / deprecated
- Source: found on marketing page, docs page, or both
- Flag anything that exists in docs but NOT on the marketing site (hidden or abandoned)

### Documentation & Help Center Findings
The highest-value section. What do the docs reveal that marketing doesn't?
- Rate limits, quotas, restrictions
- Implementation complexity vs "easy to use" claims
- Known issues and workarounds
- Beta/preview features marketed as if they're GA
- Deprecated features still on the marketing site

### Pricing Intelligence
Full breakdown: model, tiers, amounts, currencies, billing, trials, discounts. What's gated behind enterprise? Hidden costs?

### SEO & Digital Presence
Score, trust signals, content strategy, technical SEO, schema markup.

### Site Structure Analysis
URL category counts from sitemap: how many feature pages vs doc pages vs customer pages vs blog posts. The ratio reveals where they invest.

### Anomalies & Signals
Anything that stands out: marketing/docs contradictions, missing content, strategic signals, hiring patterns, changelog velocity.

### Strengths (cite specific evidence from the data)

### Weaknesses & Gaps (cite specific evidence)

### Sales Enablement
- 3-5 talking points for competitive deals
- Top 3 objections and how to handle them
- 3 trap questions for discovery calls
- When we win vs when they win (be honest)

4. Save to `data/companies/<company_name>/full_report.md`
5. Tell the user: "Report saved. Want me to build a battlecard, do a deeper dive on any section, or compare against another competitor?"
