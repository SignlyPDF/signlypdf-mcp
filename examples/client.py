"""Minimal SignlyPDF MCP client (standard library only).

SIGNLY_TOKEN=xxx python client.py            # lists your templates
SIGNLY_TOKEN=xxx python client.py draft      # shows the two-step send flow, sends nothing
"""
import json, os, sys, urllib.request

URL = "https://signlypdf.com/mcp"
TOKEN = os.environ["SIGNLY_TOKEN"]
_id = 0


def rpc(method, params=None):
    global _id
    _id += 1
    body = {"jsonrpc": "2.0", "id": _id, "method": method}
    if params is not None:
        body["params"] = params
    req = urllib.request.Request(
        URL, data=json.dumps(body).encode(),
        headers={"Authorization": f"Bearer {TOKEN}", "Content-Type": "application/json"})
    with urllib.request.urlopen(req) as r:
        return json.load(r)


def call(name, **arguments):
    res = rpc("tools/call", {"name": name, "arguments": arguments})
    return res.get("result", res)


rpc("initialize", {"protocolVersion": "2025-06-18", "capabilities": {},
                   "clientInfo": {"name": "example", "version": "1"}})

if len(sys.argv) > 1 and sys.argv[1] == "draft":
    # Step 1 returns a draft and a confirm_token. Nothing is emailed yet.
    draft = call("send_to_emails", template_id=int(os.environ.get("TEMPLATE_ID", "0")),
                 emails=["test@example.com"])
    print(json.dumps(draft, indent=2))
    print("\nTo send, call the same tool again with the confirm_token from above.")
else:
    print(json.dumps(call("list_templates"), indent=2))
