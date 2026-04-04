Scrape pricing and availability data for a competitor.

Parse the company name and pricing page URL from: $ARGUMENTS

Steps:
1. Run: `cintel scrape pricing "<company_name>" "<url>"`
   - Use timeout 300000ms
2. Read the data: `cintel view "<company_name>" --section pricing_data`
3. Analyze and present:
   - Pricing model: per-user, per-seat, usage-based, flat rate, contact sales?
   - Every tier found with prices, billing periods, and what's included
   - Currencies detected
   - Free trial or freemium details
   - Discounts (annual, volume, startup programs)
   - Enterprise signals: "contact sales", "request demo", "custom pricing"
   - Hidden costs: overage charges, add-ons, implementation fees, minimum commitments
   - What features are gated behind higher tiers?
4. Compare against common pricing patterns — is this PLG, sales-led, or hybrid?
