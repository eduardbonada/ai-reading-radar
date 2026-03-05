---
name: read
description: Fetch full article content and write an extended summary to the Notion page body, plus compute reading time
---

# Article Deep-Read Skill

**Purpose**: Fetch the full content of an article already in the "Data & AI Literature" Notion database, write a comprehensive extended summary to the page body, and populate the "Reading Time" field.

## How to Use

```bash
/read <identifier>
```

Where `<identifier>` is one of:
- **Article URL** (e.g. `https://medium.com/some-post`) — primary
- **Notion page URL or UUID** (e.g. `https://www.notion.so/30889602...`) — direct
- **Article title** (e.g. `"Inside OpenAI's Data Agent"`) — fuzzy search fallback

## What This Skill Does

1. Ensures the "Reading Time" property exists in the Notion database
2. Resolves the identifier to a Notion page
3. Fetches the existing Notion page to get the article URL and current state
4. Fetches the full article content from the web
5. Generates a structured extended summary
6. Writes the summary to the Notion page body
7. Updates "Reading Time" (minutes) and optionally advances "Status"

---

## Instructions for Claude

When this skill is invoked with `/read <identifier>`:

### Step 1 — Ensure "Reading Time" field exists

Use curl to update the database schema (idempotent — safe if field already exists):

```bash
curl -s -X PATCH "https://api.notion.com/v1/databases/2f7896021e2380e7ae31c2d9ba136d34" \
  -H "Authorization: Bearer $NOTION_TOKEN" \
  -H "Notion-Version: 2022-06-28" \
  -H "Content-Type: application/json" \
  -d '{ "properties": { "Reading Time": { "number": {} } } }'
```

### Step 2 — Resolve the Notion page

**API details for all Notion calls in this skill:**
- **Token**: Read from config before any API calls: `NOTION_TOKEN=$(grep -o '"NOTION_TOKEN": "[^"]*"' ~/.claude/config.json | cut -d'"' -f4)`
- Auth header: `Authorization: Bearer $NOTION_TOKEN`
- Version header: `Notion-Version: 2022-06-28`

**Case A: Notion URL or UUID**
- If the identifier matches `notion.so/...` or is a UUID, extract/use the page ID directly.

**Case B: Article URL** (starts with `http://` or `https://` and is NOT a notion.so URL)
- Query the database to find the page by URL:
```bash
curl -s -X POST "https://api.notion.com/v1/databases/2f7896021e2380e7ae31c2d9ba136d34/query" \
  -H "Authorization: Bearer $NOTION_TOKEN" \
  -H "Notion-Version: 2022-06-28" \
  -H "Content-Type: application/json" \
  -d '{ "filter": { "property": "URL", "url": { "equals": "<article_url>" } } }'
```
- Use the first result's page ID.
- If no result, inform the user: "No Notion page found for this URL."

**Case C: Title string** (anything else)
- Search Notion:
```bash
curl -s -X POST "https://api.notion.com/v1/search" \
  -H "Authorization: Bearer $NOTION_TOKEN" \
  -H "Notion-Version: 2022-06-28" \
  -H "Content-Type: application/json" \
  -d '{ "query": "<title>", "filter": { "property": "object", "value": "page" } }'
```
- If exactly one result: use it. If multiple: show top 3 and ask user. If zero: inform and stop.

### Step 3 — Fetch the Notion page

Retrieve the page and its properties:
```bash
curl -s "https://api.notion.com/v1/pages/<page_id>" \
  -H "Authorization: Bearer $NOTION_TOKEN" \
  -H "Notion-Version: 2022-06-28"
```

And get the page content (children blocks):
```bash
curl -s "https://api.notion.com/v1/blocks/<page_id>/children" \
  -H "Authorization: Bearer $NOTION_TOKEN" \
  -H "Notion-Version: 2022-06-28"
```

Extract from the page properties:
- `URL` property → the article URL to fetch content from
- `Title` property → article title
- `Summary` property → existing newsletter summary
- `Status` property → current status value
- Children blocks → check if body is empty or already has content

