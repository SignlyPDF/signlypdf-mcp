# Tools, prompts and resources

Generated from the live server (`tools/list`, `prompts/list`). Full JSON Schemas: [`schema/tools.json`](../schema/tools.json).

Anything that emails a signer is two steps: the first call returns a draft and a `confirm_token`; a second call with the token sends it.

## Tools (34)

| Tool | What it does |
|---|---|
| `list_templates` | **List templates.** List the document templates in the account, newest first, with their ids. Example: query "NDA". |
| `get_template` | **Get a template.** Show one template: its signer roles and every field with its type, role, options and default. |
| `list_submissions` | **List documents sent for signature.** List documents sent for signature, newest first, with status. Example: status "pending", completed_before "2026-11-01". |
| `get_submission` | **Get a document.** Show one document sent for signature: each signer's status and what they entered (signer_input), and signed files. |
| `create_submission` | **Send a template for signature.** Send a template to signers. Two steps: a call without confirm_token returns a draft and preview; a call with confirm_token emails the signers. Each role in the template needs one signer. Example: template_id 7, signers [{role: "Client", email: "ann@example.com"}]. |
| `send_to_emails` | **Send a template to a list of emails.** Send one single-role template to several people, each with their own copy. Two steps: a draft, then a call with confirm_token. At most 50 addresses per call. |
| `create_template` | **Create a template.** Create a template from text or a file the user supplies (ONE source: markdown, html, text, file, file_url, file_base64). A PDF or DOCX attached to the chat goes in file. In text, fields are written as tags, e.g. {{Signature;role=Client;type=signature}}; the syntax is in the resource signly://docs/field-tags. On an uploaded file, place fields with fields (page, position, role). The answer lists the fields and warnings. |
| `draft_legal_document` | **Draft a branded legal document with SignlyPDF.** The signlypdf.com/ai builder: writes a new legal document (contract, NDA, agreement, offer) from scratch through a guided interview about the deal (state or country, parties, term, amounts), then makes a designed PDF with signature fields placed, saved as a template. One step per call: message carries the wish or the answer to the last question; conversation_id continues the same document. Takes up to a minute. |
| `update_template` | **Rename or move a template.** Change a template's name or folder, or archive it (archived templates can be restored in the app). |
| `clone_template` | **Duplicate a template.** Make a copy of a template, optionally under a new name or in another folder. |
| `send_document` | **Send a one-off document for signature.** Write a document and send it at once without saving a template. ONE source: markdown, html, text, file (a PDF or DOCX attached to the chat), file_url or file_base64. Fields come from tags in the text, or from fields (page, position, role) on an uploaded file: with several signature blocks, place a signature only where each signer signs. Two steps: draft first (with a text excerpt or the placed fields), then confirm_token to email the signers. |
| `list_signers` | **List signers.** Find signers across all documents by status, email or document. Example: status "sent" shows who has not opened yet. |
| `get_signer` | **Get a signer.** Show one signer: status, timestamps and the values they filled in (signer_input). |
| `update_signer` | **Change a signer's details.** Correct a signer's name, email or phone, or prefill values. Not allowed once the signer opened the document. A changed email gets a new signing link; the old address is told. |
| `resend_invitation` | **Resend a signing invitation.** Email the signer their link again. At most once every 24 hours per signer. |
| `get_signed_documents` | **Get signed documents.** Links to download the signed PDF files of a document. Links expire after a short time. |
| `get_account` | **Get account info.** Show who is signed in (name, email, role) and what this assistant is allowed to do. |
| `review_template` | **Check a template before sending.** Check a template for mistakes: a role without a signature field, fields nobody fills, duplicate names, no date. Returns the list of problems and the roles found. |
| `account_summary` | **What is stuck this week.** Summary of signing in the last N days (default 7): waiting, completed, declined, expired, and the documents that have waited longest. Counts are capped at 50 each. |
| `template_funnel` | **Funnel of a template.** For one template: how many signers were sent, opened and signed, and the median time to sign. |
| `export_signed_data` | **Export what signers filled in.** The values of completed documents of one template as CSV: one row per signer, one column per field. Up to 100 rows. |
| `repeat_submission` | **Send the same document again.** Send a past document again, to the same signers or to new ones (give signers to replace by role), copying their filled values. Two steps: a draft, then a call with confirm_token. |
| `get_template_pdf` | **Read the PDF of a template.** The document itself: its text, page by page, and the PDF file attached to the answer, so it can be read, quoted and checked the wording. |
| `preview_signed` | **See the pages of a signed document.** Pictures of pages of the signed document, with the signatures and values on them (the first and last page by default), so the placement of the signatures can be checked. |
| `get_signed_pdf` | **Read the signed PDF.** The signed document of a completed submission: its text and the signed PDF file attached to the answer, with a download link (valid one hour). Only for documents that are signed. |
| `get_template_files` | **Download the PDF of a template.** Direct download links (valid one hour) for the PDF of a template, and for other formats when they exist (DOCX of a document drafted with the builder). The edit_url is a web page, not the file. |
| `preview_template` | **See the pages of a template.** Returns pictures of the first pages of a template with every field outlined and coloured by role, so you can check the layout and that each field sits in its place. |
| `compare_templates` | **Compare two templates.** Show what differs between two templates (or two versions): roles and fields added, removed or changed. Nothing is changed or deleted. |
| `list_scheduled_actions` | **List scheduled sends and reminders.** Sends set for later, sends waiting for an admin to approve, and reminders. |
| `cancel_scheduled_action` | **Cancel a scheduled send or reminder.** Stop a send or reminder that has not run yet. |
| `list_clickwrap_consents` | **List clickwrap acceptances.** Who accepted a clickwrap agreement, when, which version and how. Filter by email, status, version, source or dates. |
| `list_webhooks` | **List webhooks.** Webhooks that tell another system when something happens in the account (signed, declined, expired). |
| `create_webhook` | **Add a webhook.** Send events to an https address, e.g. a CRM or a Slack gateway. Events: form.completed, form.declined, submission.completed, submission.expired, template.created and others. The address must be public https. |
| `archive_submission` | **Archive a document.** Archive a document sent for signature. Signers can no longer open it. |

## Prompts

| Prompt | Title | Arguments |
|---|---|---|
| `send_nda` | Send an NDA for signature | signer_name, signer_email, company? |
| `chase_unsigned` | Chase documents nobody has signed | older_than_days? |
| `weekly_digest` | Signing digest for the week | - |
| `draft_agreement` | Draft an agreement and prepare it for signing | description |
| `fix_signer_email` | Correct a signer's email and resend | submission_id, new_email |
| `review_before_sending` | Review a template before sending | template_id |
| `explain_document` | Explain a document to the signer | template_id, language? |
| `compare_versions` | Compare two versions of a template | template_id, other_template_id |
| `translate_agreement` | Translate an agreement | template_id, language |

## Resources

| URI template | Title |
|---|---|
| `signly://templates/{id}` | A SignlyPDF template |

Static resources: `signly://docs/field-tags` (field tag syntax), `signly://docs/examples/nda`, and `signly://starters/*` (starter documents).
