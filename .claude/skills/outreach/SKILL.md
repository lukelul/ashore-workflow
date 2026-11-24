---
name: outreach
description: Draft and, when explicitly authorized, send personalized Ashore email, LinkedIn or WeChat outreach with duplicate-contact, owner, sender and sent-state checks. Use for first touches, accepted-contact introductions or outreach batches; never infer send authority from a draft request.
---

# Write and send once

Read `docs/sales.md`, the current private campaign brief and the latest account/thread. Use `lead-research` for missing qualification and `crm-reconcile` for verified outcomes. Check the relevant service skill before using email, LinkedIn, WeChat or documents.

## Draft

Start from the actual situation. A first touch introduces the sender and Ashore's robotics-focused advisory work, connects one verified product or U.S. plan to concrete help, and asks one easy question. Aim for a few short sentences. Existing conversations need only the relevant answer or next step. Adapt English/Chinese to the recipient, not a translated generic blast.

Use approved credentials only when useful and verified. Link individual backgrounds when introducing team credentials; never guess profiles or imply university endorsement, privileged approval access or guaranteed outcomes. Do not expose other clients, private BOMs, internal review labels, unsupported costs, fabricated experience or fear-based regulatory claims. A manufacturing idea is not established capacity. Refer case-specific legal questions to `fcc-assessment` and the appropriate reviewer.

An accepted WeChat request may still need a short responsibility/model question. Check the actual chat so the original request text is not mistaken for a later follow-up. Routing-only messages and friend requests remain separate from qualified outreach counts.

## Send within current authorization

1. Read the current instruction: allowed accounts, channels, intent and sender. Draft-only stays draft-only. “Build sales workflow” does not authorize prospect sends. Preserve campaign pauses and opted-out/declined/bounced accounts. Existing specific authorization is enough; do not request routine reapproval unnecessarily.
2. Reconcile company/alias-wide history, account owner, latest received/sent messages and existing drafts. Search all configured relevant mailboxes, not just the default account. Do not contact another colleague in parallel. Check one account immediately before its send rather than relying on a morning batch snapshot.
3. Verify authenticated sender identity in the selected mailbox. Ashore branding must use the authorized person's actual Ashore account, never a spoofed From field or silent fallback to BSI/personal. Do not assume other teammates should send as Luke.
4. Validate the evidence packet with `scripts/sales_gate.py evaluate`. A pass is an evidence-consistency check, not authorization or a legal conclusion. Inspect the draft's recipient, thread, attachments and final rendered text.
5. Persist an attempt key and `sending` state in approved private work storage before the tool call. Use one sender/process per account. Do not have parallel workers send against the same account; a locally generated hash is not a provider-enforced lock.
6. Send once. Read the actual sent message or outgoing bubble, recipient, timestamp and attachment state. Record the provider message ID/permalink or UI evidence. On timeout/ambiguous result mark `unknown`, reconcile Sent and the actual thread before retrying. Draft creation, clicking Send or an unverified tool response is not enough.
7. Update the CRM from verified evidence, read back, and reconcile bounces. Report real sends and remaining blockers. If a send succeeded but logging failed, repair the record; never resend to fix bookkeeping.

No WhatsApp sends, scheduling, legal commitments, signatures or filings are implied by outreach permission. Follow the user's explicit current authority for those actions separately. Do not use older mass-message scripts as approved senders.
