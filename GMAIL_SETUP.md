# Gmail API Reference

## Quick Commands

```bash
# Fetch newsletters
python3 scripts/gmail_fetcher.py

# Options
python3 scripts/gmail_fetcher.py --include-read --max 25
python3 scripts/gmail_fetcher.py --from "@substack.com"
python3 scripts/gmail_fetcher.py --format json
```

## Troubleshooting

### Access Blocked Error
**Solution**: Add your email as test user in OAuth consent screen
1. Go to: https://console.cloud.google.com/apis/credentials/consent
2. Add email under "Test users"
3. Make sure app is in "Testing" mode

### Authentication Fails
```bash
rm token.json
python3 scripts/gmail_fetcher.py  # Re-authenticate
```

### No Emails Found
```bash
# Try including read emails
python3 scripts/gmail_fetcher.py --include-read

# Check if label exists
python3 scripts/gmail_fetcher.py --label ""
```

### Quota Exceeded (rare)
Wait 24 hours or request increase at https://console.cloud.google.com

## Security

- Uses read-only scope (`gmail.readonly`)
- Revoke access: https://myaccount.google.com/permissions
- Never commit `credentials.json` or `token.json`

## Links

- Gmail API Docs: https://developers.google.com/gmail/api
- OAuth Guide: https://developers.google.com/identity/protocols/oauth2
