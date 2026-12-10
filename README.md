# SignlyPDF MCP server

**SignlyPDF (Signly) - AI Contract Generator & eSignature MCP Server.**

Let an AI assistant write a contract from a description, place signature and date fields, send it for e-signature after you confirm a draft, follow who has signed and return the signed PDF with its Audit Trail.

- **Server URL:** `https://signlypdf.com/mcp`
- **Transport:** Streamable HTTP (remote, nothing to install)
- **Auth:** OAuth 2.1 (authorization code, PKCE S256, dynamic client registration) or an API token as `Authorization: Bearer`
- **Price:** the MCP server is free for every SignlyPDF account
- **Docs:** https://signlypdf.com/docs/mcp

This repository holds the public documentation, client configs, tool reference and examples. The service itself is hosted at [signlypdf.com](https://signlypdf.com).

## Connect

```bash
# Claude Code
claude mcp add --transport http signlypdf https://signlypdf.com/mcp
```

```json
// Cursor (~/.cursor/mcp.json)
{ "mcpServers": { "signlypdf": { "url": "https://signlypdf.com/mcp" } } }
```

Claude, ChatGPT, Gemini, Grok and clients without OAuth: see [clients/](clients/README.md).

## What it can do

34 tools, 9 prompts and a set of resources. Full list: [docs/tools.md](docs/tools.md), JSON Schemas: [schema/tools.json](schema/tools.json).

| Area | Tools |
|---|---|
| Write documents | `draft_legal_document`, `create_template`, `update_template`, `clone_template` |
| Send for signature | `create_submission`, `send_to_emails`, `send_document`, `resend_invitation`, `repeat_submission` |
| Follow progress | `list_submissions`, `get_submission`, `list_signers`, `get_signer`, `account_summary`, `template_funnel` |
| Read signed files | `get_signed_documents`, `get_signed_pdf`, `preview_signed`, `export_signed_data` |
| Review | `review_template`, `compare_templates`, `preview_template` |
| Clickwrap and webhooks | `list_clickwrap_consents`, `list_webhooks`, `create_webhook` |

### Safe by design

Anything that emails a signer is **two steps**: the first call returns a draft with a preview and a `confirm_token`; only a second call with the token sends it. A document the assistant read (a signer's note, a PDF with hidden text) cannot trigger a send on its own. Every action shows up in Settings → AI assistants, and "Revoke access" cuts the assistant off at once.

## Example prompts

1. Draft a one-page NDA between my company and a freelance designer, then send it for signature to alex@company.com.
2. Write a consulting agreement for 3 months at $4,000 a month and prepare it for signing. Show me the text first.
3. Who has not signed the lease I sent last week? Remind them.
4. Show the signed PDF of the latest contractor agreement and when each person signed.
5. Turn this PDF into a template with a signature and a date field for each party.

More: [docs/listing-kit.md](docs/listing-kit.md). A 30-task evaluation suite we run before each release: [docs/evals.md](docs/evals.md).

## Examples

| File | What |
|---|---|
| [examples/curl.sh](examples/curl.sh) | initialize, list tools and call one with plain HTTP |
| [examples/client.py](examples/client.py) | minimal Python client, also shows the two-step send |
| [examples/client.mjs](examples/client.mjs) | minimal Node client |

Create an API token in SignlyPDF (Settings → API) and run `SIGNLY_TOKEN=... python examples/client.py`.

## Registries and plugins

- [server.json](server.json) - manifest for the official MCP registry
- [plugin-openai/](plugin-openai) - ChatGPT app manifest

## Links

- Website: https://signlypdf.com
- Docs: https://signlypdf.com/docs/mcp
- Privacy: https://signlypdf.com/privacy-policy
- Terms: https://signlypdf.com/terms-of-service
- Support: support@signlypdf.com

## License

Documentation and examples are MIT-licensed ([LICENSE](LICENSE)). The SignlyPDF service is a commercial product.
