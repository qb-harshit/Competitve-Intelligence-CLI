Compare two or more competitors side by side.

Parse the company names from: $ARGUMENTS (comma-separated or space-separated)

Steps:
1. For each company, check if data exists: `cintel view "<company_name>"`
   - If any company is missing, tell the user to add it first with /add-company
   - If any company has sparse data, suggest running more scrapers

2. Read ALL data for each company:
   - `cintel view "<company>" --section homepage`
   - `cintel view "<company>" --section features`
   - `cintel view "<company>" --section pricing_data`
   - `cintel view "<company>" --section seo_data`

3. Produce the comparison:

### Feature Comparison Matrix
| Capability | Company A | Company B | ... |
|-----------|-----------|-----------|-----|
- Every feature found across all companies
- Status per company: has it / doesn't / partial / beta / deprecated
- Note where one company's docs reveal limitations the other doesn't have

### Pricing Comparison
- Side-by-side tier breakdown
- Pricing model comparison (PLG vs sales-led vs hybrid)
- Value per dollar at each tier level
- What you get at comparable price points
- Enterprise pricing signals

### Positioning Map
- How each describes themselves (exact words from H1/meta)
- What category each claims
- What role each says they replace
- Primary CTA comparison
- Target audience overlap vs divergence

### Documentation Depth Comparison
- Docs page count per company
- Help center coverage
- API documentation quality
- Who has better developer resources

### Strengths vs Weaknesses Grid
For each company (with specific evidence):
- Top 3 strengths
- Top 3 weaknesses
- What they're uniquely good at that nobody else does

### Competitive Battlecard (per competitor pair)
- When we win: segments, use cases, requirements where we're stronger
- When they win: be honest about where they beat us
- Key differentiators: the 3 things that actually matter in a deal
- Objection handling: top 3 objections with data-backed responses
- Trap questions: 3 questions for discovery calls that expose their weaknesses

4. Save to `data/companies/comparison_<company1>_vs_<company2>.md`
5. Ask: "Want me to go deeper on any section, or build individual battlecards?"
