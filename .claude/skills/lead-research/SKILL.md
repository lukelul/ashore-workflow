---
name: lead-research
description: Find and qualify Ashore robotics prospects, rank current U.S. market-entry or manufacturing opportunities, and identify verified responsible contacts. Use for new leads, prospect shortlists or account research; reconcile existing conversations before sourcing.
---

# Find the next useful conversation

Resolve the repository root, read `docs/sales.md` and the current campaign brief in approved private storage. The brief sets geography, service, operator, connected sources and authorization. Do not revive a paused campaign or copy old quotas into a new run.

1. Check live CRM, relevant connected mailboxes and documents first. Read open opportunities before sourcing new ones. Resolve English/local-language names, parent companies, brands and domains to one Account ID. Preserve the existing owner; a second colleague at the same company is not a fresh account.
2. Search primary company sources for a current model launch, deployment, manufacturing change or explicit unresolved problem. Generic U.S. presence, an old grant or a trade-show appearance alone is insufficient. A verified new U.S. model can support a factual coverage question; it does not prove missing approval or sales interest.
3. Verify the named person's current responsibility and direct business route. Apollo or a directory can find a candidate; reconcile role and business identity with current sources. Do not guess emails or treat a company inbox, bare invitation or anonymous profile as a qualified contact. Use current FCC source/grant skills only where product qualification needs them.
4. Search all campaign-required history sources using aliases, domains, contacts and addresses. Record query, result, source and checked time. A broken search is incomplete, not “no history.” An exception needs a current instruction with scope and expiration; continue independent research when a send is blocked.
5. Rank by actual problem/launch timing, fit with Ashore's work, decision-maker access and evidence quality. Separate warm need, cold opportunity, resolved/no need and provisional research. Explain the strongest reason and the missing gate for each lead; numerical scores only assist triage.

Use `sales/templates/lead-brief.md` and the packet shape in `sales/examples/fictional-lead.json`. Run `scripts/sales_gate.py evaluate` on an evidence packet when preparing a send. The script checks declared fields; it cannot verify that a source really says what the agent claims. Replace every fixture with real private evidence before use.

Return: prioritized accounts; exact product/U.S. trigger and dated source links; responsible person and verified route; owner/prior-contact state; fit, uncertainty, next step; and short tailored draft if requested. Record one completed qualification per company only when every required gate is complete. Research fragments are not actions. Hand qualified leads to `outreach`, existing replies to `inbox-followups`, and verified record changes to `crm-reconcile`.
