# Fetch Newsletters Skill

**Purpose**: Automatically fetch AI newsletters from Gmail and prepare them for curation

## How to Use

```bash
# Fetch latest unread AI newsletters
/fetch-newsletters

# Then optionally run curation
/curate
```

## What This Skill Does

1. **Connects to Gmail** using OAuth2 authentication
2. **Searches for emails** matching:
   - Unread status
   - Label: 'AI'
   - From: @tldrnewsletter.com (or configured domain)
3. **Downloads email content** (subject, body, date)
4. **Saves to local files** in `newsletters/` directory
5. **Outputs summary** of fetched emails

## Prerequisites

Before using this skill, you need to:

1. **Enable Gmail API** in Google Cloud Console
2. **Download OAuth2 credentials** (`credentials.json`)
3. **Install Python dependencies**: `pip install -r requirements.txt`
4. **Authenticate** (first run will open browser for OAuth)

See `GMAIL_SETUP.md` for detailed setup instructions.

## Configuration

Default settings (can be customized):
- **From domain**: `@tldrnewsletter.com`
- **Label**: `AI`
- **Unread only**: `true`
- **Max emails**: `10`
- **Output directory**: `newsletters/`

## Instructions for Claude

When this skill is invoked:

1. **Check prerequisites**:
   - Verify `credentials.json` exists in project root
   - Verify `scripts/gmail_fetcher.py` exists
   - Verify Python dependencies are installed

2. **Run the Gmail fetcher script**:
   ```bash
   cd /Users/eduard/Development/ai-reading-radar
   python3 scripts/gmail_fetcher.py --max 10 --format text
   ```

3. **Handle authentication**:
   - First run: Script will open browser for OAuth consent
   - Subsequent runs: Uses cached `token.json`
   - If authentication fails, provide troubleshooting guidance

4. **Report results**:
   - Number of emails fetched
   - List of subjects and dates
   - Location of saved files
   - Any errors encountered

5. **Suggest next steps**:
   - If emails fetched successfully, suggest running `/curate` on the downloaded newsletters
   - If no emails found, explain possible reasons:
     - No unread emails matching criteria
     - Label 'AI' doesn't exist (suggest creating it)
     - No emails from @tldrnewsletter.com

## Output Format

```markdown
# Newsletter Fetch Results

**Query**: from:@tldrnewsletter.com label:AI is:unread
**Max results**: 10
**Found**: X email(s)

---

## Fetched Emails

1. **Subject**: TLDR AI - Latest in AI for Business Intelligence
   - **Date**: 2025-01-15 09:30:00
   - **Saved to**: newsletters/20250115_093000_TLDR_AI_Latest_in_AI_for_Business.txt

2. **Subject**: TLDR AI - New Text-to-SQL Tools
   - **Date**: 2025-01-14 09:30:00
   - **Saved to**: newsletters/20250114_093000_TLDR_AI_New_Text_to_SQL_Tools.txt

---

## Next Steps

Run `/curate` to analyze these newsletters and filter articles by BI relevance.
```

## Error Handling

Common errors and solutions:

1. **`credentials.json` not found**:
   - Download from Google Cloud Console
   - See GMAIL_SETUP.md for instructions

2. **Authentication failed**:
   - Delete `token.json` and re-authenticate
   - Check OAuth consent screen is configured

3. **No emails found**:
   - Verify Gmail label 'AI' exists
   - Check emails are actually from @tldrnewsletter.com
   - Try with `--include-read` flag to test

4. **Gmail API quota exceeded**:
   - Default quota: 1 billion requests/day (should be plenty)
   - If exceeded, wait or request quota increase

## Advanced Usage

### Fetch from different sender
```bash
python3 scripts/gmail_fetcher.py --from "@substack.com"
```

### Include read emails
```bash
python3 scripts/gmail_fetcher.py --include-read
```

### Fetch more emails
```bash
python3 scripts/gmail_fetcher.py --max 25
```

### Output as JSON (for programmatic use)
```bash
python3 scripts/gmail_fetcher.py --format json > emails.json
```

## Integration with Curation Workflow

**Phase 3 workflow** (automated):
1. `/fetch-newsletters` - Download latest unread AI newsletters
2. `/curate` - Parse and filter articles by BI relevance
3. Write filtered articles to Notion (future enhancement)

**Cron job example** (run daily at 9 AM):
```bash
0 9 * * * cd ~/ai-reading-radar && python3 scripts/gmail_fetcher.py && claude /curate
```

## Future Enhancements

- [ ] Support multiple email domains/newsletters
- [ ] Auto-mark emails as read after processing
- [ ] Direct integration with `/curate` skill (skip file saving)
- [ ] Add email filtering by date range
- [ ] Support custom Gmail queries
- [ ] Parallel processing for multiple newsletters
