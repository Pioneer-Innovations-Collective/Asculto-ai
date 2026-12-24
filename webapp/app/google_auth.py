"""Google OpenID Connect sign-in helpers.

Enabled only when GOOGLE_OAUTH_CLIENT_ID and GOOGLE_OAUTH_CLIENT_SECRET are set.
The flow uses the authorization-code redirect with a state cookie; user identity
comes from Google's OpenID Connect userinfo endpoint and must have a verified email.
"""
from __future__ import annotations

import json
import os
import urllib.parse
import urllib.request
from typing import Dict

AUTH_URL = "https://accounts.google.com/o/oauth2/v2/auth"
TOKEN_URL = "https://oauth2.googleapis.com/token"
USERINFO_URL = "https://openidconnect.googleapis.com/v1/userinfo"
SCOPE = "openid email profile"


def configured() -> bool:
    return bool(os.environ.get("GOOGLE_OAUTH_CLIENT_ID") and os.environ.get("GOOGLE_OAUTH_CLIENT_SECRET"))


def authorization_url(redirect_uri: str, state: str) -> str:
    q = urllib.parse.urlencode({
        "client_id": os.environ.get("GOOGLE_OAUTH_CLIENT_ID", ""),
        "redirect_uri": redirect_uri,
        "response_type": "code",
        "scope": SCOPE,
        "state": state,
        "access_type": "online",
        "prompt": "select_account",
    })
    return f"{AUTH_URL}?{q}"


def _json_request(url: str, data: Dict[str, str] | None = None, token: str = "") -> Dict:
    body = urllib.parse.urlencode(data).encode() if data else None
    req = urllib.request.Request(url, data=body)
    if data:
        req.add_header("Content-Type", "application/x-www-form-urlencoded")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=10) as resp:
        return json.loads(resp.read().decode())


def exchange_code(code: str, redirect_uri: str) -> str:
    payload = _json_request(TOKEN_URL, {
        "client_id": os.environ.get("GOOGLE_OAUTH_CLIENT_ID", ""),
        "client_secret": os.environ.get("GOOGLE_OAUTH_CLIENT_SECRET", ""),
        "code": code,
        "grant_type": "authorization_code",
        "redirect_uri": redirect_uri,
    })
    token = payload.get("access_token", "")
    if not token:
        raise ValueError("Google did not return an access token")
    return token


def userinfo(access_token: str) -> Dict:
    return _json_request(USERINFO_URL, token=access_token)
