import os
from functools import cache

import requests
from dotenv import load_dotenv

load_dotenv()

__all__ = ["table", "rpc"]


URL = "https://vtimmqlnyoyxiwczfdwf.supabase.co"
ANON_KEY = os.environ["SUPABASE_ANON_KEY"]  # publishable key only
EMAIL = os.environ["BACKEND_EMAIL"]
PASSWORD = os.environ["BACKEND_PASSWORD"]

def sign_in(email, password):
    print('Sign in called')
    r = requests.post(
        url=f"{URL}/auth/v1/token?grant_type=password",
        headers={"apikey": ANON_KEY},
        json={"email": email, "password": password},
    )
    r.raise_for_status()
    return r.json().get("access_token")  # access_token, refresh_token, expires_in

@cache
def _session() -> requests.Session:
    """Sign in once and reuse the authenticated session for all calls."""
    session = requests.Session()
    token = sign_in(EMAIL, PASSWORD)
    session.headers.update({"apikey": ANON_KEY, "Authorization": f"Bearer {token}"})
    return session

def rpc(fn, params=None):
    r = _session().post(f"{URL}/rest/v1/rpc/{fn}", json=params or {})
    if not r.ok:
        raise RuntimeError(f"{fn}: {r.status_code} {r.text}")
    return r.json()

def table(table_name, params = None):
    table_data = _session().get(f"{URL}/rest/v1/{table_name}", params=params)
    table_data.raise_for_status()
    return table_data
