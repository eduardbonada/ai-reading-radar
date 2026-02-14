# AI Reading Radar 📡

Intelligent newsletter curation for **AI × Business Intelligence & Data Analytics**. Automatically fetches AI newsletters from Gmail, filters articles by BI relevance, and maintains a curated reading list in Notion.

**Focus**: AI Data Analysts, Text-to-SQL, BI Automation, Analytics Tools, AI Forecasting

---

## Quick Start

### 1. Setup

```bash
# Install dependencies
pip install -r requirements.txt

# Setup Gmail API (first time only)
# 1. Enable Gmail API at https://console.cloud.google.com/apis/library/gmail.googleapis.com
# 2. Create OAuth credentials, download as credentials.json
# 3. Run script and authenticate via browser
python3 scripts/gmail_fetcher.py
```

### 2. Daily Usage

```bash
# Run the curation skill (fetches emails + curates + writes to Notion)
claude /curate
```

That's it! The skill will:
- ✅ Fetch new newsletters from Gmail
- ✅ Analyze articles for BI relevance (0-10 score)
- ✅ Write filtered articles (score ≥6) to Notion
- ✅ Auto-cleanup newsletter files after curation

---

## Features

- ✅ **Gmail Integration** - OAuth2, auto-fetches from @tldrnewsletter.com with label "AI"
- ✅ **AI-Powered Filtering** - Scores articles 0-10 for BI relevance using Claude
- ✅ **Notion Database** - Auto-writes curated articles with metadata
- ✅ **Auto-Cleanup** - Deletes newsletter files after successful curation
- ✅ **Claude Skills** - `/curate` skill for one-command workflow

---

## Filtering Criteria

**✅ Save articles about:**
- AI Data Analysts & analytics automation
- Text-to-SQL & conversational BI
- AI-powered forecasting & insights
- Business Intelligence tools with LLMs

**❌ Filter out:**
- Generic AI news not related to BI/analytics
- Image generation, video, creative AI
- Pure research without practical applications
- Hardware news (GPUs, chips)

**Customize:** Edit filtering criteria in `CLAUDE.md`

---

## Configuration

### Gmail Settings
Edit `scripts/gmail_fetcher.py` defaults or use CLI flags:
```bash
python3 scripts/gmail_fetcher.py --from "@substack.com" --max 25 --include-read
```

### Notion Database
Schema is defined in `CLAUDE.md`. Current fields:
- Title, URL, Summary, Source, Relevance Score
- Category (multi-select), Status, Type, Publication Date

### Filtering Logic
Edit `CLAUDE.md` to customize:
- BI relevance criteria
- Score thresholds
- Category tags

---

## Troubleshooting

### Gmail API Issues

**No emails found:**
```bash
# Try including read emails
python3 scripts/gmail_fetcher.py --include-read

# Check if label exists in Gmail (create "AI" label if missing)
```

**Authentication fails:**
```bash
# Re-authenticate
rm token.json
python3 scripts/gmail_fetcher.py
```

**"Access blocked" error:**
1. Go to https://console.cloud.google.com/apis/credentials/consent
2. Add your email under "Test users"
3. Ensure app is in "Testing" mode

### Curation Issues

**Import errors:**
```bash
pip install -r requirements.txt
```

**Skill not found:**
- Skills are in `.claude/skills/curate.md`
- Run from project root directory

---

## Automation (Optional)

Schedule daily curation with cron:
```bash
# Run every day at 9 AM
0 9 * * * cd /Users/eduard/Development/ai-reading-radar && claude /curate
```

---

## Project Structure

```
ai-reading-radar/
├── CLAUDE.md              # Filtering criteria & architecture
├── README.md              # This file
├── .claude/
│   └── skills/
│       └── curate.md      # Main curation workflow
├── scripts/
│   └── gmail_fetcher.py   # Gmail API integration
├── credentials.json       # Gmail OAuth credentials (gitignored)
├── token.json             # Gmail OAuth token (gitignored)
└── requirements.txt       # Python dependencies
```

---

## Security

- **Never commit** `credentials.json` or `token.json` (already in `.gitignore`)
- Gmail scope: `gmail.readonly` (read-only access)
- Revoke access anytime: https://myaccount.google.com/permissions

---

## Links

- Gmail API: https://developers.google.com/gmail/api
- Notion API: https://developers.notion.com
- Claude Code: https://claude.com/claude-code
