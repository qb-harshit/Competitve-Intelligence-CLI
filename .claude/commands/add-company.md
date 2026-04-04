Add a new competitor and scrape their homepage.

Parse the company name and URL from: $ARGUMENTS

If only a company name is provided, ask for the URL.
If only a URL is provided, infer the company name from the domain.

Steps:
1. Run the scraper: `cintel scrape homepage "<company_name>" "<url>"`
   - Use a timeout of 300000ms (scraping takes 30-120 seconds)
2. Read the resulting data: `cintel view "<company_name>"`
3. Summarize what was captured: key content sections, content length
4. Ask the user what they'd like to do next:
   - Scrape the sitemap for more pages
   - Scrape the pricing page
   - Run SEO analysis
   - Analyze the homepage content
