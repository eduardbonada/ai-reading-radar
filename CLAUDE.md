# ai-reading-radar

An intelligent newsletter curator that monitors AI-related emails, filters articles based on personal interests, and maintains a curated reading list in Notion with summaries and overall AI landscape insights.

## Current Scope (v2)

**DUAL FOCUS**:
1. AI for Business Intelligence & Data Analytics
2. Data Governance for AI

Starting with two high-value filters to detect articles related to:

**Topic 1: AI for Business Intelligence & Data Analytics**
- AI data analysts and analytics automation
- Text-to-SQL and conversational BI
- AI-powered forecasting and insights generation
- Business Intelligence tools leveraging LLMs

**Topic 2: Data Governance for AI**
- Data cataloging, documentation, and discovery
- Data quality, validation, and observability
- Data lineage, provenance, and contracts
- Metadata management and governance frameworks

This dual-topic approach captures both the AI analytics tools and the data infrastructure needed to support them.

## AI Interests & Filtering Criteria

**DUAL FOCUS**: AI for Business Intelligence & Data Analytics + Data Governance for AI

Articles should be selected based on relevance to:

### Primary Interests - Topic 1: AI for Business Intelligence
- **AI Data Analysts**: AI agents that query databases, generate insights, create reports
- **Business Intelligence Automation**: Using LLMs to automate BI workflows, dashboard generation
- **Natural Language to SQL**: Text-to-SQL systems, conversational database interfaces
- **Analytics Automation**: AI-powered data analysis, automated insight generation
- **AI for Forecasting**: ML/AI models for business forecasting, demand prediction, time series

### Primary Interests - Topic 2: Data Governance for AI
- **Data Cataloging**: Tools for documenting data assets, schemas, business context
- **Data Quality**: Validation, testing, profiling, anomaly detection for data
- **Data Lineage**: Tracking data flow, transformations, provenance
- **Data Observability**: Monitoring data pipelines, detecting data issues
- **Data Contracts**: Defining and enforcing data quality agreements
- **Metadata Management**: Organizing and governing data definitions, tags, ownership
- **Data Discovery**: Tools for finding and understanding data assets

### Must Include
- Practical implementation examples (code, APIs, products)
- Business use cases with measurable outcomes
- Tools/frameworks for data analytics, AI, or data governance
- Case studies of AI replacing/augmenting analyst workflows
- Real-world data governance implementations

### Filter Out
- Generic AI news not related to BI/analytics or data governance
- Pure theoretical research without practical applications
- Hardware-focused articles (chips, GPUs)
- Content focused on image generation, art, or creative applications
- Consumer AI products (chatbots, personal assistants) unless BI-relevant
- General LLM news unless directly applicable to analytics or data governance workflows

## Technical Architecture

**Approach**: Claude Code Skills + MCP Servers + Subagents

Instead of building a traditional Python application, leverage Claude Code's ecosystem for a more flexible, agentic solution.

### Components

1. **Email Integration** (MCP Server)
   - Use existing Gmail MCP server or build custom email MCP
   - Fetch unread newsletters
   - Extract email body (HTML/text with article summaries)
   - Mark emails as read/archived after processing

2. **Newsletter Parsing** (Claude Analysis)
   - Parse email content to extract:
     - Article titles
     - Newsletter-provided summaries (already written!)
     - Article URLs
   - No need to fetch full article content - newsletters do the heavy lifting

3. **Article Filtering** (Subagents or Direct Analysis)
   - Analyze newsletter summaries against BI criteria (from CLAUDE.md)
   - Assign relevance scores (0-10) based on BI focus
   - Tag articles (AI Data Analyst, Text-to-SQL, BI Automation, etc.)
   - Filter out non-BI articles (score <6)

4. **Notion Integration** (MCP Server)
   - Existing Notion MCP server for database writes
   - Batch insert filtered articles with:
     - Title (from newsletter)
     - Summary (from newsletter)
     - URL (for future reading)
     - Source, tags, relevance score

