#!/usr/bin/env python3
"""
Test script to verify Gmail API setup.
Run this after completing GMAIL_SETUP.md to ensure everything is configured correctly.
"""

import os
import sys
from pathlib import Path

# ANSI color codes for terminal output
GREEN = '\033[92m'
RED = '\033[91m'
YELLOW = '\033[93m'
BLUE = '\033[94m'
RESET = '\033[0m'


def check_mark(passed: bool) -> str:
    """Return check mark or X based on test result."""
    return f"{GREEN}✓{RESET}" if passed else f"{RED}✗{RESET}"


def test_python_version():
    """Check Python version is 3.7+"""
    print(f"{BLUE}Testing Python version...{RESET}")
    version = sys.version_info
    passed = version.major == 3 and version.minor >= 7
    print(f"  {check_mark(passed)} Python {version.major}.{version.minor}.{version.micro}")
    if not passed:
        print(f"    {YELLOW}Warning: Python 3.7+ recommended{RESET}")
    return passed


def test_dependencies():
    """Check if required packages are installed."""
    print(f"\n{BLUE}Testing Python dependencies...{RESET}")

    required = [
        'google.auth',
        'google_auth_oauthlib',
        'googleapiclient'
    ]

    all_passed = True
    for package in required:
        try:
            __import__(package)
            print(f"  {check_mark(True)} {package}")
        except ImportError:
            print(f"  {check_mark(False)} {package} (not installed)")
            all_passed = False

    if not all_passed:
        print(f"\n  {YELLOW}Install dependencies with:{RESET}")
        print(f"  pip install -r requirements.txt")

    return all_passed


def test_credentials_file():
    """Check if credentials.json exists."""
    print(f"\n{BLUE}Testing credentials.json...{RESET}")

    creds_file = Path('credentials.json')
    exists = creds_file.exists()

    if exists:
        print(f"  {check_mark(True)} credentials.json found")

        # Check if it's valid JSON
        try:
            import json
            with open(creds_file) as f:
                data = json.load(f)

            # Check for required fields
            if 'installed' in data or 'web' in data:
                print(f"  {check_mark(True)} Valid OAuth2 credentials format")
            else:
                print(f"  {check_mark(False)} Invalid credentials format")
                return False

        except json.JSONDecodeError:
            print(f"  {check_mark(False)} Invalid JSON format")
            return False
    else:
        print(f"  {check_mark(False)} credentials.json not found")
        print(f"\n  {YELLOW}Download from Google Cloud Console:{RESET}")
        print(f"  https://console.cloud.google.com/apis/credentials")
        print(f"  See GMAIL_SETUP.md for instructions")
        return False

    return True


def test_token_file():
    """Check if token.json exists (authentication completed)."""
    print(f"\n{BLUE}Testing authentication token...{RESET}")

    token_file = Path('token.json')
    exists = token_file.exists()

    if exists:
        print(f"  {check_mark(True)} token.json found (already authenticated)")
    else:
        print(f"  {check_mark(False)} token.json not found (not authenticated yet)")
        print(f"\n  {YELLOW}Run gmail_fetcher.py to authenticate:{RESET}")
        print(f"  python3 scripts/gmail_fetcher.py")

    return exists


def test_gmail_fetcher():
    """Check if gmail_fetcher.py exists and is importable."""
    print(f"\n{BLUE}Testing gmail_fetcher.py...{RESET}")

    fetcher_file = Path('scripts/gmail_fetcher.py')
    exists = fetcher_file.exists()

    if exists:
        print(f"  {check_mark(True)} gmail_fetcher.py found")

        # Try importing (without running)
        try:
            sys.path.insert(0, 'scripts')
            from gmail_fetcher import GmailFetcher
            print(f"  {check_mark(True)} GmailFetcher class importable")
            return True
        except ImportError as e:
            print(f"  {check_mark(False)} Import error: {e}")
            return False
    else:
        print(f"  {check_mark(False)} gmail_fetcher.py not found")
        return False


