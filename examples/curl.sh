#!/usr/bin/env sh
# Talk to the SignlyPDF MCP server with plain HTTP. Needs an API token (Settings -> API).
# Usage: SIGNLY_TOKEN=xxx ./curl.sh
URL=https://signlypdf.com/mcp
H1="Authorization: Bearer $SIGNLY_TOKEN"
H2="Content-Type: application/json"

echo "== initialize"
curl -s "$URL" -H "$H1" -H "$H2" -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"curl","version":"1"}}}'

echo; echo "== tools/list"
curl -s "$URL" -H "$H1" -H "$H2" -d '{"jsonrpc":"2.0","id":2,"method":"tools/list"}' | head -c 600

echo; echo "== list_templates"
curl -s "$URL" -H "$H1" -H "$H2" -d '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"list_templates","arguments":{}}}'
echo