5. **Orchestration** (Custom Skills)
   - `/curate` skill that:
     - Fetches unread newsletters via email MCP
     - Parses email body to extract article data
     - Filters articles by BI relevance
     - Writes to Notion via MCP
   - `/weekly-summary` skill for AI BI landscape digest

### Technology Stack

- **Platform**: Claude Code (CLI)
- **MCP Servers**:
  - Gmail/Email MCP (custom or community) - for reading newsletter emails
  - Notion MCP (existing in registry) - for writing curated articles
- **Skills**: Custom skills for curation workflows
- **Subagents**: Optional - for parallel filtering if processing many articles
- **Storage**: Notion as primary database
- **Scheduling**: cron + Claude Code CLI, or GitHub Actions

**Simplified**: No web scraping needed - newsletters already provide summaries!

### Configuration

- `~/.claude/config.json`: MCP server configurations
- `.claude/skills/`: Custom skills directory
  - `curate-newsletters.md`: Newsletter curation skill
  - `weekly-summary.md`: Weekly digest skill
- `CLAUDE.md`: This file (filtering criteria, interest definitions)

## Project Structure
```
ai-reading-radar/
├── CLAUDE.md                      # This file - filtering criteria & context
├── README.md                      # Project documentation
├── .claude/
│   └── skills/                    # Custom Claude Code skills
│       ├── curate-newsletters.md  # Main curation workflow skill
│       └── weekly-summary.md      # Weekly AI BI digest skill
├── mcp-servers/                   # Custom MCP servers (if needed)
│   └── email-newsletter/          # Custom email MCP (optional)
│       ├── package.json
│       ├── src/
│       │   └── index.ts
│       └── README.md
└── examples/
    ├── sample-newsletters.md      # Example newsletter sources
    └── sample-analysis.md         # Example article analysis output
```

**Note**: Most functionality lives in skills and MCP servers, not traditional Python scripts.

## Implementation Phases

### Phase 1: Manual Curation (Validate Approach) ⭐ START HERE
1. **Setup Notion MCP**: Configure Notion integration, create reading list database
2. **Manual workflow**:
   - Copy/paste newsletter email content into Claude
   - Ask: "Filter these articles for BI relevance per CLAUDE.md criteria"
   - Manually copy results to Notion (for now)
3. **Refine criteria**: Test with 5-10 real newsletters, adjust BI filtering in CLAUDE.md
4. **Goal**: Validate 80%+ precision (articles you actually want to read)

### Phase 2: Semi-Automated Skill (Quick Win)
1. **Create `/curate` skill**: Takes pasted email content, outputs filtered articles
2. **Batch Notion writes**: Automatically write to Notion via MCP
3. **Structured output**: Title, Summary (from newsletter), URL, Relevance, Tags
4. **Goal**: 30min manual curation → 2min with `/curate` skill

### Phase 3: Full Email Integration
1. **Setup Email MCP**: Build simple Gmail reader or use existing MCP
2. **Auto-fetch newsletters**: Skill pulls unread emails with label "AI Newsletter"
3. **Scheduled runs**: Daily cron job running `claude /curate`
4. **Goal**: Zero manual work - wake up to curated Notion list

### Phase 4: Intelligence & Expansion
1. **Weekly summary**: `/weekly-summary` generates "State of AI for BI" digest
2. **Trend detection**: "Most mentioned: Text-to-SQL tools (5 articles this week)"
3. **Expand scope**: Add agents, RAG, LLM topics once BI filter is validated
4. **Multi-source**: Add RSS feeds, Twitter lists via new MCP servers

## Notion Database Schema

**Database Name**: "Data & AI Literature"
**Database ID**: `2f7896021e2380e7ae31c2d9ba136d34`
**Notion API Key**: Configured in `~/Library/Application Support/Claude/claude_desktop_config.json`

**Fields**:
- **Title** (title): Article headline
- **URL** (url): Article link
- **Summary** (rich text): 2-3 sentence summary from newsletter
- **Topic** (select): Primary focus area
  - AI for Business Intelligence
  - Data Governance for AI
