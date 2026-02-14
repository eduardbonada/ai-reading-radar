# Gmail Fetcher Scripts

Python scripts for fetching AI newsletters from Gmail.

## Quick Start

### 1. Setup

Follow the complete setup guide in `../GMAIL_SETUP.md`

**TL;DR:**
1. Enable Gmail API in Google Cloud Console
2. Download `credentials.json`
3. Install dependencies: `pip install -r ../requirements.txt`
4. Run script and authenticate

### 2. Usage

**Fetch latest unread AI newsletters:**
```bash
python3 gmail_fetcher.py
```

**Fetch all emails (including read):**
```bash
python3 gmail_fetcher.py --include-read
```

**Fetch from different sender:**
```bash
python3 gmail_fetcher.py --from "@substack.com"
```

**Fetch more emails:**
```bash
python3 gmail_fetcher.py --max 25
```

**Output as JSON:**
```bash
python3 gmail_fetcher.py --format json > emails.json
```

### 3. Output

By default, emails are saved to `newsletters/` directory:
```
newsletters/
├── 20250115_093000_TLDR_AI_Latest_in_AI.txt
├── 20250114_093000_TLDR_AI_New_Tools.txt
└── 20250113_093000_TLDR_AI_Weekly_Roundup.txt
```

Each file contains:
- Subject, From, Date headers
- Full email body (plain text or HTML)
- Email ID (for reference)

## Script Reference

### gmail_fetcher.py

Fetches emails from Gmail using the Gmail API.

**Arguments:**
- `--from DOMAIN`: Email domain to filter (default: `@tldrnewsletter.com`)
- `--label LABEL`: Gmail label to filter (default: `AI`)
- `--include-read`: Include read emails (default: unread only)
- `--max N`: Maximum emails to fetch (default: 10)
- `--format FORMAT`: Output format: `text` or `json` (default: `text`)
- `--output-dir DIR`: Directory to save emails (default: `newsletters/`)
- `--credentials PATH`: Path to credentials.json file
- `--token PATH`: Path to token.json file

**Examples:**

```bash
# Basic usage - fetch unread AI newsletters from TLDR
python3 gmail_fetcher.py

# Fetch from multiple sources using custom query
python3 gmail_fetcher.py --from "newsletter" --label "AI"

# Get JSON output for programmatic processing
python3 gmail_fetcher.py --format json | jq '.[] | .subject'

# Fetch last 50 emails
python3 gmail_fetcher.py --max 50 --include-read

# Use custom paths for credentials
python3 gmail_fetcher.py --credentials ~/secrets/gmail_creds.json --token ~/secrets/gmail_token.json
```

## Integration with Claude Code Skills

Use the `/fetch-newsletters` skill in Claude Code:

```bash
claude
> /fetch-newsletters
```

This skill automatically runs the Gmail fetcher and prepares emails for curation.

## Troubleshooting

**No emails found:**
- Check that Gmail label 'AI' exists
- Verify emails are from the specified domain
- Try with `--include-read` to test

**Authentication error:**
- Delete `token.json` and re-authenticate
- Verify `credentials.json` is valid
- Check OAuth consent screen is configured

**Permission denied:**
- Make sure script is executable: `chmod +x gmail_fetcher.py`
- Or run with Python: `python3 gmail_fetcher.py`

See `../GMAIL_SETUP.md` for complete troubleshooting guide.

## Python API

You can also use the `GmailFetcher` class programmatically:

```python
from gmail_fetcher import GmailFetcher

# Initialize
fetcher = GmailFetcher()
fetcher.authenticate()

# Fetch emails
emails = fetcher.fetch_newsletters(
    from_domain='@tldrnewsletter.com',
    label='AI',
    unread_only=True,
    max_results=10
)

# Process emails
for email in emails:
    print(f"Subject: {email['subject']}")
    print(f"Date: {email['date']}")
    print(f"Body preview: {email['snippet']}")
    print("---")

# Save to files
fetcher.save_emails(emails, output_dir='newsletters')
```

## Security

- **Never commit** `credentials.json` or `token.json` (already in `.gitignore`)
- The script uses read-only Gmail scope (`gmail.readonly`)
- Revoke access anytime at: https://myaccount.google.com/permissions

## Next Steps

After fetching emails:
1. Review saved newsletters in `newsletters/` directory
2. Run `/curate` skill to analyze and filter articles
3. Curated articles will be ready for Notion export

## Advanced Usage

### Programmatic Integration

```python
#!/usr/bin/env python3
"""
Example: Fetch newsletters and extract article URLs
"""
import json
from gmail_fetcher import GmailFetcher
import re

def extract_urls(text):
    """Extract URLs from email body."""
    url_pattern = r'https?://[^\s<>"{}|\\^`\[\]]+'
    return re.findall(url_pattern, text)

# Fetch emails
fetcher = GmailFetcher()
fetcher.authenticate()
emails = fetcher.fetch_newsletters(max_results=5)

# Extract all URLs
for email in emails:
    urls = extract_urls(email['body'])
    print(f"\n{email['subject']}:")
    for url in urls[:5]:  # First 5 URLs
        print(f"  - {url}")
```

### Cron Job Setup

Run automatically every day at 9 AM:

```bash
# Add to crontab
crontab -e

# Add this line:
0 9 * * * cd /Users/eduard/Development/ai-reading-radar && /usr/bin/python3 scripts/gmail_fetcher.py >> logs/fetch.log 2>&1
```

### Custom Query Builder

For advanced Gmail queries:

```python
# Search for specific keywords in AI newsletters
python3 gmail_fetcher.py --from "@tldrnewsletter.com" --label "AI"

# The script internally builds: "from:@tldrnewsletter.com label:AI is:unread"
```

Gmail search operators you can use:
- `from:email@domain.com` - From specific sender
- `subject:"keyword"` - Subject contains keyword
- `after:2025/01/01` - Emails after date
- `has:attachment` - Has attachments
- `is:unread` - Unread only (default in script)

## License

Part of the AI Reading Radar project. See main README for license information.