**If URL is missing or empty**: Inform the user and stop.
**If body already has content**: Ask user to confirm before overwriting.

### Step 4 — Fetch the article

Use `WebFetch` with:
- `url`: the article URL from the Notion page
- `prompt`: "Extract the full article content: all headings, paragraphs, key points, quotes, examples, and conclusions. Include as much detail as possible."

**Failure handling:**
- **Paywall / login redirect**: Proceed with partial content available plus the existing newsletter summary. Note the limitation clearly in the page body.
- **404 / network error**: Report to the user and stop. Do not write partial content for fetch errors.

Count the approximate word count of the fetched content for reading time calculation.

### Step 5 — Write extended summary to page body

Generate a structured extended summary using the fetched article content (and existing newsletter summary as supplement). Write it in Notion-flavored Markdown:

```markdown
## Summary

[3-5 paragraphs covering:
- The problem or context the article addresses
- The solution, approach, or main argument
- Key technical details, methods, or findings
- Results, impact, or conclusions
- Why this matters to practitioners]

## Key Points

- [Most important takeaway]
- [Key technical detail or finding]
- [Business or practical implication]
- [Any limitations, caveats, or open questions]

## Relevance to Data & AI Practice

[1 paragraph connecting this article to the reader's focus areas: BI automation, data governance, text-to-SQL, data quality, AI analytics agents, etc. Be specific about how a data practitioner could apply or be affected by this.]
```

Write the summary to the Notion page body by appending blocks. First, delete any existing children if overwriting, then add new blocks:

```bash
# Add content blocks to the page
curl -s -X PATCH "https://api.notion.com/v1/blocks/<page_id>/children" \
  -H "Authorization: Bearer $NOTION_TOKEN" \
  -H "Notion-Version: 2022-06-28" \
  -H "Content-Type: application/json" \
  -d '{ "children": [ <block objects> ] }'
```

Use Notion block objects: `heading_2` for section headers, `paragraph` for text, `bulleted_list_item` for bullets. Rich text content max 2000 chars per block — split longer text across multiple paragraph blocks.

### Step 6 — Update properties

Update page properties via PATCH:

```bash
curl -s -X PATCH "https://api.notion.com/v1/pages/<page_id>" \
  -H "Authorization: Bearer $NOTION_TOKEN" \
  -H "Notion-Version: 2022-06-28" \
  -H "Content-Type: application/json" \
  -d '{ "properties": { "Reading Time": { "number": <minutes> }, "Status": { "status": { "name": "Not started" } } } }'
```

- `"Reading Time"`: `ceil(word_count / 200)` — round up to nearest minute (~200 wpm for technical content).
- `"Status"`: Set to `"Not started"` **only if** the current status is `"New"`. Otherwise omit the Status property from the PATCH.

### Step 7 — Output to user

Print a completion summary:

```
# Article Read Complete

**Title**: [Article Title]
**Reading Time**: X minutes (~N words)
**Status**: Updated to "Not started" / Unchanged ([current value])
**Notion Page**: [Notion page URL]

Extended summary written to page body. Open the page to read the full analysis.
```

---

## Error Recovery

- If any Notion API call returns 429 (rate limit), wait 1 second and retry once.
- If the database schema PATCH fails (field may already exist with different type), skip Step 1 and continue — the field likely already exists.
- If `WebFetch` returns very little content (<200 words), note this in the summary and use the existing newsletter summary as the primary source for the extended summary.

## Tips

- **Be thorough in the summary**: The goal is to give the reader a deep understanding without needing to open the article. 3-5 paragraphs is a minimum for a substantive article.
- **Be specific in Key Points**: Avoid generic bullets. Include concrete details (tool names, percentages, specific techniques).
- **Relevance section**: Always tie back to the dual focus areas from CLAUDE.md — BI automation and data governance. This is what makes the summary valuable to this reader.
- **Reading time**: 200 words/minute is a standard estimate for technical content. Ceil to avoid underestimating.
