# Newsletter Curation Skill

**Purpose**: Filter AI newsletter articles for Business Intelligence & Data Analytics relevance

## How to Use

```bash
# Paste newsletter content and run:
/curate
```

Then paste the newsletter email content when prompted.

## What This Skill Does

1. **Extracts articles** from newsletter content (title, summary, URL)
2. **Analyzes relevance** against BI criteria defined in CLAUDE.md
3. **Assigns scores** (0-10) and tags to each article
4. **Filters articles** with relevance score >6
5. **Outputs** structured results ready for Notion (Phase 2: auto-write to Notion)

## Filtering Criteria (BI Focus)

Refer to CLAUDE.md for full criteria. Key focus areas:

### ✅ Save Articles About:
- **AI Data Analysts**: AI agents that query databases, generate insights
- **Text-to-SQL**: Natural language to SQL systems
- **BI Automation**: AI-powered dashboard generation, report automation
- **Analytics Automation**: Automated insight generation, data analysis
- **AI Forecasting**: ML models for business forecasting, demand prediction

### ❌ Filter Out:
- Generic AI news not related to BI/analytics
- Image generation, art, creative AI
- Pure theoretical research without practical applications
- Consumer AI products unless BI-relevant
- General LLM news unless directly applicable to analytics

## Instructions for Claude

When this skill is invoked:

1. **Ask user for newsletter content** if not already provided
   - Accept pasted email content or email file path

2. **Parse the newsletter** to extract articles:
   - For each article, identify:
     - Title
     - Summary (newsletter's own summary)
     - URL or link reference
     - Source (newsletter name)

3. **Analyze each article** against BI criteria:
   - Read the article summary carefully
   - Score relevance to BI/analytics on 0-10 scale:
     - 0-3: Not relevant (generic AI, image gen, consumer products)
     - 4-5: Tangentially related (might have BI applications)
     - 6-7: Relevant (clearly BI-related, worth reading)
     - 8-10: Highly relevant (directly addresses BI automation, AI analysts, text-to-SQL, etc.)
   - Assign tags from: `AI Data Analyst`, `Text-to-SQL`, `BI Automation`, `Forecasting`, `Analytics Tools`, `Case Studies`
   - Write 1-sentence justification for the score

4. **Filter and present results**:
   - Show only articles with score ≥6
   - Format as structured output:
     ```
     ## Filtered Articles (Score ≥6)

     ### [Article Title]
     - **Score**: 8/10
     - **Tags**: AI Data Analyst, BI Automation
     - **Summary**: [Newsletter's summary]
     - **Why relevant**: Demonstrates AI agent querying databases and generating business insights
     - **URL**: [link]
     - **Source**: TLDR AI

     ---
     ```

5. **Provide summary statistics**:
   - Total articles analyzed
   - Articles saved (score ≥6)
   - Articles filtered out
   - Most common topics in saved articles

6. **[Phase 2] Write to Notion** (not yet implemented):
   - Batch write filtered articles to Notion database
   - Include: Title, Summary, URL, Source, Date, Tags, Relevance Score

## Output Format

Provide results in this structure so they can be easily reviewed or copied to Notion:

```markdown
# Newsletter Curation Results

**Source**: [Newsletter Name]
**Date**: [Date]
**Total Articles**: X
**Saved**: Y (score ≥6)
**Filtered Out**: Z

---

## Saved Articles

### 1. [Article Title]
- **Score**: 8/10
- **Tags**: AI Data Analyst, Analytics Tools
- **Summary**: [Newsletter summary]
- **Why relevant**: [Brief justification]
- **URL**: [link]

### 2. [Article Title]
...

---

## Filtered Out (Low Relevance)

- [Article Title] - Score: 3/10 - Reason: Image generation tool
- [Article Title] - Score: 4/10 - Reason: General LLM news, not BI-specific
...

---

## Summary

Most relevant topics this week: [e.g., "AI Data Analysts, Text-to-SQL tools"]
Recommendation: [Any notable trends or must-reads]
```

## Tips for Accurate Filtering

- **Be strict**: Only save articles truly relevant to BI/analytics
- **Focus on business applications**: Practical tools > theoretical research
- **Look for keywords**: "data analysis", "SQL", "business intelligence", "forecasting", "insights", "dashboard", "analytics"
- **Case studies matter**: Real business outcomes > demos
- **When in doubt, filter out**: Better to miss borderline articles than pollute the reading list

## Future Enhancements

- [ ] Auto-fetch from Gmail MCP
- [ ] Auto-write to Notion via MCP
- [ ] Track filtering accuracy (feedback loop)
- [ ] Weekly summary generation
- [ ] Expand to broader AI topics in v2
