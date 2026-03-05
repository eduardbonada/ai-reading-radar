# ai-reading-radar

An intelligent newsletter curator that monitors AI-related emails, filters articles based on personal interests, and maintains a curated reading list in Notion with summaries and overall AI landscape insights.

## Current Scope (v2)

**TRIPLE FOCUS**:
1. AI for Business Intelligence & Data Analytics
2. Data Governance for AI
3. AI for Software Development

Starting with three high-value filters to detect articles related to:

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

**Topic 3: AI Paradigm Shift in Product & Software**
- How AI fundamentally redefines product creation and product development
- Restructuring of software teams, engineering orgs, and roles in the AI era
- The shift from traditional software engineering to AI-native product building
- "Vibe coding", no-code/low-code AI builders replacing traditional development
- Non-engineers building software products with AI — democratization of development
- New product development methodologies emerging from AI capabilities
- Strategic/business impact: shrinking team sizes, changing hiring, new skill requirements
- Founder/CEO/CTO perspectives on rebuilding product orgs around AI

This triple-topic approach captures AI analytics tools, the data infrastructure needed to support them, and the paradigm shift AI is causing in how products and software are built.

## AI Interests & Filtering Criteria

**TRIPLE FOCUS**: AI for Business Intelligence & Data Analytics + Data Governance for AI + AI for Software Development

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

### Primary Interests - Topic 3: AI Paradigm Shift in Product & Software
- **Redefining Product Development**: How AI changes the way products are conceived, built, and shipped
- **Software Team Transformation**: Restructuring of engineering orgs, shrinking teams, changing roles (e.g. "1-person startup", "10x smaller teams")
- **AI-Native Product Building**: New methodologies where AI is not a tool but the foundation of how software is created
- **Democratization of Development**: Non-engineers building real products with AI, "vibe coding", low-code/no-code AI builders
- **Strategic Industry Impact**: CEO/CTO perspectives on AI changing hiring, team structures, product strategy
- **New Paradigms**: Death of traditional SDLC, shift from "writing code" to "directing AI", product managers who ship without engineers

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
- General LLM news unless directly applicable to analytics, data governance, or the paradigm shift in product/software
- Incremental developer tool improvements (better autocomplete, code review bots) — unless framed as part of a larger industry shift

## Technical Architecture

**Approach**: Claude Code Skills + MCP Servers + Subagents

Instead of building a traditional Python application, leverage Claude Code's ecosystem for a more flexible, agentic solution.

### Components

1. **Newsletter Input** (Manual / Paste)
   - User pastes newsletter content directly into Claude
   - Extract article titles, summaries, and URLs from pasted content
   - No email MCP needed - newsletters are provided as input

2. **Article Filtering** (Subagents or Direct Analysis)
   - Analyze newsletter summaries against BI criteria (from CLAUDE.md)
   - Assign relevance scores (0-10) based on BI focus
   - Tag articles (AI Data Analyst, Text-to-SQL, BI Automation, etc.)
   - Filter out non-BI articles (score <6)

3. **Notion Integration** (MCP Server)
   - Existing Notion MCP server for database writes
   - Batch insert filtered articles with:
     - Title (from newsletter)
     - Summary (from newsletter)
     - URL (for future reading)
     - Source, tags, relevance score

4. **Orchestration** (Custom Skills)
   - `/curate` skill that:
     - Takes pasted newsletter content as input
     - Parses content to extract article data
     - Filters articles by relevance
     - Writes to Notion via MCP
   - `/weekly-summary` skill for AI BI landscape digest

### Technology Stack

- **Platform**: Claude Code (CLI)
- **MCP Servers**:
  - Notion MCP (`@notionhq/notion-mcp-server`) - for writing curated articles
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

### Phase 3: Intelligence & Expansion
1. **Weekly summary**: `/weekly-summary` generates "State of AI for BI" digest
2. **Trend detection**: "Most mentioned: Text-to-SQL tools (5 articles this week)"
3. **Expand scope**: Add agents, RAG, LLM topics once BI filter is validated
4. **Multi-source**: Add RSS feeds, Twitter lists via new MCP servers

## Notion Database Schema

**Database Name**: "Data & AI Literature"
**Database ID**: `2f7896021e2380e7ae31c2d9ba136d34`
**Notion API Key**: Configured as `NOTION_TOKEN` in `~/.claude/config.json` (MCP server config)

**Fields**:
- **Title** (title): Article headline
- **URL** (url): Article link
- **Summary** (rich text): 2-3 sentence summary from newsletter
- **Topic** (select): Primary focus area
  - AI for Business Intelligence
  - Data Governance for AI
  - AI for SWE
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
      "args": ["-y", "@notionhq/notion-mcp-server"],
      "env": {
        "NOTION_TOKEN": "ntn_...",
        "NOTION_DATABASE_ID": "..."
      }
    }
  }
}
```

**Note**: Only Notion MCP server needed - newsletter content is provided as input

### API Keys Required
- **Anthropic API**: Already configured in Claude Code
- **Notion API**: Create integration at notion.so/my-integrations

## Why Claude Code vs Traditional Python?

**Advantages of this approach:**
1. **Super simple architecture**: Just Notion MCP server - no web scraping or email integration needed!
2. **Faster to build**: No boilerplate API clients, no HTML parsing, no article extraction
3. **Flexible prompting**: Filtering logic in natural language, not rigid code
4. **Easy iteration**: Update CLAUDE.md criteria, re-run - no code changes
5. **Interactive + automated**: Use skills both manually and in cron jobs
6. **Agentic mindset**: Aligns with your interest in building AI agents
7. **Newsletters do the work**: They already summarized articles - just parse and filter!

**How it works:**
1. User pastes newsletter: "New AI tool for data analysis: DataGPT..."
2. Claude parses content, extracts: title, summary, URL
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