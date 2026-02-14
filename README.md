# AI Reading Radar 📡

Intelligent newsletter curation for **AI × Business Intelligence & Data Analytics**. Automatically fetches AI newsletters, filters for BI-relevant articles, and maintains a curated reading list.

**Focus**: AI Data Analysts, Text-to-SQL, BI Automation, Analytics Tools, AI Forecasting

## Quick Start

```bash
# Fetch newsletters from Gmail
python3 scripts/gmail_fetcher.py

# Curate articles with Claude
claude /curate
```

## Features

- ✅ Gmail integration (OAuth2, filters by sender/label/read status)
- ✅ AI-powered filtering (scores 0-10 for BI relevance)
- ✅ Claude skills: `/fetch-newsletters`, `/curate`
- 🚧 Notion integration (Phase 2)
- 🚧 Automated scheduling & weekly summaries (Phase 3)

## Usage

```bash
# Fetch newsletters
python3 scripts/gmail_fetcher.py
python3 scripts/gmail_fetcher.py --include-read --max 25  # Options

# Curate with Claude
claude /curate

# Automate (cron)
0 9 * * * cd ~/ai-reading-radar && python3 scripts/gmail_fetcher.py
```

## Filtering Criteria

**✅ Save:** AI Data Analysts, Text-to-SQL, BI Automation, Analytics Automation, AI Forecasting
**❌ Filter:** Generic AI news, image generation, pure research, consumer products, hardware

Edit `CLAUDE.md` to customize criteria and tags.

## Configuration

**Gmail defaults:** Edit `scripts/gmail_fetcher.py` or use CLI flags
**Filtering logic:** Edit `CLAUDE.md`
**Notion (Phase 2):** See `CLAUDE.md` for schema

## Troubleshooting

```bash
# No emails found? Try:
python3 scripts/gmail_fetcher.py --include-read

# Auth fails? Re-authenticate:
rm token.json && python3 scripts/gmail_fetcher.py

# Import errors?
pip install -r requirements.txt
```

See `GMAIL_SETUP.md` for OAuth/API issues.
