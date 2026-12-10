# SignlyPDF MCP Server: AI Contract Generator & eSignature for Claude, ChatGPT, Cursor and Gemini

**SignlyPDF (Signly)** is an electronic signature service with an AI contract generator. Its **remote MCP (Model Context Protocol) server** lets an AI assistant draft a contract from a plain-language description, place signature and date fields, send the document for e-signature after you confirm a draft, follow who has signed, and return the signed PDF with its **Audit Trail**.

Works with **Claude**, **Claude Code**, **ChatGPT**, **Cursor**, **Gemini**, **Grok** and any other MCP-compatible AI client.

| | |
|---|---|
| **Server URL** | `https://signlypdf.com/mcp` |
| **Transport** | Streamable HTTP (remote, nothing to install) |
| **Authentication** | OAuth 2.1 (authorization code, PKCE S256, dynamic client registration) or API token (`Authorization: Bearer`) |
| **Tools / prompts** | 34 tools, 9 prompts, resources and starter documents |
| **Price** | The MCP server is **free for every SignlyPDF account**. Unlimited documents and signers on every plan from $1.95 a week |
| **Documentation** | https://signlypdf.com/docs/mcp |
| **Website** | https://signlypdf.com |

> This repository contains the public documentation, client configurations, tool reference, JSON schemas, listing manifests and code examples for the SignlyPDF MCP server. The service itself runs at [signlypdf.com](https://signlypdf.com).

---

## Table of contents

- [What is the SignlyPDF MCP server?](#what-is-the-signlypdf-mcp-server)
- [What you can do with it](#what-you-can-do-with-it)
- [Quick start: connect your AI assistant](#quick-start-connect-your-ai-assistant)
- [Example prompts](#example-prompts)
- [All tools](#all-tools)
- [How sending works: draft first, confirm second](#how-sending-works-draft-first-confirm-second)
- [Security, privacy and control](#security-privacy-and-control)
- [Authentication: OAuth 2.1 or API token](#authentication-oauth-21-or-api-token)
- [Code examples](#code-examples)
- [Supported clients](#supported-clients)
- [Use cases](#use-cases)
- [FAQ](#faq)
- [Repository contents](#repository-contents)
- [Links](#links)

---

## What is the SignlyPDF MCP server?

The [Model Context Protocol](https://modelcontextprotocol.io) (MCP) is an open standard that lets AI assistants use external tools. The SignlyPDF MCP server gives an assistant a full **contract and e-signature workflow**:

1. **Write** a contract, NDA, agreement, offer letter, consent form or waiver from a short description, or import your own text or PDF.
2. **Prepare** it for signing: signer roles, signature, date, text, checkbox and other fields.
3. **Send** it to one or many signers by email, in order or in parallel, with reminders and deadlines.
4. **Track** progress: who opened, who signed, who is stuck.
5. **Collect** the signed PDF together with the **Audit Trail** and the data signers filled in.

You stay in the chat. The assistant calls SignlyPDF for you, and nothing is emailed to a signer until you confirm.

## What you can do with it

- **AI contract generator.** Describe the deal ("a 3-month consulting agreement at $4,000 a month") and get a ready, branded document with signature fields.
- **Send documents for e-signature** from ChatGPT, Claude, Cursor or Gemini, to one signer or hundreds.
- **NDA, service agreement, rental agreement, freelance contract, offer letter, liability waiver, consent form, DPA, terms of service.** Start from your own text, a PDF, or a built-in starter.
- **Track signing status** and chase unsigned documents with reminders.
- **Fix mistakes fast:** correct a signer's email and resend the invitation.
- **Get the signed PDF and Audit Trail** and export what each signer filled in.
- **Review before sending:** check a template for missing fields, compare two versions in plain words, preview the pages.
- **Clickwrap:** list clickwrap acceptances and manage webhooks.
- **Schedule** sends and reminders, and cancel them if plans change.

## Quick start: connect your AI assistant

**Claude Code**

```bash
claude mcp add --transport http signlypdf https://signlypdf.com/mcp
```

**Cursor** (`~/.cursor/mcp.json`)

```json
{
  "mcpServers": {
    "signlypdf": { "url": "https://signlypdf.com/mcp" }
  }
}
```

**Claude (claude.ai and Desktop):** Settings → Connectors → Add custom connector → `https://signlypdf.com/mcp`, then sign in.

**ChatGPT:** Apps / connectors → SignlyPDF (OAuth). The manifest is in [`plugin-openai/`](plugin-openai).

**Any other MCP client:** add a remote server of type Streamable HTTP with the URL `https://signlypdf.com/mcp`. Clients without OAuth can use an [API token](clients/api-token.json).

More client configurations: [`clients/`](clients/README.md).

On first use the assistant opens a SignlyPDF sign-in page. You approve access, and the assistant works as your account. No SignlyPDF account yet? Sign up at https://signlypdf.com; the MCP server is free for every account.

## Example prompts

**Draft and send**
1. Draft a one-page NDA between my company and a freelance designer, then send it for signature to alex@company.com.
2. Write a consulting agreement for 3 months at $4,000 a month and prepare it for signing. Show me the text first.
3. Make a rental agreement for a one-bedroom apartment, landlord and tenant sign, and send it.
4. Turn this PDF into a template with a signature and a date field for each party.
5. Write a consent form with an optional checkbox and a dropdown with Yes, No, Maybe.

**Track and chase**
6. Who has not signed the lease I sent last week? Remind them.
7. Show everything pending for more than 3 days, grouped by signer.
8. Give me a digest of what was sent, signed and declined this week.

**Collect and fix**
9. Show the signed PDF of the latest contractor agreement and when each person signed.
10. Correct the signer email on document 128 and resend the invitation.
11. Compare the two versions of my service agreement template in plain words.
12. Export what signers filled in for the onboarding form.

More prompts and a 30-task evaluation suite: [docs/listing-kit.md](docs/listing-kit.md), [docs/evals.md](docs/evals.md).

## All tools

The server exposes **34 tools**. The complete reference with descriptions is in [docs/tools.md](docs/tools.md); machine-readable JSON Schemas are in [schema/tools.json](schema/tools.json) and [schema/prompts.json](schema/prompts.json).

| Area | Tools |
|---|---|
| **Write and import documents** | `draft_legal_document`, `create_template`, `update_template`, `clone_template` |
| **Send for signature** | `create_submission`, `send_to_emails`, `send_document`, `resend_invitation`, `repeat_submission` |
| **Follow progress** | `list_submissions`, `get_submission`, `list_signers`, `get_signer`, `account_summary`, `template_funnel` |
| **Read signed files** | `get_signed_documents`, `get_signed_pdf`, `preview_signed`, `export_signed_data` |
| **Review before sending** | `review_template`, `compare_templates`, `preview_template`, `get_template_pdf`, `get_template_files` |
| **Schedule** | `list_scheduled_actions`, `cancel_scheduled_action` |
| **Clickwrap and webhooks** | `list_clickwrap_consents`, `list_webhooks`, `create_webhook` |
| **Account and housekeeping** | `get_account`, `archive_submission`, `list_templates`, `get_template` |

**Prompts** (ready workflows): `send_nda`, `chase_unsigned`, `weekly_digest`, `draft_agreement`, `fix_signer_email`, `review_before_sending`, `explain_document`, `compare_versions`, `translate_agreement`.

**Resources:** field tag syntax (`signly://docs/field-tags`), an example mutual NDA (`signly://docs/examples/nda`), starter documents (`signly://starters/*`) and your templates (`signly://templates/{id}`).

## How sending works: draft first, confirm second

Anything that **emails a signer is two steps**:

1. The first call returns a **draft** with a preview and a `confirm_token`. Nothing is sent.
2. Only a second call with the token sends the document.

So the assistant always shows you what will go out, to whom, and you decide. The same flow applies to `create_submission`, `send_to_emails`, `send_document` and `resend_invitation`.

## Security, privacy and control

- **You stay in control.** No email reaches a signer without your confirmation of a draft.
- **Prompt-injection safe by design.** Text the assistant reads (a signer's note, hidden text in a PDF, a template name) cannot trigger a send or a change on its own. This is covered by dedicated safety tests in [docs/evals.md](docs/evals.md).
- **Scoped access.** On the consent screen you choose what the assistant may do; for example, unticking "Send documents" makes sending tools refuse.
- **Visible and revocable.** Settings → AI assistants shows each connection and every action it took. **Revoke access** stops the assistant at once.
- **Audit log.** Each call is recorded (tool, ids, outcome), never the message text.
- **OAuth 2.1 with PKCE.** API tokens are also supported for clients without OAuth.
- Emails sent through an assistant say so, so signers know where the document came from.

Privacy policy: https://signlypdf.com/privacy-policy · Terms: https://signlypdf.com/terms-of-service

## Authentication: OAuth 2.1 or API token

| Method | When to use |
|---|---|
| **OAuth 2.1** (authorization code + PKCE S256, dynamic client registration) | Claude, ChatGPT, Cursor and other clients that support remote MCP sign-in. Discovery via `/.well-known/oauth-protected-resource`. |
| **API token** | Scripts, CI, and clients without OAuth. Create it in SignlyPDF (Settings → API) and send it as `Authorization: Bearer <token>`. |

## Code examples

| File | What it shows |
|---|---|
| [`examples/curl.sh`](examples/curl.sh) | `initialize`, `tools/list` and a tool call with plain HTTP |
| [`examples/client.py`](examples/client.py) | minimal Python client (standard library only), including the two-step send |
| [`examples/client.mjs`](examples/client.mjs) | minimal Node.js client (no dependencies) |

```bash
export SIGNLY_TOKEN=your_api_token
curl -s https://signlypdf.com/mcp \
  -H "Authorization: Bearer $SIGNLY_TOKEN" -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}'
```

## Supported clients

Claude (claude.ai, Desktop), Claude Code, ChatGPT, Cursor, Gemini, Grok (coming soon) and any other client that supports **remote MCP over Streamable HTTP**.

## Use cases

- **Freelancers and agencies:** NDAs, statements of work and service agreements sent in a minute from the chat.
- **Startups and small businesses:** offer letters, contractor agreements, vendor contracts, DPAs.
- **Real estate and property managers:** rental agreements, move-in forms, addenda.
- **HR and recruiting:** offer letters, onboarding forms, consent forms.
- **Legal and operations teams:** batch sending, status digests, reminders, signed PDFs with Audit Trail.
- **Developers and AI builders:** add an e-signature step to any AI agent with a single remote MCP server.

## FAQ

**What is an MCP server for e-signature?**
It is a service that exposes e-signature actions (create a document, place fields, send, track, download) to AI assistants through the Model Context Protocol, so the assistant can run the whole signing workflow for you.

**Is it free?**
The MCP server is free for every SignlyPDF account. SignlyPDF plans start at $1.95 a week with unlimited documents and participants.

**Can the AI send a contract without my approval?**
No. Sending is two steps: a draft with a preview first, then a confirmation token. Nothing is emailed until you confirm.

**Which AI assistants work with it?**
Claude, Claude Code, ChatGPT, Cursor, Gemini, Grok and any MCP client with remote Streamable HTTP support.

**Do I get an Audit Trail?**
Yes. Signed documents come with an Audit Trail, available through `get_signed_documents` and `get_signed_pdf`.

**Can I use my own contract text or a PDF?**
Yes. `create_template` turns your text, a PDF link or an attached PDF into a ready-to-send template with signature fields.

**Is it legally binding?**
Electronic signatures are recognized in most jurisdictions, for example under the US ESIGN Act and UETA and the EU eIDAS regulation. Requirements differ by document type and country; for legal advice talk to a lawyer.

**Can I revoke an assistant's access?**
Yes, at any time in Settings → AI assistants. It takes effect immediately.

**Where do I get an API token?**
In SignlyPDF: Settings → API.

## Repository contents

```
├── README.md              this file
├── server.json            manifest for the official MCP registry
├── clients/               configs for Cursor, Claude Desktop, API-token clients
├── docs/
│   ├── tools.md           all tools, prompts and resources
│   ├── listing-kit.md     descriptions and prompts for directories
│   └── evals.md           30-task evaluation suite
├── schema/                JSON Schemas of tools and prompts
├── examples/              curl, Python and Node.js clients
└── plugin-openai/         ChatGPT app manifest
```

## Links

- **Website:** https://signlypdf.com
- **MCP documentation:** https://signlypdf.com/docs/mcp
- **Developers:** https://signlypdf.com/developers
- **Privacy policy:** https://signlypdf.com/privacy-policy
- **Terms of service:** https://signlypdf.com/terms-of-service
- **Support:** support@signlypdf.com

## License

Documentation and examples are released under the [MIT License](LICENSE). SignlyPDF is a commercial service.

---

*Keywords: MCP server, Model Context Protocol, e-signature MCP, electronic signature API, AI contract generator, AI contract drafting, send document for signature, sign PDF online, NDA generator, contract automation, Claude MCP, ChatGPT app, Cursor MCP, Gemini MCP, Streamable HTTP, OAuth 2.1, Audit Trail, clickwrap, SignlyPDF, Signly.*
