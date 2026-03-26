#!/usr/bin/env python3
import os
import sys
import secrets
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ENV_PATH = ROOT / '.env'


def load_env(path: Path):
    if not path.exists():
        return {}
    env = {}
    for line in path.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith('#') or '=' not in line:
            continue
        k, v = line.split('=', 1)
        env[k.strip()] = v.strip()
    return env


env = load_env(ENV_PATH)
client_id = os.getenv('REDDIT_CLIENT_ID') or env.get('REDDIT_CLIENT_ID')
redirect_uri = os.getenv('REDDIT_REDIRECT_URI') or env.get('REDDIT_REDIRECT_URI') or 'http://localhost:8080'
duration = os.getenv('REDDIT_OAUTH_DURATION') or env.get('REDDIT_OAUTH_DURATION') or 'permanent'
scope = os.getenv('REDDIT_OAUTH_SCOPE') or env.get('REDDIT_OAUTH_SCOPE') or 'identity read history'
state = secrets.token_urlsafe(24)

if not client_id:
    print('Missing REDDIT_CLIENT_ID. Put it in .env first.')
    sys.exit(1)

params = {
    'client_id': client_id,
    'response_type': 'code',
    'state': state,
    'redirect_uri': redirect_uri,
    'duration': duration,
    'scope': scope,
}

url = 'https://www.reddit.com/api/v1/authorize?' + urllib.parse.urlencode(params)
print('Open this URL in a browser and approve the app:')
print(url)
print('\nSave this STATE value to verify the callback:')
print(state)
print('\nExpected redirect URI:')
print(redirect_uri)
