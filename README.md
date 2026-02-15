# AI Reading Radar 📡

Intelligent newsletter curation with **dual focus**: **AI for Business Intelligence & Data Analytics** + **Data Governance for AI**. Automatically fetches AI newsletters from Gmail, filters articles by relevance, and maintains a curated reading list in Notion.

**Focus**: AI Data Analysts, Text-to-SQL, BI Automation, Analytics Tools, AI Forecasting, Data Cataloging, Data Quality, Data Lineage, Data Observability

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
- ✅ Fetch new newsletters from Gmail (TLDR AI + The Rundown AI)
- ✅ Analyze articles for BI & Data Governance relevance (0-10 score)
- ✅ Write filtered articles (score ≥6) to Notion with Newsletter source tracking
- ✅ Mark emails as read automatically
- ✅ Auto-cleanup newsletter files after curation

**Recent Results**: 54% precision rate, 15 articles curated from 28 scanned (dual-topic filtering)

---

## Features

- ✅ **Gmail Integration** - OAuth2, auto-fetches from @tldrnewsletter.com and @daily.therundown.ai with label "AI"
- ✅ **Dual-Topic Filtering** - Scores articles 0-10 for BI and Data Governance relevance using Claude
- ✅ **Notion Database** - Auto-writes curated articles with metadata (including Newsletter source tracking)
- ✅ **Auto-Cleanup** - Deletes newsletter files after successful curation
- ✅ **Claude Skills** - `/curate` skill for one-command workflow
- ✅ **Auto Mark as Read** - Automatically marks processed emails as read in Gmail

---

## Filtering Criteria

**Dual Focus**: Articles must be relevant to **either** topic area (score ≥6):

### Topic 1: AI for Business Intelligence
- AI Data Analysts & analytics automation
- Text-to-SQL & conversational BI
- AI-powered forecasting & insights generation
- Business Intelligence tools leveraging LLMs

### Topic 2: Data Governance for AI
- Data Cataloging & documentation
- Data Quality & validation
- Data Lineage & provenance
- Data Observability & monitoring
- Data Contracts & metadata management

**❌ Filter out:**
- Generic AI news not related to BI/analytics or data governance
- Image generation, video, creative AI
- Pure research without practical applications
- Hardware news (GPUs, chips)
- Consumer AI products unless BI-relevant

**Customize:** Edit filtering criteria in `CLAUDE.md`

---

## Configuration

### Newsletter Source Tracking
Every article in Notion now includes its source newsletter:
- **TLDR AI** - General AI news with BI/Data articles
- **The Rundown AI** - AI industry news and developments

This allows you to:
- Filter by newsletter in Notion
- Identify which sources provide most valuable content
- Track content quality by source over time

### Gmail Settings
The `/curate` skill automatically fetches from both newsletter sources:
- TLDR AI (@tldrnewsletter.com)
- The Rundown AI (@daily.therundown.ai)

Manual fetch via CLI (if needed):
```bash
python3 scripts/gmail_fetcher.py --from "@tldrnewsletter.com"
python3 scripts/gmail_fetcher.py --from "@daily.therundown.ai"
```

### Notion Database
Schema is defined in `CLAUDE.md`. Current fields:
- Title, URL, Summary, Newsletter (TLDR AI / The Rundown AI)
- Topic (AI for Business Intelligence / Data Governance for AI)
- Relevance Score (0-10), Category (multi-select), Status, Type
- Publication Date, Inserted Date, Interesting (⭐ rating)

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
- Skills are in `.claude/skills/curate/SKILL.md`
- Run from project root directory
- Ensure skill is loaded: restart Claude Code if needed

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
├── CLAUDE.md                  # Filtering criteria & architecture
├── README.md                  # This file
├── .claude/
│   └── skills/
│       └── curate/
│           └── SKILL.md       # Main curation workflow
├── scripts/
│   └── gmail_fetcher.py       # Gmail API integration
├── newsletters/               # Temporary storage (auto-cleaned)
├── credentials.json           # Gmail OAuth credentials (gitignored)
├── token.json                 # Gmail OAuth token (gitignored)
└── requirements.txt           # Python dependencies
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
