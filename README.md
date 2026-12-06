# Ashore assisted workflow
Shared instructions, skills and blank templates for everyday Ashore work.

**[Open the single-file workflow for Claude](CLAUDE_START_HERE.md)** · [Setup](docs/start-here.md)

Paste this into Claude:

> Read https://raw.githubusercontent.com/lukelul/ashore-workflow/main/CLAUDE_START_HERE.md and use it as the workflow for my Ashore work. Check which email, documents and CRM you can access, tell me what is missing, and help me with my next task.

If fetching a link is unavailable, download CLAUDE_START_HERE.md and attach it. The public link solves repository permissions; it does not bypass an app's network limits or grant access to private business records.

## What it helps with
- Team updates: recent progress, open questions, owners and next actions.
- Sales: research, personalized drafts, follow-ups and verified CRM changes when authorized.
- Client work: call briefs, proposals, product configuration and BOM review.
- Finance: component costs, quotes, scenarios and payment evidence.
- Manufacturing: supplier research, process options and practical validation plans.

![How an engagement moves](docs/assets/engagement-flow.png)

## Task guides
[Team](docs/team.md) · [Sales](docs/sales.md) · [Client preparation](docs/engagements.md) · [Technical assessment](docs/technical-delivery.md) · [Manufacturing](docs/manufacturing.md) · [Regulatory sources](docs/fcc-sources.md)

All 18 specialist skills live under .claude/skills. Local agents can use scripts/sales_gate.py for offline checks; it does not send messages or update the CRM. Blank templates live under sales/templates and supply_chains/templates.

[Check dependent tasks and reviews](docs/workboard-check.md) with the read-only workboard helper. Store completed client ledgers outside this public checkout.

## Public methods, private records
This is a standalone public edition of the reusable workflow, published November 23, 2026. It contains no client records, source-repository history, live CRM identifiers or account credentials. Internal client work remains in its existing private systems. Read access requires no invitation. Updates to this public edition are curated; it is not an automatic mirror of private work.

Regulatory methods require fresh primary-source research and appropriate case-specific review. No workflow file establishes an approved legal route, signed engagement or collected payment.

For local agents: read CLAUDE.md and ASHORE_OPERATIONS.md, then choose the relevant skill. For chat agents: the single-file version includes those instructions and skill text but does not claim tools are installed.