- **Relevance Score** (number): 0-10 rating for relevance
- **Category** (multi-select): Tags for categorization
  - AI Tools
  - Agentic AI
  - Data Engineering
  - Data Quality
  - AI Management
  - Hiro (custom tag)
- **Status** (status): New, Not started, Next, In progress, Done
- **Type** (select): Article, Video, Repository
- **Interesting** (select): ⭐️⭐️⭐️, ⭐️⭐️, ⭐️ (relevance indicator)
- **Publication Date** (date): When article was published
- **Inserted Date** (created_time): Auto-populated when added

**AI State Summaries Page**
- Weekly "State of AI for Business Intelligence" summaries
- Link to curated articles from that week
- Trend analysis in AI BI tools/techniques

## Key Features to Implement

1. **Smart Deduplication**: Detect when multiple newsletters cover the same story
2. **Relevance Scoring**: 0-10 scale, only save articles > 6
3. **Batch Processing**: Handle multiple newsletters efficiently
4. **Error Recovery**: Graceful handling of parsing failures, API limits
5. **Feedback Loop**: Track which articles were actually read to improve filtering

## Configuration

### MCP Server Setup (`~/.claude/config.json`)

```json
{
  "mcpServers": {
    "notion": {
      "command": "npx",
      "args": ["-y", "@notionhq/client-mcp"],
      "env": {
        "NOTION_API_KEY": "secret_...",
        "NOTION_DATABASE_ID": "..."
      }
    },
    "gmail": {
      "command": "node",
      "args": ["./mcp-servers/email-newsletter/build/index.js"],
      "env": {
        "GMAIL_ADDRESS": "...",
        "GMAIL_APP_PASSWORD": "..."
      }
    }
  }
}
```

**Note**: Only 2 MCP servers needed - Gmail for reading emails, Notion for writing results

### API Keys Required
- **Anthropic API**: Already configured in Claude Code
- **Notion API**: Create integration at notion.so/my-integrations
- **Gmail App Password**: Generate at myaccount.google.com/apppasswords

## Why Claude Code vs Traditional Python?

**Advantages of this approach:**
1. **Super simple architecture**: Just 2 MCP servers (Gmail + Notion) - no web scraping needed!
2. **Faster to build**: No boilerplate API clients, no HTML parsing, no article extraction
3. **Flexible prompting**: Filtering logic in natural language, not rigid code
4. **Easy iteration**: Update CLAUDE.md criteria, re-run - no code changes
5. **Interactive + automated**: Use skills both manually and in cron jobs
6. **Agentic mindset**: Aligns with your interest in building AI agents
7. **Newsletters do the work**: They already summarized articles - just parse and filter!

**How it works:**
1. Newsletter arrives: "New AI tool for data analysis: DataGPT..."
2. Claude reads email, extracts: title, summary, URL
3. Claude analyzes: "BI relevance: 8/10 - AI data analyst tool"
4. If score >6 → Write to Notion with tags

**Example workflow:**
```bash
# Interactive: Paste newsletter content
claude "Filter these newsletter articles for BI relevance: [paste email]"

# Semi-automated: Run skill
claude /curate

# Fully automated: Cron job
0 9 * * * cd ~/ai-reading-radar && claude /curate
```

## Development Notes

- **Start simple**: Manual workflow first (Phase 1), then automate
- **Subagents for parallelism**: Analyze multiple articles concurrently using subagent_type="general-purpose"
- **Prompt engineering**: Filtering criteria lives in CLAUDE.md, referenced by skills/subagents
- **MCP advantages**: No API client code to maintain, composable, interactive + automated
- **Cost efficiency**: Use Haiku for simple tasks (URL extraction), Sonnet for analysis
- **Rate limits**: Notion API (3 req/sec), be mindful when batch writing
- **Iterative refinement**: Track false positives/negatives to improve filtering prompts

## Success Metrics

- **Precision**: % of saved articles that are actually valuable (target: >80%)
- **Coverage**: % of relevant AI news captured (target: >70%)
- **Time Saved**: Manual curation time reduced from ~2 hrs/week to <15 min/week
- **Read Rate**: % of saved articles actually read within 2 weeks (target: >60%)