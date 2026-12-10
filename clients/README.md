# Connect a client

| Client | How |
|---|---|
| **Claude** (claude.ai, Desktop) | Settings → Connectors → Add custom connector → `https://signlypdf.com/mcp`, then sign in. |
| **Claude Code** | `claude mcp add --transport http signlypdf https://signlypdf.com/mcp`, then `/mcp` to sign in. |
| **Cursor** | Put [`cursor.json`](cursor.json) in `~/.cursor/mcp.json` (or `.cursor/mcp.json` in a project). Sign in when prompted. |
| **ChatGPT** | Apps / connectors → SignlyPDF (OAuth). Manifest: [`../plugin-openai`](../plugin-openai). |
| **Gemini, Grok, others** | Add a remote MCP server (Streamable HTTP) with the URL above. |
| **Clients without OAuth** | Create an API token in SignlyPDF (Settings → API) and use [`api-token.json`](api-token.json). |
| **Claude Desktop via proxy** | [`claude-desktop.json`](claude-desktop.json) uses `mcp-remote`. |
