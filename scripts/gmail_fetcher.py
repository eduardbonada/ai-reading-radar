#!/usr/bin/env python3
"""
Gmail Fetcher for AI Newsletter Curation
Fetches emails matching specific criteria: unread, labeled 'AI', from @tldrnewsletter.com
"""

import os
import sys
import json
import base64
import argparse
from pathlib import Path
from typing import List, Dict, Optional
from email.mime.text import MIMEText
from datetime import datetime

try:
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow
    from googleapiclient.discovery import build
    from googleapiclient.errors import HttpError
except ImportError:
    print("Error: Google API libraries not installed.", file=sys.stderr)
    print("Install with: pip install google-auth-oauthlib google-auth-httplib2 google-api-python-client", file=sys.stderr)
    sys.exit(1)

# Gmail API scopes - modify access (needed to mark as read)
SCOPES = ['https://www.googleapis.com/auth/gmail.modify']

# Configuration
CREDENTIALS_FILE = 'credentials.json'  # OAuth2 credentials from Google Cloud Console
TOKEN_FILE = 'token.json'  # Cached authentication token


class GmailFetcher:
    """Fetches emails from Gmail based on specified criteria."""

    def __init__(self, credentials_path: Optional[str] = None, token_path: Optional[str] = None):
        """
        Initialize Gmail fetcher.

        Args:
            credentials_path: Path to OAuth2 credentials.json file
            token_path: Path to token.json file for cached authentication
        """
        self.creds_path = credentials_path or CREDENTIALS_FILE
        self.token_path = token_path or TOKEN_FILE
        self.service = None

    def authenticate(self) -> None:
        """Authenticate with Gmail API using OAuth2."""
        creds = None

        # Load cached token if exists
        if os.path.exists(self.token_path):
            creds = Credentials.from_authorized_user_file(self.token_path, SCOPES)

        # If no valid credentials, authenticate
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                creds.refresh(Request())
            else:
                if not os.path.exists(self.creds_path):
                    raise FileNotFoundError(
                        f"Credentials file not found: {self.creds_path}\n"
                        "Download from Google Cloud Console: https://console.cloud.google.com/apis/credentials"
                    )
                flow = InstalledAppFlow.from_client_secrets_file(self.creds_path, SCOPES)
                creds = flow.run_local_server(port=0)

            # Save token for future runs
            with open(self.token_path, 'w') as token:
                token.write(creds.to_json())

        self.service = build('gmail', 'v1', credentials=creds)

    def fetch_newsletters(
        self,
        from_domain: str = "@tldrnewsletter.com",
        label: str = "AI",
        unread_only: bool = True,
        max_results: int = 10,
        mark_as_read: bool = True
    ) -> List[Dict]:
        """
        Fetch newsletters matching criteria.

        Args:
            from_domain: Email domain to filter (e.g., "@tldrnewsletter.com")
            label: Gmail label to filter (e.g., "AI")
            unread_only: Only fetch unread emails
            max_results: Maximum number of emails to fetch
            mark_as_read: Mark fetched emails as read

        Returns:
            List of email dictionaries with id, subject, from, date, body
        """
        if not self.service:
            raise RuntimeError("Not authenticated. Call authenticate() first.")

        # Build Gmail search query
        query_parts = [f"from:{from_domain}"]
        if label:
            query_parts.append(f"label:{label}")
        if unread_only:
            query_parts.append("is:unread")

        query = " ".join(query_parts)

        try:
            # Search for messages
            results = self.service.users().messages().list(
                userId='me',
                q=query,
                maxResults=max_results
            ).execute()

            messages = results.get('messages', [])

            if not messages:
                print(f"No messages found matching: {query}", file=sys.stderr)
                return []

            # Fetch full message details
            emails = []
            for msg in messages:
                email_data = self._get_message_details(msg['id'])
                if email_data:
                    emails.append(email_data)

                    # Mark as read if requested
                    if mark_as_read:
                        self._mark_as_read(msg['id'])

            return emails

        except HttpError as error:
            print(f"Gmail API error: {error}", file=sys.stderr)
            return []

    def _get_message_details(self, msg_id: str) -> Optional[Dict]:
        """Get full details for a specific message."""
        try:
            message = self.service.users().messages().get(
                userId='me',
                id=msg_id,
                format='full'
            ).execute()

            # Extract headers
            headers = message['payload']['headers']
            subject = next((h['value'] for h in headers if h['name'].lower() == 'subject'), 'No Subject')
            from_email = next((h['value'] for h in headers if h['name'].lower() == 'from'), 'Unknown')
            date = next((h['value'] for h in headers if h['name'].lower() == 'date'), '')

            # Extract body
            body = self._get_message_body(message['payload'])

            return {
                'id': msg_id,
                'subject': subject,
                'from': from_email,
                'date': date,
                'body': body,
                'snippet': message.get('snippet', '')
            }

        except HttpError as error:
            print(f"Error fetching message {msg_id}: {error}", file=sys.stderr)
            return None

    def _get_message_body(self, payload: Dict) -> str:
        """Extract email body from message payload."""
        body = ""

        # Handle different payload structures
        if 'parts' in payload:
            # Multipart message
            for part in payload['parts']:
                if part['mimeType'] == 'text/plain':
                    data = part['body'].get('data', '')
                    if data:
                        body = base64.urlsafe_b64decode(data).decode('utf-8', errors='ignore')
                        break
                elif part['mimeType'] == 'text/html':
                    data = part['body'].get('data', '')
                    if data and not body:  # Use HTML as fallback
                        body = base64.urlsafe_b64decode(data).decode('utf-8', errors='ignore')
                elif 'parts' in part:
                    # Nested parts (recursive)
                    body = self._get_message_body(part)
                    if body:
                        break
        else:
            # Single part message
            data = payload['body'].get('data', '')
            if data:
                body = base64.urlsafe_b64decode(data).decode('utf-8', errors='ignore')

        return body

    def _mark_as_read(self, msg_id: str) -> bool:
        """Mark a message as read."""
        try:
            self.service.users().messages().modify(
                userId='me',
                id=msg_id,
                body={'removeLabelIds': ['UNREAD']}
            ).execute()
            return True
        except HttpError as error:
            print(f"Error marking message {msg_id} as read: {error}", file=sys.stderr)
            return False

    def save_emails(self, emails: List[Dict], output_dir: str = 'newsletters') -> None:
        """
        Save emails to files.

        Args:
            emails: List of email dictionaries
            output_dir: Directory to save emails
        """
        output_path = Path(output_dir)
        output_path.mkdir(exist_ok=True)

        for email in emails:
            # Create filename from subject and date
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            safe_subject = "".join(c if c.isalnum() or c in (' ', '-', '_') else '_' for c in email['subject'])
            safe_subject = safe_subject[:50]  # Limit length
            filename = f"{timestamp}_{safe_subject}.txt"

            filepath = output_path / filename

            # Write email content
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(f"Subject: {email['subject']}\n")
                f.write(f"From: {email['from']}\n")
                f.write(f"Date: {email['date']}\n")
                f.write(f"ID: {email['id']}\n")
                f.write("-" * 80 + "\n\n")
                f.write(email['body'])

            print(f"Saved: {filepath}")


