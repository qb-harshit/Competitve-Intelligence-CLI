# Competitive Intelligence Prompt Library

Use these prompts to go deep on specific angles. Each prompt is designed to extract structured, actionable intel — not summaries.

---

## Feature Analysis

**Map all features to status**
Extract every feature mentioned across all pages. For each, determine: name, description, status (GA / beta / coming soon / deprecated), where it was found (marketing page vs docs vs changelog). Flag any feature that appears in docs but NOT on the marketing site.

**Find feature limitations and restrictions**
Search all documentation and help center content for: rate limits, quotas, usage caps, feature restrictions, "not supported" mentions, "known issues", workarounds, and anything gated behind specific tiers.

**API and integration capabilities**
List all APIs (REST, GraphQL, webhooks), SDKs, native integrations, and marketplace/partner integrations. Note which are documented vs just mentioned. Include authentication methods, rate limits, and developer resource quality.

**Security and compliance posture**
Extract all security certifications (SOC2, ISO 27001, GDPR, HIPAA, FedRAMP), data handling practices, encryption details, SSO/SAML support, audit logging, and access control features. Note what's claimed on marketing vs what's documented technically.

**Automation and workflow capabilities**
Identify all automation features, workflow builders, triggers, scheduling, batch operations, and no-code/low-code tools. Note complexity level and any limitations.

**What shipped recently**
Find changelog, release notes, or "what's new" content. List features launched in the last 3-6 months. Identify shipping velocity and areas of investment.

---

## Pricing Analysis

**Full pricing deconstruction**
Extract every pricing tier with: name, price, billing period, what's included, what's excluded. Identify the cheapest entry point, the enterprise ceiling, and what features are gated behind higher tiers.

**Pricing model identification**
Determine the model: per-user, per-seat, usage-based, flat rate, or hybrid. Is pricing transparent or "contact sales"? What signals enterprise vs PLG motion?

**Free tier and trial analysis**
Find free trial duration, freemium limitations, credit card requirements, onboarding friction. What can you actually DO on the free tier?

**Discount and negotiation signals**
Extract any mentions of: annual discounts, volume pricing, startup programs, non-profit pricing, educational pricing, "save X%" messaging.

**Hidden costs and gotchas**
Look for: overage charges, add-on pricing, implementation fees, training costs, minimum commitments, contract length requirements buried in docs or FAQ.

---

## Positioning & Messaging Analysis

**Positioning deconstruction**
What exact words do they use in: H1 headline, meta description, first paragraph of homepage, about page? What "category" do they claim? What role do they claim to replace?

**CTA and conversion strategy**
What's the primary CTA? (Book Demo / Try Free / Start Free / Contact Sales / Get Started). What does the signup flow look like? How many steps to value?

**Target audience signals**
Who do they show as customers (logos, case studies, testimonials)? What verticals/industries? SMB vs mid-market vs enterprise? What job titles do they address?

**Messaging gaps and inconsistencies**
Where does the marketing message contradict what docs say? Where is messaging vague or generic? What competitors do they mention (or conspicuously avoid mentioning)?

**Value proposition extraction**
What specific outcomes do they promise? What metrics or benchmarks do they cite? Are claims backed by data or just assertions?

---

## Documentation & Help Center Mining

**Product limitations from docs**
Search help center and documentation for: "not supported", "limitation", "known issue", "workaround", "coming soon", "beta", "preview", "deprecated", "legacy". These reveal the real product, not the marketed product.

**Implementation complexity**
How many steps to get started? What prerequisites exist? What's the technical bar? Does "easy setup" match reality?

**Support model analysis**
What support channels exist (email, chat, phone, community)? What are SLA tiers? Is support quality gated by pricing tier?

**FAQ as objection map**
Extract all FAQ questions — these are the most common objections and concerns their customers have. Group by theme: pricing questions, technical questions, migration questions, security questions.

---

## Anomaly & Signal Detection

**Marketing vs reality gap**
Compare homepage claims against documentation. Flag every instance where marketing says one thing and docs reveal another.

**Missing content analysis**
What pages DON'T exist that should? No security page? No compliance certs? No customer stories? No API docs? No changelog? Missing content is a signal.

**Hiring signals (if career page is scraped)**
What roles are they hiring for? 10 ML engineers = AI pivot. Enterprise sales reps = upmarket move. Developer advocates = PLG push. Solutions engineers = complex product. What does the team composition tell you about strategy?

**Site structure intelligence**
How many pages per category (features vs docs vs customers vs blog)? A company with 200 doc pages and 3 customer stories tells a different story than the reverse. The ratio reveals where they invest.

**Changelog velocity**
If release notes exist: how often do they ship? What categories of updates (features vs fixes vs performance)? Is velocity increasing or decreasing?

---

## Competitive Comparison

**Side-by-side feature matrix**
For two companies: build a table of every feature found. Mark each as: has it / doesn't have it / partial / beta / deprecated. Include evidence (which page it was found on).

**Positioning clash analysis**
How do these competitors describe themselves differently for the same market? Where do they overlap in messaging? Where do they diverge? Who owns the category narrative?

**Pricing arbitrage**
Where does one competitor offer significantly more value per dollar? Where is one overcharging for table-stakes features? What's the switching cost?

**Strengths to exploit**
For each competitor: what are they genuinely bad at? What do their customers complain about (from help center/FAQ)? What features are missing or broken?

---

## Sales Enablement Output

**Battlecard generation**
Produce a one-page battlecard with: competitor overview (2 sentences), their strengths (3 bullets), their weaknesses (3 bullets), our differentiators (3 bullets), objection handling (top 3 objections with responses), trap questions for discovery calls (3 questions that make them look bad).

**Objection handling scripts**
For each likely objection ("they have feature X and you don't", "they're cheaper", "they have bigger customers"), write a specific response with evidence from the scraped data.

**Discovery call trap questions**
Questions that subtly expose a competitor's weaknesses: "How do you handle [thing they can't do]?", "What's your approach to [area where they're weak]?", "Can you tell me about [feature they just deprecated]?"

**Win/loss scenario mapping**
Based on the data: when would a buyer choose this competitor over us? (segments, use cases, requirements). When would they choose us? Be honest about both.

---

## Custom Analysis

Use any combination of the above for your specific deal or research need. The data is in `data/companies/<company>_data.json` — read it directly for the raw content.
