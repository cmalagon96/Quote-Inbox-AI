"""Sign in to Microsoft with the device-code flow and keep the token between runs.

Run with: .venv/bin/python -m quote_inbox.mail.auth

The token cache is saved to var/token_cache.json (git-ignored). It holds a refresh
token, so treat it like a password: it never leaves var/ and is never printed.
"""

import os
from pathlib import Path

import dotenv
import msal

BASE_DIR = Path(__file__).resolve().parent.parent.parent
ENV_FILE = BASE_DIR / ".env.mac"
CACHE_FILE = BASE_DIR / "var" / "token_cache.json"
SCOPES = ["User.Read", "Mail.Read.Shared"]


def load_settings() -> tuple[str, str]:
    """Read the client id and tenant id, or stop with a clear message."""
    dotenv.load_dotenv(ENV_FILE, override=True)
    client_id = os.getenv("GRAPH_CLIENT_ID")
    tenant_id = os.getenv("GRAPH_TENANT_ID")
    missing = [
        name
        for name, value in (
            ("GRAPH_CLIENT_ID", client_id),
            ("GRAPH_TENANT_ID", tenant_id),
        )
        if not value
    ]
    if missing:
        raise SystemExit(f"Missing in {ENV_FILE.name}: {', '.join(missing)}")
    return client_id, tenant_id


def load_cache(path: Path) -> msal.SerializableTokenCache:
    """Load the saved token cache. On the first run there is none yet, so start empty."""
    cache = msal.SerializableTokenCache()
    if path.exists():
        cache.deserialize(path.read_text())
    return cache


def save_cache(cache: msal.SerializableTokenCache, path: Path) -> None:
    """Write the cache only if something changed, readable by this user only."""
    if cache.has_state_changed:
        path.parent.mkdir(parents=True, exist_ok=True)
        # Create the file as owner-only from the start, so the token is never
        # readable by others, not even for a moment. fchmod also locks down a
        # file that already existed with looser permissions, before writing.
        fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
        os.fchmod(fd, 0o600)
        with os.fdopen(fd, "w") as f:
            f.write(cache.serialize())


def get_token(app: msal.PublicClientApplication) -> dict:
    """Use a cached token if there is one; otherwise sign in with a device code."""
    accounts = app.get_accounts()
    if accounts:
        result = app.acquire_token_silent(SCOPES, account=accounts[0])
        if result and "access_token" in result:
            return result

    flow = app.initiate_device_flow(scopes=SCOPES)
    if "user_code" not in flow:
        raise SystemExit(
            f"Could not start sign-in: {flow.get('error')}: {flow.get('error_description')}"
        )
    # Show the instructions BEFORE waiting, or the script waits silently.
    print(flow["message"], flush=True)
    return app.acquire_token_by_device_flow(flow)


def main() -> None:
    client_id, tenant_id = load_settings()
    cache = load_cache(CACHE_FILE)
    app = msal.PublicClientApplication(
        client_id,
        authority=f"https://login.microsoftonline.com/{tenant_id}",
        token_cache=cache,
    )
    result = get_token(app)
    save_cache(cache, CACHE_FILE)

    # Never print the result itself: on success it contains the access token.
    if "access_token" in result:
        print("Signed in: token received.")
    else:
        print(
            f"Sign-in failed: {result.get('error')}: {result.get('error_description')}"
        )
        raise SystemExit(1)


if __name__ == "__main__":
    main()
