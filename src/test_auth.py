#!/usr/bin/env python3
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VENDOR = ROOT / 'vendor'
if str(VENDOR) not in sys.path:
    sys.path.insert(0, str(VENDOR))

from dotenv import load_dotenv
import praw

load_dotenv(ROOT / '.env')

required = [
    'REDDIT_CLIENT_ID',
    'REDDIT_CLIENT_SECRET',
    'REDDIT_REFRESH_TOKEN',
    'REDDIT_USER_AGENT',
]
missing = [key for key in required if not os.getenv(key)]
if missing:
    print('Missing environment variables:', ', '.join(missing))
    print('Copy .env.example to .env and fill in the OAuth values.')
    sys.exit(1)

reddit = praw.Reddit(
    client_id=os.environ['REDDIT_CLIENT_ID'],
    client_secret=os.environ['REDDIT_CLIENT_SECRET'],
    refresh_token=os.environ['REDDIT_REFRESH_TOKEN'],
    user_agent=os.environ['REDDIT_USER_AGENT'],
)

me = reddit.user.me()
print('Authenticated as:', me)
print('Read-only?:', reddit.read_only)

sub = reddit.subreddit('startups')
print('Subreddit check:', sub.display_name, '-', sub.subscribers, 'subscribers')
for idx, post in enumerate(sub.hot(limit=3), start=1):
    print(f'{idx}. {post.title} | score={post.score} | comments={post.num_comments}')
