Compare two or more competitors side by side.

Parse the company names from: $ARGUMENTS (comma-separated or space-separated)

Steps:
1. For each company, read `data/companies/<company_name>_data.json`
   - If any company file doesn't exist, tell the user to add it first
2. Produce a structured comparison covering:

### Feature Comparison Matrix
| Feature | Company A | Company B | ... |
|---------|-----------|-----------|-----|
- Extract features from each company's homepage and feature pages
- Mark presence/absence of key capabilities

### Pricing Comparison
- Side-by-side pricing tiers
- Value per dollar analysis
- Enterprise vs self-serve positioning

### SEO & Market Positioning
- Compare SEO scores
- Compare trust signals and certifications
- Compare messaging and positioning

### Strengths vs Weaknesses Grid
For each company:
- Top 3 strengths
- Top 3 weaknesses
- Unique differentiators

### Competitive Battlecard
- When to position against each competitor
- Key objection handling points
- Win themes

3. Save the comparison to `data/companies/comparison_<company1>_vs_<company2>.md`
