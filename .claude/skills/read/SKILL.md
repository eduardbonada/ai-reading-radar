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

Call `mcp__claude_ai_Notion__notion-update-data-source` to add the `Reading Time` number property. This is idempotent — safe to call even if the field already exists.

- `data_source_id`: `2f789602-1e23-801d-9b00-000b810d3659`
- `properties`: `{ "Reading Time": { "number": {} } }`

### Step 2 — Resolve the Notion page

Determine what kind of identifier was provided:

**Case A: Notion URL or UUID**
- If the identifier matches `notion.so/...` or is a UUID (e.g. `2f789602-...`), extract/use the page ID directly.

**Case B: Article URL** (starts with `http://` or `https://` and is NOT a notion.so URL)
- Call `mcp__claude_ai_Notion__notion-search` with:
  - `query`: the article URL
  - `data_source_url`: `collection://2f789602-1e23-801d-9b00-000b810d3659`
- Use the first result's page ID.
- If no result, try searching with just the domain + path portion.
- If still no result, inform the user: "No Notion page found for this URL."

**Case C: Title string** (anything else)
- Call `mcp__claude_ai_Notion__notion-search` with:
  - `query`: the title string
  - `data_source_url`: `collection://2f789602-1e23-801d-9b00-000b810d3659`
- If exactly one result: use it.
- If multiple results: show the top 3 (title + URL) and ask the user to confirm which one.
- If zero results: inform user and stop.

### Step 3 — Fetch the Notion page

Call `mcp__claude_ai_Notion__notion-fetch` with the resolved page ID.

Extract:
- `userDefined:URL` — the article URL to fetch content from
- `Title` — article title
- `Summary` — existing newsletter summary
- `Status` — current status value
- Body content — check if the page body is blank (`<blank-page>`) or already has content

**If `userDefined:URL` is missing or empty**: Inform the user that the Notion page has no URL stored and stop.

**If body already has content** (not blank): Inform the user:
> "This page already has extended content in its body. Overwrite with a fresh summary?"
> Wait for confirmation before proceeding. If user says no, stop.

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

Call `mcp__claude_ai_Notion__notion-update-page` with:
- `page_id`: the resolved page ID
- `command`: `"replace_content"`
- `new_str`: the generated Markdown above

### Step 6 — Update properties

Make **one** `mcp__claude_ai_Notion__notion-update-page` call with `command: "update_properties"`:

- `"Reading Time"`: `Math.ceil(word_count / 200)` — round up to nearest minute (use ~200 words/minute reading speed). Use the word count from the fetched article content (Step 4). If content was partially fetched, use what is available.
- `"Status"`: Set to `"Not started"` **only if** the current status (from Step 3) is `"New"`. If status is anything else (Not started, Next, In progress, Done), leave it unchanged.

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

- If any MCP call fails with a rate limit error, wait 1 second and retry once.
- If `notion-update-data-source` fails (field may already exist with different type), skip Step 1 and continue — the field likely already exists.
- If `WebFetch` returns very little content (<200 words), note this in the summary and use the existing newsletter summary as the primary source for the extended summary.

## Tips

- **Be thorough in the summary**: The goal is to give the reader a deep understanding without needing to open the article. 3-5 paragraphs is a minimum for a substantive article.
- **Be specific in Key Points**: Avoid generic bullets. Include concrete details (tool names, percentages, specific techniques).
- **Relevance section**: Always tie back to the dual focus areas from CLAUDE.md — BI automation and data governance. This is what makes the summary valuable to this reader.
- **Reading time**: 200 words/minute is a standard estimate for technical content. Ceil to avoid underestimating.
