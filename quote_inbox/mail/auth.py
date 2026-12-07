import os
import atexit
from pathlib import Path

import dotenv
import msal

BASE_DIR = Path(__file__).resolve().parent.parent.parent
dotenv.load_dotenv(BASE_DIR / ".env.mac", override=True)

client_id = os.getenv("GRAPH_CLIENT_ID")
tenant_id = os.getenv("GRAPH_TENANT_ID")

cache = msal.SerializableTokenCache()
cache_token = BASE_DIR / "var" / "token_cache.json"

cache.deserialize(open(cache_token, "r").read())
atexit.register(lambda:
    open(cache_token, "w").write(cache.serialize())
    if cache.has_state_changed else None
)

global_client_app = msal.PublicClientApplication(
    client_id=client_id,
    authority=f"https://login.microsoftonline.com/{tenant_id}",
    token_cache=cache,
)

if(len(global_client_app.get_accounts()) == 0):
    flow = global_client_app.initiate_device_flow(scopes=["User.Read", "Mail.Read.Shared"])
    token = global_client_app.acquire_token_by_device_flow(flow)

print(global_client_app.get_accounts())