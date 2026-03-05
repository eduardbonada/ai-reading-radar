---
name: curate
description: Curate AI newsletters — general AI news summary + AI for BI + AI for SWE articles — and upload to Notion
---

# Newsletter Curation Skill

**Purpose**: Fetch all unchecked issues from TLDR AI, TLDR Data, and The Batch since the last run. For each run produce:
1. **General AI News summary** — a synthesized digest of notable AI developments
2. **General AI key articles** — saved to Notion with Topic = "General AI"
3. **AI for Business Intelligence articles** — saved to Notion with Topic = "AI for BI"
4. **AI for Software Development articles** — saved to Notion with Topic = "AI for SWE"

## Sources

| Newsletter | Frequency | Archives | Issue URL |
|---|---|---|---|
| TLDR AI | Daily (Mon–Fri) | `https://tldr.tech/ai/archives` | `https://tldr.tech/ai/YYYY-MM-DD` |
| TLDR Data | Twice a week (Mon/Thu) | `https://tldr.tech/data/archives` | `https://tldr.tech/data/YYYY-MM-DD` |
| The Batch | Weekly (Wed) | `https://www.deeplearning.ai/the-batch/` | `https://www.deeplearning.ai/the-batch/issue-N/` |

## How to Use

```bash
/curate                          # process all new issues since last run → updates state
/curate 2026-02-27               # process a single date → does NOT update state
/curate 2026-02-24 2026-02-28    # process a date range → updates state to end date
```

## State File

State is stored at: `.claude/skills/curate/state.json`

```json
{
  "tldr_ai": { "last_curated_date": "YYYY-MM-DD" },
  "tldr_data": { "last_curated_date": "YYYY-MM-DD" },
  "the_batch": { "last_issue": 342 },
  "runs": [
    { "date": "YYYY-MM-DD", "source": "TLDR AI", "scanned": 13, "saved_bi": 0, "saved_swe": 1, "saved_general": 2 }
  ]
}
```

---

## Instructions for Claude

When this skill is invoked, process all three sources in sequence: TLDR AI → TLDR Data → The Batch.

### Step 1 — Read State

Read `.claude/skills/curate/state.json` using the Read tool.

---

## Source A: TLDR AI

### A1. Discover New Issues via Archives

Fetch the archives page to get the list of actually published dates:
- `url`: `https://tldr.tech/ai/archives`
- `prompt`: "List all newsletter issues on this page with their dates in YYYY-MM-DD format."

Determine the date window:

| Invocation | start_date | end_date | Updates state? |
|---|---|---|---|
| `/curate` | `tldr_ai.last_curated_date` + 1 day | today | ✅ yes |
| `/curate 2026-02-27` | 2026-02-27 | 2026-02-27 | ❌ no |
| `/curate 2026-02-24 2026-02-28` | 2026-02-24 | 2026-02-28 | ✅ yes, to end date |

Filter the archives list to dates within the window. If empty, report "TLDR AI already up to date" and skip to TLDR Data.

### A2. For Each Date — Fetch and Parse

Use `WebFetch`:
- `url`: `https://tldr.tech/ai/{YYYY-MM-DD}`
- `prompt`: "Extract all articles from this TLDR AI newsletter. For each article return: section name, article title, reading time, summary text, and the article URL. List every article in order."

If no articles found: skip the date, continue.

Extract per article: **Title**, **Summary**, **URL**, **Section**, **Reading Time**.
Skip **⚡️ Quick Links** and **Sponsor** sections.

---

## Source B: TLDR Data

### B1. Discover New Issues via Archives

TLDR Data publishes **twice a week (Mon/Thu)** — do not guess dates. Use the archives page:
- `url`: `https://tldr.tech/data/archives`
- `prompt`: "List all newsletter issues on this page with their dates in YYYY-MM-DD format."

Apply same date window logic as TLDR AI but using `tldr_data.last_curated_date`.
If no dates in window, report "TLDR Data already up to date" and skip to The Batch.

### B2. For Each Date — Fetch and Parse

Use `WebFetch`:
- `url`: `https://tldr.tech/data/{YYYY-MM-DD}`
- `prompt`: "Extract all articles from this TLDR Data newsletter. For each article return: section name, article title, reading time, summary text, and the article URL. List every article in order."

