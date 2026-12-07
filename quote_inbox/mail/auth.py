import os
from pathlib import Path

import dotenv
import msal

BASE_DIR = Path(__file__).resolve().parent.parent.parent
dotenv.load_dotenv(BASE_DIR / ".env.mac", override=True)

client_id = os.getenv("GRAPH_CLIENT_ID")
tenant_id = os.getenv("GRAPH_TENANT_ID")


global_token_cache = msal.TokenCache()
global_client_app = msal.PublicClientApplication(
    client_id=client_id,
    authority=f"https://login.microsoftonline.com/{tenant_id}",
    token_cache=global_token_cache,
)
flow = global_client_app.initiate_device_flow(scopes=["User.Read", "Mail.Read.Shared"])
print(flow)
token = global_client_app.acquire_token_by_device_flow(flow)
print(token)
print(global_client_app.get_accounts())