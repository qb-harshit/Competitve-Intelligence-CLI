Generate a comprehensive competitive intelligence report for a company.

Parse the company name from: $ARGUMENTS

Steps:
1. Read the company data file: `data/companies/<company_name>_data.json`
   - If the file doesn't exist, tell the user to add the company first with /add-company
2. Check what data is available (homepage, features, pricing, SEO)
3. If data is sparse, suggest running more scrapers first
4. Produce a comprehensive markdown report covering:

## Report Structure:
### Company Overview
- What the company does (from homepage content)
- Target market and positioning

### Product & Features
- Key features and capabilities identified
- Technical differentiators
- API and integration capabilities

### Pricing Intelligence
- Pricing model (per user, flat rate, usage-based, contact sales)
- Tier comparison if available
- Free trial / freemium offering

### SEO & Digital Presence
- SEO score and key findings
- Trust signals and compliance certifications
- Content strategy indicators

### Strengths & Weaknesses
- Competitive advantages
- Potential gaps or weaknesses
- Areas where they're investing

### Actionable Insights
- How to position against this competitor
- Key talking points for sales
- Feature gaps to exploit

5. Save the report to `data/companies/<company_name>/full_report.md`
6. Reference prompts/prompt_library.md for additional analysis angles the user might want
