"""Minimal Python client for the Apify Standby HTTP & Streamable HTTP MCP endpoint."""

import json
import os
import urllib.request

STANDBY_URL = "https://ut0IR2E2Nfsx5k8Z2.apify.actor"
TOKEN = os.environ["APIFY_TOKEN"]

def call_mcp_tool(arguments: dict) -> dict:
    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/call",
        "params": {
            "name": "query_uk_companies_house_financials",
            "arguments": arguments,
        },
    }
    req = urllib.request.Request(
        f"{STANDBY_URL}/mcp",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {TOKEN}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))

if __name__ == "__main__":
    res = call_mcp_tool({'minNetAssetsGbp': 100000, 'maxItems': 25})
    print(json.dumps(res, indent=2)[:2000])
