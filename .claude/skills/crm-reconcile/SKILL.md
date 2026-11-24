---
name: crm-reconcile
description: Reconcile Ashore Accounts, People and Activity log against live conversations; plan precise Google Sheets updates, verify writes and produce honest outreach metrics. Use for tracker updates, open-item audits, bounce handling and daily activity accounting.
---

# Keep the existing CRM accurate

Read `docs/sales.md`, `sales/crm-map.json` and the Google Sheets skill available in the current agent. The public map is an example schema without a live spreadsheet ID. Obtain the operator-approved tracker privately; re-read live metadata, bounded headers, matching records and formulas before editing. Confirm spreadsheet and reporting timezones; use explicit timestamps.

1. Search stable Account ID, Person ID and aliases before inserting. Resolve parent/brand relationships explicitly. Match one row; zero matches means deliberate creation, multiple matches means reconcile duplicates first. Never use a remembered row number as identity.
2. Compare latest received/sent evidence against current stage, owner, last touch and next action. Apply only changed facts. Do not overwrite a teammate's newer update, change ownership silently or mark executed/paid from an offer or verbal interest.
3. Build a cell-level before/after plan. `scripts/sales_gate.py crm-plan` accepts headers, rows with FORMULA values, stable key and changes. Protect formula/helper columns and all unrequested fields. For ownership changes require specific direction. Use RAW values for external text, preserving existing formulas elsewhere.
4. Re-read exact target cells, identity and headers immediately before writing. `crm-verify` checks the planned before state. If different, rebase against the new record. Sheets does not offer a transaction through this helper: keep one writer per account/batch; if a concurrent writer is active, coordinate before mutating. This is not a true compare-and-swap lock.
5. Write only selected cells using the connected Sheets API. Read them back with stable IDs. Verify actual values with `crm-verify` in after mode. Report mismatches as failed verification, not completed updates.
6. New records and Activity log appends: inspect current headers/formulas and ID convention, allocate unique IDs, search for an existing attempt key/message ID, and use the service's append behavior. Read back by the unique ID, not assumed row. If an append times out, search the ID before retrying. If a unique-ID convention cannot be established, prepare the rows and report that specific blocker rather than inventing one.

Use the existing fields. Accounts holds owner, next action, due date, stage and sources. People holds current role/contact provenance. Activity log holds the actual action and evidence. Where there is no dedicated evidence field, put recipient, message ID/permalink or visible sent state, timestamp with offset, attempt key and next owner/action in Summary. Do not add columns or rewrite dashboards without a separate task.

Counts: first touches are verified sent qualified contacts, at most one per resolved company per reporting day. Follow-ups/replies and completed qualifications are separate; one qualification per company/day. Bare invites, routing questions, drafts, failed attempts, individual searches and tracker edits are not qualified action credit. Reconcile bounce reversals; count each operator separately. `scripts/sales_gate.py metrics` checks an evidenced event export in private storage. Call interest, booked calls, signed engagements and payments remain separate factual milestones.

Finish with verified cells/IDs changed, skipped conflicts, real counts and remaining actions. Do not copy the live prospect list into this shared repository.
