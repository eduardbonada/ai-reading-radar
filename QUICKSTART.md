# Quick Reference

## Daily Workflow

```bash
# 1. Fetch newsletters
python3 scripts/gmail_fetcher.py

# 2. Curate articles
claude /curate
```

## Common Commands

```bash
# Fetch options
python3 scripts/gmail_fetcher.py --include-read
python3 scripts/gmail_fetcher.py --max 25
python3 scripts/gmail_fetcher.py --from "@substack.com"

# Automate (cron)
0 9 * * * cd ~/ai-reading-radar && python3 scripts/gmail_fetcher.py
```

## Troubleshooting

```bash
# No emails found?
python3 scripts/gmail_fetcher.py --include-read

# Auth fails?
rm token.json && python3 scripts/gmail_fetcher.py

# Import errors?
pip install -r requirements.txt
```

See `GMAIL_SETUP.md` for detailed troubleshooting.