def test_output_directory():
    """Check if output directory exists or can be created."""
    print(f"\n{BLUE}Testing output directory...{RESET}")

    output_dir = Path('newsletters')

    if output_dir.exists():
        print(f"  {check_mark(True)} newsletters/ directory exists")

        # Count existing files
        files = list(output_dir.glob('*.txt'))
        if files:
            print(f"  {check_mark(True)} Found {len(files)} downloaded email(s)")
        else:
            print(f"  {YELLOW}  No emails downloaded yet{RESET}")
    else:
        try:
            output_dir.mkdir(exist_ok=True)
            print(f"  {check_mark(True)} Created newsletters/ directory")
            return True
        except Exception as e:
            print(f"  {check_mark(False)} Cannot create directory: {e}")
            return False

    return True


def test_gmail_connection():
    """Test actual Gmail API connection (if authenticated)."""
    print(f"\n{BLUE}Testing Gmail API connection...{RESET}")

    if not Path('token.json').exists():
        print(f"  {YELLOW}Skipped (not authenticated yet){RESET}")
        return None

    try:
        sys.path.insert(0, 'scripts')
        from gmail_fetcher import GmailFetcher

        fetcher = GmailFetcher()
        fetcher.authenticate()

        # Try to access Gmail
        if fetcher.service:
            # Test with a simple API call
            profile = fetcher.service.users().getProfile(userId='me').execute()
            email = profile.get('emailAddress', 'Unknown')
            print(f"  {check_mark(True)} Connected to Gmail: {email}")
            return True
        else:
            print(f"  {check_mark(False)} Authentication failed")
            return False

    except Exception as e:
        print(f"  {check_mark(False)} Connection error: {e}")
        return False


def main():
    """Run all tests and provide summary."""
    print(f"\n{'='*60}")
    print(f"{BLUE}Gmail API Setup Test{RESET}")
    print(f"{'='*60}\n")

    # Change to project root directory
    script_dir = Path(__file__).parent
    project_root = script_dir.parent
    os.chdir(project_root)

    print(f"Project directory: {project_root}\n")

    # Run tests
    results = []
    results.append(("Python version", test_python_version()))
    results.append(("Dependencies", test_dependencies()))
    results.append(("Credentials file", test_credentials_file()))
    results.append(("Gmail fetcher", test_gmail_fetcher()))
    results.append(("Output directory", test_output_directory()))
    results.append(("Authentication token", test_token_file()))

    # Only test connection if previous tests passed
    if results[-1][1]:  # If token exists
        results.append(("Gmail connection", test_gmail_connection()))

    # Summary
    print(f"\n{'='*60}")
    print(f"{BLUE}Test Summary{RESET}")
    print(f"{'='*60}\n")

    passed = sum(1 for _, result in results if result is True)
    failed = sum(1 for _, result in results if result is False)
    skipped = sum(1 for _, result in results if result is None)
    total = len(results)

    for test_name, result in results:
        status = check_mark(result) if result is not None else f"{YELLOW}⊘{RESET}"
        print(f"  {status} {test_name}")

    print(f"\n  Total: {total} | Passed: {GREEN}{passed}{RESET} | Failed: {RED}{failed}{RESET} | Skipped: {YELLOW}{skipped}{RESET}\n")

    # Next steps
    if failed > 0:
        print(f"{YELLOW}Next steps:{RESET}")
        if not Path('credentials.json').exists():
            print(f"  1. Set up Gmail API and download credentials.json")
            print(f"     See: GMAIL_SETUP.md")

        if not results[1][1]:  # Dependencies failed
            print(f"  2. Install dependencies:")
            print(f"     pip install -r requirements.txt")

        if not Path('token.json').exists():
            print(f"  3. Authenticate with Gmail:")
            print(f"     python3 scripts/gmail_fetcher.py")
    else:
        print(f"{GREEN}✓ All tests passed!{RESET}")
        print(f"\n{BLUE}You're ready to fetch newsletters:{RESET}")
        print(f"  python3 scripts/gmail_fetcher.py")
        print(f"  claude /fetch-newsletters")

    print(f"\n{'='*60}\n")

    # Exit code
    sys.exit(0 if failed == 0 else 1)


if __name__ == '__main__':
    main()