If no articles found: skip the date, continue.

Extract per article: **Title**, **Summary**, **URL**, **Section**, **Reading Time**.
Skip **Quick Links** and **Sponsor** sections.

---

## Source C: The Batch

### C1. Find New Issues

Fetch the homepage to find new issues:
- `url`: `https://www.deeplearning.ai/the-batch/`
- `prompt`: "List all newsletter issues shown on this page with their issue number and publication date."

Find all issues with number > `the_batch.last_issue`. If none, report "The Batch already up to date" and skip.

### C2. For Each New Issue — Fetch and Parse

Use `WebFetch`:
- `url`: `https://www.deeplearning.ai/the-batch/issue-{N}/`
- `prompt`: "Extract all articles from this issue of The Batch newsletter. For each article return: title, summary (combine What's new + Why it matters sections), and external URL if available. Skip Andrew Ng's editorial letter."

Extract per article: **Title**, **Summary**, **URL**, **Issue number**, **Publication date**.

---

## Step 2 — Dual Scoring

For **every article** across all sources, assign **three independent scores**:

### Score A: BI Relevance (0-10)
Focus: AI for Business Intelligence & Data Analytics

- 0-3: Not relevant (generic AI model news, image gen, consumer products, hardware)
- 4-5: Tangentially related (data tools without clear BI application)
- 6-7: Relevant to BI/analytics practitioners
- 8-10: Directly addresses AI data analysts, text-to-SQL, BI automation, forecasting, analytics automation

**Save if Score A ≥ 6**

### Score B: General AI Importance (0-10)
Focus: Notable AI developments worth tracking

- 0-3: Routine/minor (incremental updates, press releases)
- 4-5: Interesting but not major
- 6-7: Notable (significant model release, important research, meaningful industry development)
- 8-10: Major news (breakthrough, paradigm shift, significant industry event)

**Save if Score B ≥ 7** (higher threshold — be selective, ~3-5 articles per run)

When saving a General AI article, choose the Topic:
- `"Agentic AI"` — if the article is **primarily** about AI agents, multi-agent systems, agent frameworks, autonomous AI workflows, or agentic architectures
- `"General AI"` — everything else (model releases, policy, industry news, research)

### Score C: AI Paradigm Shift in Product & Software (0-10)
Focus: How AI fundamentally redefines product creation, software teams, and the industry

- 0-3: Not relevant (routine AI tool updates, incremental dev tool features)
- 4-5: Tangentially related (AI coding tools without broader paradigm discussion)
- 6-7: Discusses meaningful shifts in how products are built or teams are structured due to AI
- 8-10: Directly addresses paradigm change — redefining product orgs, non-engineers shipping products, "death of traditional SDLC", radical team restructuring

**Important**: This track is NOT about AI helping developers code faster. It's about AI causing a fundamental shift in what product teams look like, who builds software, and how the industry operates. A new copilot feature = not relevant. A CEO explaining why they cut their eng team 80% because of AI = highly relevant.

**Save if Score C ≥ 6**

Write a 1-sentence justification for each score.

An article may qualify for **multiple tracks** — save it once per qualifying topic with the respective Topic value.

---

## Step 3 — Write to Notion (Direct API via curl)

The MCP Notion server is unreliable. Use the Notion REST API directly via `curl` and the Bash tool.

**API details:**
- Endpoint: `https://api.notion.com/v1/pages`
- Method: POST
- Headers: `Authorization: Bearer $NOTION_TOKEN`, `Notion-Version: 2022-06-28`, `Content-Type: application/json`
- Database ID: `2f7896021e2380e7ae31c2d9ba136d34`
- **Token**: Read from env var `NOTION_TOKEN`. Before making any API calls, read the token: `NOTION_TOKEN=$(grep -o '"NOTION_TOKEN": "[^"]*"' ~/.claude/config.json | cut -d'"' -f4)`

**For each article, create a page with this JSON body:**

