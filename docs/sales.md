# Sales, conversations and CRM
Use lead-research for new accounts, outreach for personalized drafts and authorized sends, inbox-followups for existing conversations, and crm-reconcile for record updates.

Obtain the team's canonical tracker from the operator or an authorized shared source. This public copy deliberately contains no live CRM link. The example schema in sales/crm-map.json describes Accounts, People and Activity log; verify the actual schema before any write.

Accounts stores company, owner, stage and next action. People stores named contacts and verified routes. Activity log stores actual actions and evidence. Use stable IDs, preserve formulas and ownership, write only requested changes and read back.

Use the blank campaign brief to establish scope, sender, required history checks and current authority. Scripts/sales_gate.py provides offline evidence checks, CRM patch planning and metrics; it neither sends messages nor writes Sheets. Passing it does not prove evidence is true. Replace fictional examples with actual evidence in private storage.

Keep qualified first touches, follow-ups, completed qualifications, routing questions and bare requests separate. Reconcile bounces and ambiguous attempts before counting or retrying. A successful send followed by a failed tracker update requires record repair, not another message.
