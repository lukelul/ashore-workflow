[← Assisted workflow](../README.md)

# Product assessment

Use this workflow to understand a specific robot configuration, prepare the technical portion of a proposal, or resolve a question that changes the client's next step.

![Exact configuration → evidence and gaps → scoped review. Obtain missing inputs and return to review.](assets/technical-handoff.png)

## Start with the available records

Provide the latest client notes and the current technical draft. Add the model documentation, radio IDs, BOM and manufacturing information already cleared for use. Missing records do not prevent call preparation; they limit the conclusions we can draw.

| Area | Information to establish |
|---|---|
| Product | Exact model/variant, intended use, U.S. timing and changes from earlier versions |
| Radios and controls | Host/module FCC IDs, connectivity, autonomy and motion-control locations |
| Components and costs | BOM version, quantities, currency, cost date, purchased versus internally manufactured parts |
| Origin and battery | Actual manufacturing sites and evidence; cell supplier, pack assembler and pack manufacturing steps |
| Manufacturing and testing | Assembly, programming, calibration and testing performed at each European, Asian or U.S. site |
| Software and data | Firmware ownership, update process, cloud services and deployment differences |

## What the agent prepares

- A concise configuration summary with links to the underlying records.
- An evidence table separating client statements, documents, estimates and missing inputs.
- Calculations using the agreed cost basis, with unresolved classifications shown as scenarios.
- The questions that change scope, sourcing, timing or the regulatory route.

For regulatory questions, use the [FCC assessment skill](../.claude/skills/fcc-assessment/SKILL.md). It refreshes the relevant sources and checks applicability before recommending a route. The [workboard](../supply_chains/templates/engagement_workboard.md) is available for deeper work; use only the relevant sections.

## Regulatory review

Luke organizes the technical facts and proposed analysis. Peter or the relevant specialist reviews the interpretation. Give the reviewer enough context to make a decision:

| Include | Example of the information needed |
|---|---|
| Decision | Which cost treatment or authorization path are we evaluating? |
| Configuration | Exact product, manufacturing steps and proposed changes |
| Evidence | Source document, relevant section, date and client records |
| Open point | Which interpretation or missing fact changes the answer? |
| Consequence | Effect on the calculation, sourcing plan or proposed work |

Record the answer with its scope and assumptions. Component-cost accounting, customs origin and FCC authorization may involve different tests; a conclusion under one does not automatically resolve the others.

## What comes back to the team

A short assessment, the supporting evidence/calculation file, and the next decision. Show which conclusions are reviewed and which remain provisional. If an input is missing, identify the specific request that would resolve it.

**Example request:**

> Assess this configuration using the records provided. Identify the facts that could change the U.S. route, reconcile the component costs we have, and prepare the unresolved questions for regulatory review. Do not infer missing BOM rows or a legal conclusion from the meeting notes.
