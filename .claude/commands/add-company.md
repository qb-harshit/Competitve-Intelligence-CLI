Add a new competitor and scrape their homepage.

Parse the company name and URL from: $ARGUMENTS

If only a company name is provided, ask for the URL.
If only a URL is provided, infer the company name from the domain.

Steps:
1. Create the data directory: `mkdir -p data/companies`
2. Run the homepage scraper: `python -m scrapers.homepage_scraper "<company_name>" "<url>"`
   - Use a timeout of 300000ms (scraping takes 30-120 seconds)
3. Read the resulting data file: `data/companies/<company_name>_data.json`
   - The company name in the file path is lowercased with spaces replaced by underscores
4. Summarize what was captured: key content sections, content length, page title
5. Ask the user what they'd like to do next:
   - Scrape the sitemap for more pages
   - Scrape the pricing page
   - Run SEO analysis
   - Analyze the homepage content
