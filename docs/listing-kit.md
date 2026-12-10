# SignlyPDF MCP: listing kit for registries and directories

Ready-to-paste data for submitting the SignlyPDF (Signly) MCP server to public MCP directories and AI app stores.
Everything below matches what the server really does; update it when tools change (the live list is at https://signlypdf.com/docs/mcp and https://signlypdf.com/llms-full.txt).

## Identity (use the same text everywhere)

- Name: SignlyPDF (Signly)
- One-line formula: SignlyPDF (Signly) - AI Contract Generator & eSignature MCP Server
- Short description (under 160 characters): Draft contracts with AI, send them for e-signature and track signed PDFs with an Audit Trail from ChatGPT, Claude and Gemini.
- Long description: SignlyPDF (Signly) is an eSignature service with an AI contract generator. Its remote MCP server lets an assistant write an agreement from a description, place signature and date fields, send it for signature after the user confirms a draft, follow who has signed and return the signed PDF with its Audit Trail. Unlimited documents and participants on every plan from $1.95 a week; the MCP server is free for every account.
- Server URL: https://signlypdf.com/mcp
- Transport: Streamable HTTP (remote)
- Authentication: OAuth 2.1 (authorization code, PKCE S256, dynamic client registration) or API token (`Authorization: Bearer`)
- Documentation: https://signlypdf.com/docs/mcp
- Website: https://signlypdf.com
- Privacy policy: https://signlypdf.com/privacy-policy
- Terms: https://signlypdf.com/terms-of-service
- Support: support@signlypdf.com
- Categories / tags: productivity, legal, documents, e-signature, contracts, business
- Keywords: e-signature, electronic signature, contract generator, AI contracts, NDA, sign PDF, document signing, audit trail, MCP

## Example prompts (5-10 for the listing form)

1. Draft a one-page NDA between my company and a freelance designer, then send it for signature to alex@company.com.
2. Write a consulting agreement for 3 months at $4,000 a month and prepare it for signing. Show me the text first.
3. Who has not signed the lease I sent last week? Remind them.
4. Show the signed PDF of the latest contractor agreement and when each person signed.
5. Turn this PDF into a template with a signature and a date field for each party.
6. Give me a digest of what was sent, signed and declined this week.
7. Correct the signer email on document 128 and resend the invitation.
8. Compare the two versions of my service agreement template in plain words.

## Directories to submit (manual steps, need an owner account)

| Directory | Where | What to send |
|---|---|---|
| ChatGPT app directory (OpenAI) | Apps dashboard, the existing SignlyPDF app | Set the primary category (Productivity or Business), fill tool and prompt metadata, widen availability beyond US, FR, GB, ES, KR, IN |
| Smithery | https://smithery.ai (Add server, remote) | Server URL, name, description, tags |
| Glama | https://glama.ai/mcp/servers (Add server) | Server URL, description, categories |
| PulseMCP | https://www.pulsemcp.com/submit | Server URL, description |
| mcp.so | https://mcp.so (Submit) | Server URL, description, tags |
| Official MCP registry | https://github.com/modelcontextprotocol/registry | `server.json` for a remote server with the URL above |
| awesome-mcp-servers | https://github.com/punkpeye/awesome-mcp-servers (pull request) | One line under Legal or Productivity: `SignlyPDF (Signly) - AI contract generator and eSignature MCP server: draft, send for signature and track signed PDFs. https://signlypdf.com/docs/mcp` |

## Where to link back

Put the same formula and the docs link in every listing, the GitHub README (if a public repository is created), Product Hunt, and any article about the MCP server.
