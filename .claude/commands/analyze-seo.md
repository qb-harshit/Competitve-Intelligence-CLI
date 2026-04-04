Run SEO and meta tag analysis on a competitor's page.

Parse the company name and URL from: $ARGUMENTS

Steps:
1. Run: `cintel scrape seo "<company_name>" "<url>"`
   - Use timeout 300000ms
2. Read the data: `cintel view "<company_name>" --section seo_data`
3. Analyze and present:
   - B2B SEO score (0-100) and letter grade
   - Meta title: length, B2B keyword presence, quality assessment
   - Meta description: length, value proposition presence
   - Open Graph tags: completeness for social sharing
   - Twitter Card tags: presence and quality
   - JSON-LD schema markup: what types are declared
   - Trust signals found: SOC2, ISO, GDPR, HIPAA, certifications
   - B2B content sections in headings: features, pricing, enterprise, API, security, compliance
   - Internal vs external link structure
   - Mobile responsiveness
   - Page size and performance indicators
4. Specific recommendations ranked by impact
