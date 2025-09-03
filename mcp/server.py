import httpx
from fastmcp import FastMCP

import os
from dotenv import load_dotenv

load_dotenv()

SUPABASE_URL = os.environ.get("SUPABASE_URL")
SUPABASE_KEY = os.environ.get("SUPABASE_KEY")

# Create an HTTP client for your API
client = httpx.AsyncClient(base_url=SUPABASE_URL)

# Load your OpenAPI spec
openapi_spec = httpx.get(
    f"{SUPABASE_URL}/rest/v1/", headers={"apikey": SUPABASE_KEY}
).json()

# Create the MCP server
mcp = FastMCP.from_openapi(
    openapi_spec=openapi_spec, client=client, name="supabase"
)

if __name__ == "__main__":
    mcp.run()