def main():
    """Main entry point for CLI usage."""
    parser = argparse.ArgumentParser(
        description='Fetch AI newsletters from Gmail',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Fetch unread AI newsletters from TLDR
  python gmail_fetcher.py

  # Fetch all newsletters (including read)
  python gmail_fetcher.py --include-read

  # Fetch from different domain
  python gmail_fetcher.py --from "@substack.com"

  # Fetch more emails
  python gmail_fetcher.py --max 25

  # Output as JSON
  python gmail_fetcher.py --format json
        """
    )

    parser.add_argument(
        '--from',
        dest='from_domain',
        default='@tldrnewsletter.com',
        help='Email domain to filter (default: @tldrnewsletter.com)'
    )
    parser.add_argument(
        '--label',
        default='AI',
        help='Gmail label to filter (default: AI)'
    )
    parser.add_argument(
        '--include-read',
        action='store_true',
        help='Include read emails (default: unread only)'
    )
    parser.add_argument(
        '--max',
        type=int,
        default=10,
        help='Maximum emails to fetch (default: 10)'
    )
    parser.add_argument(
        '--no-mark-read',
        action='store_true',
        help='Do not mark fetched emails as read (default: mark as read)'
    )
    parser.add_argument(
        '--format',
        choices=['text', 'json'],
        default='text',
        help='Output format (default: text)'
    )
    parser.add_argument(
        '--output-dir',
        default='newsletters',
        help='Directory to save emails (default: newsletters/)'
    )
    parser.add_argument(
        '--credentials',
        help='Path to credentials.json file'
    )
    parser.add_argument(
        '--token',
        help='Path to token.json file'
    )

    args = parser.parse_args()

    # Initialize fetcher
    fetcher = GmailFetcher(
        credentials_path=args.credentials,
        token_path=args.token
    )

    print("Authenticating with Gmail...", file=sys.stderr)
    fetcher.authenticate()

    print(f"Fetching newsletters from {args.from_domain} with label '{args.label}'...", file=sys.stderr)
    emails = fetcher.fetch_newsletters(
        from_domain=args.from_domain,
        label=args.label,
        unread_only=not args.include_read,
        max_results=args.max,
        mark_as_read=not args.no_mark_read
    )

    if not emails:
        print("No emails found.", file=sys.stderr)
        return

    print(f"\nFound {len(emails)} email(s)", file=sys.stderr)

    # Output results
    if args.format == 'json':
        print(json.dumps(emails, indent=2))
    else:
        fetcher.save_emails(emails, args.output_dir)
        print(f"\nEmails saved to {args.output_dir}/")


if __name__ == '__main__':
    main()
