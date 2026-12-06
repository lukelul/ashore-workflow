---
name: team-updates
description: Summarize Ashore team progress, decisions, dependencies and requests for help from accessible shared records. Use for "catch me up," "what is going on with Ashore," "any action items for me," team progress, meeting briefings or requests for help.
---

# What changed and where help is needed

Start from the requested period and audience. If no period is given, use the last seven days; compare with the last available brief when useful. Confirm the reporting timezone and as-of time. Read `docs/team.md` for roles, but use actual assignments in the current records rather than assigning work by title alone.

Use the shared CRM, accessible relevant email threads, group chats, meeting notes, working documents and repository changes. Search within the requested work scope. Reading one person's connected inbox does not expose every colleague's work. Private one-to-one material is not automatically appropriate for a team-wide summary. Use only records the operator and intended audience may access, and link restricted supporting detail instead of copying it across client boundaries.

For each material item establish: project/client, actual owner, latest dated source, what changed, current state, next action, dependency and timing. Read enough of the thread or document to distinguish a promise, draft, review, sent document, execution, invoice and collected payment. A file modification or Git commit proves a change to an artifact, not completion of the client work. Prefer the actual executed/sent record over a stale tracker or automated meeting summary; surface unresolved conflicts instead of silently choosing one.

Deduplicate the same event forwarded through email, chat and tracker. Credit each colleague only for evidenced work. Attribute a stated plan as a plan, not a completed task. No observed update means no update found in the checked sources, not that someone has done nothing. Do not score employee performance or infer availability from activity.

When a private workboard or review queue exists, check waiting items whose revisit date or dependency changed, overdue handoffs and reviews tied to an older artifact version. Reconcile flags with current evidence; a due review does not authorize a client nudge. Preserve existing task/CRM IDs. If no queue is accessible, disclose that coverage gap. Keep the queue outside this public checkout.

Separate two kinds of help:
- Explicit request: who asked whom, for what, source/date and stated deadline.
- Suggested help: a clearly labelled recommendation inferred from an evidenced blocker; explain why it would matter. Do not turn it into an assigned commitment.

Return a short brief ordered by practical importance:
1. Decisions or requests needing this operator's attention.
2. Meaningful progress by project and owner, with source links.
3. Blockers and handoffs: what is needed, from whom if explicitly assigned, and the next action.
4. Waiting items that do not need another nudge.
5. Coverage: period, sources actually checked, missing channels and unresolved contradictions.

Keep the lead summary to about five useful bullets; use a compact table only when there are enough parallel items. Do not pad the brief with routine searches, internal tool steps or unchanged tasks. Use plain language and retain material technical/commercial details.

The brief is read-only unless the user also asks for a record update or message. Use `crm-reconcile` for authorized tracker changes and `inbox-followups`/`outreach` for authorized replies. A request for updates does not schedule recurring monitoring. Reuse an existing private workboard or brief location when saving is requested; do not create a second CRM or commit live team/client status into this repository.
