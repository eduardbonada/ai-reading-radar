---
name: curate
description: Curate AI newsletters for Business Intelligence and Data Governance and upload to Notion
---

# Newsletter Curation Skill

**Purpose**: Automatically curate AI newsletter articles for Business Intelligence, Data Analytics, and Data Governance relevance and upload to Notion

## How to Use

```bash
/curate
```

No manual input required - fully automated from email to Notion!

## What This Skill Does

1. Fetches emails from Gmail (unread, labeled "AI", from @tldrnewsletter.com OR @daily.therundown.ai)
2. Saves to disk in `newsletters/` directory (temporary)
3. Marks emails as read automatically
4. Extracts articles from all newsletter files (title, summary, URL)
5. Analyzes relevance against BI criteria defined in CLAUDE.md
6. Assigns scores (0-10) and tags to each article
7. Filters articles with relevance score ≥6
8. Writes to Notion database "Data & AI Literature" automatically
9. Provides summary of curation results with Notion links
10. Cleans up newsletter files after successful curation

## Filtering Criteria (Dual Focus: BI + Data Governance)

Refer to CLAUDE.md for full criteria. Key focus areas:

**✅ Save Articles About - Topic 1: AI for Business Intelligence**
- AI Data Analysts: AI agents that query databases, generate insights
- Text-to-SQL: Natural language to SQL systems
- BI Automation: AI-powered dashboard generation, report automation
- Analytics Automation: Automated insight generation, data analysis
- AI Forecasting: ML models for business forecasting, demand prediction

**✅ Save Articles About - Topic 2: Data Governance for AI**
- Data Cataloging: Documenting data assets, schemas, business context
- Data Quality: Validation, testing, profiling, anomaly detection
- Data Lineage: Tracking data flow, transformations, provenance
- Data Observability: Monitoring data pipelines, detecting issues
- Data Contracts: Defining and enforcing data quality agreements
- Metadata Management: Organizing data definitions, tags, ownership
- Data Discovery: Finding and understanding data assets

**❌ Filter Out:**
- Generic AI news not related to BI/analytics or data governance
- Image generation, art, creative AI
- Pure theoretical research without practical applications
- Consumer AI products unless BI-relevant
- General LLM news unless directly applicable to analytics or data governance

## Instructions for Claude

When this skill is invoked:

### 1. Fetch Newsletters from Gmail

Run the Gmail fetcher script for each newsletter source:
```bash
# Fetch TLDR newsletters
python3 scripts/gmail_fetcher.py --from "@tldrnewsletter.com"

# Fetch Rundown AI newsletters
python3 scripts/gmail_fetcher.py --from "@daily.therundown.ai"
```

This will:
- Authenticate with Gmail API
- Fetch unread emails from specified domain with label "AI"
- Save them to `newsletters/` directory
- Mark emails as read automatically

If authentication fails or no new emails found, continue with existing newsletters in the directory.

### 2. Scan for Newsletters

Read all `.txt` files from `newsletters/` directory and process each file.

### 3. Parse Each Newsletter

**For TLDR newsletters (@tldrnewsletter.com):**
- Newsletter source: TLDR AI
- Publication date from Date field or filename
- For each article section:
  - Title
  - Summary (newsletter's own summary)
  - URL from the links section at bottom of email
  - Article type (usually "Article", but could be "Video" or "Repository")

**For Rundown AI newsletters (@daily.therundown.ai):**
- Newsletter source: The Rundown AI
- Publication date from Date field
- For each article in "LATEST DEVELOPMENTS" section:
  - Extract title from markdown link format: `[_**Title**_](URL)`
  - Extract URL from same markdown link
  - Extract summary from "The Rundown:" paragraph
  - Extract details from "The details:" bullets
  - Extract context from "Why it matters:" paragraph
  - Combine these into a comprehensive summary
  - Article type: "Article"
- **SKIP** the "Everything else in AI today" section entirely
- **SKIP** sponsored content (sections with "TOGETHER WITH" or "PRESENTED BY")
- Focus only on main feature articles with full analysis

### 4. Analyze Each Article

Apply **STRICT** filter using criteria from CLAUDE.md (dual focus: BI + Data Governance):

**Score relevance (0-10):**
- 0-3: Not relevant (generic AI, coding tools, image gen, consumer products)
- 4-5: Tangentially related (might have BI/data governance applications but not focused)
- 6-7: Relevant (clearly BI or data governance related, worth reading)
- 8-10: Highly relevant (directly addresses BI automation, AI data analysts, text-to-SQL, forecasting, analytics automation, OR data cataloging, quality, lineage, observability, contracts)

**Write 1-sentence justification** for the score.

### 5. Filter Articles

Keep only articles with score ≥6 that match EITHER:
- Topic 1: AI for Business Intelligence & Data Analytics
- Topic 2: Data Governance for AI

Discard all articles scoring <6 (be strict!)

### 6. Write to Notion

Use the Notion MCP tool `mcp__claude_ai_Notion__notion-create-pages`:
- Target database data source ID: `2f789602-1e23-801d-9b00-000b810d3659`
- For each filtered article, create a page with properties:
  - `Title`: Article title (title property)
  - `userDefined:URL`: Article URL (url property - NOTE the special prefix!)
  - `Summary`: Newsletter's summary (text property)
  - `Newsletter`: Newsletter source - "TLDR AI" or "The Rundown AI"
  - `Topic`: Primary topic - one of ["AI for Business Intelligence", "Data Governance for AI"]
  - `Relevance Score`: The 0-10 relevance score (number property)
  - `Status`: "New" (status property)
  - `Type`: "Article" (or "Video"/"Repository" if applicable)
  - `date:Publication Date:start`: Publication date in "YYYY-MM-DD" format
  - `date:Publication Date:is_datetime`: 0
- **Do NOT set** the `Interesting` field - user will rate manually after reading
- Batch write all articles in a single API call (max 100 articles)

### 7. Provide Summary

Provide a brief summary:
- Newsletters processed
- Articles scanned
- Articles saved to Notion (score ≥6)
- Articles filtered out
- Precision rate
- Link to Notion database

### 8. Cleanup

After successful curation:
- Delete all processed newsletter `.txt` files from `newsletters/` directory
- Only delete files after confirming successful Notion writes
- Use: `rm newsletters/*.txt`

## Output Format

Provide a concise summary:

```markdown
# Newsletter Curation Complete ✅

**Newsletters Processed**: X
**Articles Scanned**: Y
**Saved to Notion**: Z (score ≥6)
**Filtered Out**: W

**Precision**: Z% met BI criteria
**Notion**: [Link to database]
```

User will review full details in Notion - no need for article-by-article breakdown here.

## Tips for Accurate Filtering

- **Be strict**: Only save articles truly relevant to BI/analytics OR data governance
- **Focus on business applications**: Practical tools > theoretical research
- **Look for BI keywords**: "data analysis", "SQL", "business intelligence", "forecasting", "insights", "dashboard", "analytics", "AI analyst"
- **Look for data governance keywords**: "data catalog", "data quality", "data lineage", "data observability", "data contracts", "metadata", "data discovery", "data governance"
- **Case studies matter**: Real business outcomes > demos
- **When in doubt, filter out**: Better to miss borderline articles than pollute the reading list
