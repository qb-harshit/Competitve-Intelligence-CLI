Run SEO and meta tag analysis on a competitor's page.

Parse the company name and URL from: $ARGUMENTS

Steps:
1. Run the SEO scraper: `python -m scrapers.meta_seo_scraper "<company_name>" "<url>"`
   - Use a timeout of 300000ms
2. Read the company data file: `data/companies/<company_name>_data.json`
3. Look at the `seo_data` section and provide:
   - SEO score and grade
   - Meta title and description quality
   - Open Graph and Twitter Card presence
   - B2B trust signals found (SOC2, ISO, GDPR, etc.)
   - Schema markup analysis
   - Specific recommendations for improvement
