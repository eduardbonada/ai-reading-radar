# AI Reading Radar

Curates **TLDR AI** (daily), **TLDR Data** (daily), and **The Batch** (weekly) newsletters, filters articles relevant to **AI for Business Intelligence**, and maintains a reading list in Notion.

---

## Usage

```bash
/curate                        # process all days since last run
/curate 2026-02-27             # recheck a specific date (no state update)
/curate 2026-02-24 2026-02-28  # backfill a date range
```

The skill fetches each issue from `https://tldr.tech/ai/YYYY-MM-DD`, scores every article 0–10 for BI relevance, and saves those scoring ≥6 to Notion.

---

## Filtering Criteria

**Focus: AI for Business Intelligence**

✅ Keep:
- AI Data Analysts — agents querying databases, generating insights
- Text-to-SQL — natural language to SQL systems
- BI Automation — dashboard generation, report automation
- Analytics Automation — AI-powered data analysis, insight generation
- AI Forecasting — ML models for business forecasting, time series

❌ Filter out: generic AI model news, image generation, hardware, consumer products, coding tools, theoretical research without practical applications.

Customize criteria in `CLAUDE.md`.

---

## State

Last run state is stored in `.claude/skills/curate/state.json`. Each run appends an entry with date, articles scanned, and articles saved.

---

## Notion Database

**Database**: "Data & AI Literature" (`2f7896021e2380e7ae31c2d9ba136d34`)

Fields: Title, URL, Summary, Newsletter, Topic, Relevance Score, Status, Type, Publication Date.

---

## Project Structure

```
ai-reading-radar/
├── CLAUDE.md                   # Filtering criteria & architecture
├── README.md                   # This file
└── .claude/
    └── skills/
        └── curate/
            ├── SKILL.md        # Curation workflow skill
            └── state.json      # Last run state
```