```json
{
  "parent": { "database_id": "2f7896021e2380e7ae31c2d9ba136d34" },
  "properties": {
    "Title": { "title": [{ "text": { "content": "<article title>" } }] },
    "URL": { "url": "<article URL>" },
    "Summary": { "rich_text": [{ "text": { "content": "<summary, max 2000 chars>" } }] },
    "Topic": { "select": { "name": "<topic>" } },
    "Relevance Score": { "number": <score> },
    "Newsletter": { "select": { "name": "<source>" } },
    "Status": { "status": { "name": "New" } },
    "Type": { "select": { "name": "Article" } },
    "Publication Date": { "date": { "start": "YYYY-MM-DD" } }
  }
}
```

**Topic values by track:**
- BI articles (Score A ≥ 6): `"AI for BI"`, Relevance Score = Score A
- General AI articles (Score B ≥ 7): `"Agentic AI"` or `"General AI"`, Relevance Score = Score B
- SWE articles (Score C ≥ 6): `"AI for SWE"`, Relevance Score = Score C

**Type**: `"Article"` (or `"Repository"` if GitHub URL)
Do NOT set `Interesting` — user rates manually.

**Send one curl per article.** Add a small delay (~0.5s) between calls to respect rate limits. Use `sleep 0.3` between calls or batch them in a loop.

**Example curl:**
```bash
curl -s -X POST https://api.notion.com/v1/pages \
  -H "Authorization: Bearer $NOTION_TOKEN" \
  -H "Notion-Version: 2022-06-28" \
  -H "Content-Type: application/json" \
  -d '{ "parent": { "database_id": "2f7896021e2380e7ae31c2d9ba136d34" }, "properties": { ... } }'
```

Check response for errors — if a 429 (rate limit) is returned, wait 1 second and retry.

---

## Step 4 — Generate General AI News Summary

After processing all sources, synthesize a **General AI News digest**:

```
## 🌐 General AI — {date range covered}

{2-4 sentences summarizing the most notable AI developments across all newsletters.
Focus on: major model releases, significant industry events, important research,
policy developments. Written as a concise briefing for someone who wants to stay
informed without reading everything.}

**Key stories:**
- {Title} ({source}) — {one-line summary}
- {Title} ({source}) — {one-line summary}
[list the articles saved with Score B ≥ 7]
```

---

## Step 5 — Update State

After processing (only when running without a specific date argument):

Update `.claude/skills/curate/state.json`:
- `tldr_ai.last_curated_date` → most recent TLDR AI date processed
- `tldr_data.last_curated_date` → most recent TLDR Data date processed
- `the_batch.last_issue` → highest issue number processed
- Append to `runs` per source: `{ "date": "YYYY-MM-DD", "source": "...", "scanned": X, "saved_bi": N, "saved_swe": P, "saved_general": M }`

Use the Edit tool to write the updated JSON.

---

## Step 6 — Print Full Output

```
# Curation Run Complete — {date range}

## 🌐 General AI News
{digest paragraph}
Key stories: [list]

## 📊 AI for Business Intelligence
[per source: list of saved articles with score and one-line reason]

## 💻 AI for Software Development
[per source: list of saved articles with score and one-line reason]

## Stats
| Source | Scanned | BI Saved | SWE Saved | General Saved |
|--------|---------|----------|-----------|---------------|
| TLDR AI | X | N | P | M |
| TLDR Data | X | N | P | M |
| The Batch | X | N | P | M |
| Total | X | N | P | M |

Notion: [link to database]
```

---

## Tips

- **BI track**: Be strict — only save articles truly relevant to BI analytics workflows
- **SWE track**: Only save articles about the **paradigm shift** — not incremental tool improvements. Ask: "Does this article discuss a fundamental change in how products are built or teams are structured?" If no, filter out.
- **General AI track**: Be selective — aim for 3-5 truly notable stories per run, not everything
- **Key BI keywords**: "data analysis", "SQL", "business intelligence", "forecasting", "insights", "dashboard", "analytics", "AI analyst", "text-to-SQL"
- **Key SWE keywords**: "vibe coding", "AI-native", "1-person startup", "end of software engineering", "team restructuring", "non-engineers building", "product development paradigm", "future of software teams", "AI replacing developers"
- **Key General AI signals**: new frontier models, major product launches, significant research papers, industry-shifting events
- **When in doubt on BI, filter out. When in doubt on SWE, filter out — this track is about paradigm shift, not tool features. When in doubt on General AI, also filter out.**
