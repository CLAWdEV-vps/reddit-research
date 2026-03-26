# Reddit Research Setup

This folder prepares Reddit access from the server using the official Reddit API through PRAW.

## Status

Installed locally in this project:
- `praw`
- `python-dotenv`

Installed into:
- `reddit-research/vendor/`

This avoids needing system-level virtualenv support.

## Files

- `.env.example` — template for OAuth credentials
- `src/test_auth.py` — auth + basic subreddit smoke test
- `vendor/` — local Python dependencies for this project

## Setup

1. Copy the example file:

```bash
cd /root/.openclaw/workspace/reddit-research
cp .env.example .env
```

2. Fill in:
- `REDDIT_CLIENT_ID`
- `REDDIT_CLIENT_SECRET`
- `REDDIT_REFRESH_TOKEN`
- `REDDIT_USER_AGENT`

## Test

```bash
cd /root/.openclaw/workspace/reddit-research
python3 src/test_auth.py
```

## Notes

- This is for server-side Reddit research / automation.
- This is separate from Devvit.
- Do not commit `.env`.
